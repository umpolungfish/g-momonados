#ifndef L2_PERSISTENCE_HARNESS_CUH
#define L2_PERSISTENCE_HARNESS_CUH

#include <cuda_runtime.h>
#include <cstdio>
#include <cstdint>

struct BenchMetrics {
    float alloc_ms;
    float cold_kernel_ms;
    float hot_l2_kernel_ms;
};

// RAII wrapper for CUDA events
struct CudaEventPair {
    cudaEvent_t start;
    cudaEvent_t stop;
    
    CudaEventPair() {
        cudaEventCreate(&start);
        cudaEventCreate(&stop);
    }
    ~CudaEventPair() {
        cudaEventDestroy(start);
        cudaEventDestroy(stop);
    }
    
    void record_start() { cudaEventRecord(start); }
    void record_stop() { cudaEventRecord(stop); }
    void synchronize() { cudaEventSynchronize(stop); }
    float elapsed_ms() {
        float ms = 0.0f;
        cudaEventElapsedTime(&ms, start, stop);
        return ms;
    }
};

// Configure L2 persistence for a working set on Ada Lovelace (SM 89+)
inline bool configure_l2_persistence(void* d_working_set, size_t working_bytes) {
    cudaDeviceProp prop{};
    cudaGetDeviceProperties(&prop, 0);
    
    if (prop.persistingL2CacheMaxSize == 0) {
        printf("L2 persistence not supported on this device (arch %d.%d)\n", prop.major, prop.minor);
        return false;
    }
    
    if (working_bytes > static_cast<size_t>(prop.persistingL2CacheMaxSize)) {
        printf("Working set %zu bytes exceeds max persisting L2 size %d bytes\n",
               working_bytes, prop.persistingL2CacheMaxSize);
        return false;
    }
    
    cudaError_t err = cudaDeviceSetLimit(cudaLimitPersistingL2CacheSize, working_bytes);
    if (err != cudaSuccess) {
        printf("cudaDeviceSetLimit failed: %s\n", cudaGetErrorString(err));
        return false;
    }
    
    cudaStreamAttrValue attr{};
    attr.accessPolicyWindow.base_ptr  = d_working_set;
    attr.accessPolicyWindow.num_bytes = working_bytes;
    attr.accessPolicyWindow.hitRatio  = 1.0f;
    attr.accessPolicyWindow.hitProp   = cudaAccessPropertyPersisting;
    attr.accessPolicyWindow.missProp  = cudaAccessPropertyStreaming;
    
    err = cudaStreamSetAttribute(0, cudaStreamAttributeAccessPolicyWindow, &attr);
    if (err != cudaSuccess) {
        printf("cudaStreamSetAttribute failed: %s\n", cudaGetErrorString(err));
        return false;
    }
    
    printf("L2 persistence configured: %zu bytes pinned in %d MB L2 cache\n",
           working_bytes, prop.persistingL2CacheMaxSize / (1024*1024));
    return true;
}

// Clear L2 persistence configuration
inline void clear_l2_persistence() {
    cudaDeviceSetLimit(cudaLimitPersistingL2CacheSize, 0);
    cudaStreamAttrValue attr{};
    attr.accessPolicyWindow.base_ptr  = nullptr;
    attr.accessPolicyWindow.num_bytes = 0;
    attr.accessPolicyWindow.hitRatio  = 0.0f;
    attr.accessPolicyWindow.hitProp   = cudaAccessPropertyNormal;
    attr.accessPolicyWindow.missProp  = cudaAccessPropertyNormal;
    cudaStreamSetAttribute(0, cudaStreamAttributeAccessPolicyWindow, &attr);
}

// Generic benchmark runner for a kernel launch function
// KernelFunc must be callable as: void launch_fn()
template <typename KernelFunc>
BenchMetrics run_l2_bench(KernelFunc launch_fn, void* d_working_set, size_t working_bytes, int warmup_iters = 10, int bench_iters = 100) {
    BenchMetrics m{};
    CudaEventPair events;
    
    // Configure L2 persistence if possible
    bool l2_configured = false;
    if (d_working_set && working_bytes > 0) {
        l2_configured = configure_l2_persistence(d_working_set, working_bytes);
    }
    
    // Warmup runs (not timed)
    for (int i = 0; i < warmup_iters; ++i) {
        launch_fn();
    }
    cudaDeviceSynchronize();
    
    // Cold kernel measurement (first launch after warmup, includes any remaining JIT)
    events.record_start();
    launch_fn();
    events.record_stop();
    events.synchronize();
    m.cold_kernel_ms = events.elapsed_ms();
    
    // Hot L2 steady-state measurement
    events.record_start();
    for (int i = 0; i < bench_iters; ++i) {
        launch_fn();
    }
    events.record_stop();
    events.synchronize();
    float total_hot_ms = events.elapsed_ms();
    m.hot_l2_kernel_ms = total_hot_ms / bench_iters;
    
    // Clean up L2 persistence
    if (l2_configured) {
        clear_l2_persistence();
    }
    
    return m;
}

// Specialization for kernels that need cudaMemset between iterations
template <typename KernelFunc>
BenchMetrics run_l2_bench_with_reset(KernelFunc launch_fn, void* d_working_set, size_t working_bytes, 
                                      void* d_counter, size_t counter_bytes,
                                      int warmup_iters = 10, int bench_iters = 100) {
    BenchMetrics m{};
    CudaEventPair events;
    
    bool l2_configured = false;
    if (d_working_set && working_bytes > 0) {
        l2_configured = configure_l2_persistence(d_working_set, working_bytes);
    }
    
    // Warmup
    for (int i = 0; i < warmup_iters; ++i) {
        cudaMemsetAsync(d_counter, 0, counter_bytes);
        launch_fn();
    }
    cudaDeviceSynchronize();
    
    // Cold
    cudaMemsetAsync(d_counter, 0, counter_bytes);
    events.record_start();
    launch_fn();
    events.record_stop();
    events.synchronize();
    m.cold_kernel_ms = events.elapsed_ms();
    
    // Hot
    events.record_start();
    for (int i = 0; i < bench_iters; ++i) {
        cudaMemsetAsync(d_counter, 0, counter_bytes);
        launch_fn();
    }
    events.record_stop();
    events.synchronize();
    float total_hot_ms = events.elapsed_ms();
    m.hot_l2_kernel_ms = total_hot_ms / bench_iters;
    
    if (l2_configured) {
        clear_l2_persistence();
    }
    
    return m;
}

inline void print_bench_metrics(const BenchMetrics& m, const char* kernel_name) {
    printf("\n=== %s Benchmark Results ===\n", kernel_name);
    printf("Cold kernel (1st launch)   : %.4f ms\n", m.cold_kernel_ms);
    printf("Hot L2 steady-state (avg)  : %.4f ms\n", m.hot_l2_kernel_ms);
    printf("Speedup (cold/hot)         : %.2fx\n", m.cold_kernel_ms / m.hot_l2_kernel_ms);
    printf("Throughput (hot)           : %.2f M states/ms\n", 1.0 / m.hot_l2_kernel_ms);
    printf("========================================\n\n");
}

#endif // L2_PERSISTENCE_HARNESS_CUH