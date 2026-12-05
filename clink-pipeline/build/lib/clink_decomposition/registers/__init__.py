"""Discipline registers for the decomposition system"""

from .base import (
    DisciplineRegister, 
    register_discipline,
    list_disciplines,
    get_discipline,
    _DISCIPLINE_REGISTRY
)

# Import all discipline registers
from .set_theory import SetTheoryRegister
from .category_theory import CategoryTheoryRegister
from .logic import LogicRegister
from .model_theory import ModelTheoryRegister
from .proof_theory import ProofTheoryRegister
from .computability_theory import ComputabilityTheoryRegister
from .type_theory import TypeTheoryRegister, HomotopyTypeTheoryRegister
from .constructive_math import ConstructiveMathRegister, ReverseMathRegister
from .nonclassical_logics import NonclassicalLogicsRegister
from .abstract_algebra import GroupTheoryRegister, RingTheoryRegister, FieldTheoryRegister, GaloisTheoryRegister

# Register all disciplines
register_discipline("set_theory", SetTheoryRegister)
register_discipline("category_theory", CategoryTheoryRegister)

# Logic disciplines
register_discipline("mathematical_logic", LogicRegister)
register_discipline("model_theory", ModelTheoryRegister)
register_discipline("proof_theory", ProofTheoryRegister)
register_discipline("computability_theory", ComputabilityTheoryRegister)
register_discipline("type_theory", TypeTheoryRegister)
register_discipline("homotopy_type_theory", HomotopyTypeTheoryRegister)
register_discipline("constructive_mathematics", ConstructiveMathRegister)
register_discipline("reverse_mathematics", ReverseMathRegister)
register_discipline("nonclassical_logics", NonclassicalLogicsRegister)

# Abstract Algebra disciplines
register_discipline("group_theory", GroupTheoryRegister)
register_discipline("ring_theory", RingTheoryRegister)
register_discipline("field_theory", FieldTheoryRegister)
register_discipline("galois_theory", GaloisTheoryRegister)

# Newly generated disciplines
from .number_theory import NumberTheoryRegister
from .linear_algebra import LinearAlgebraRegister
from .general_topology import GeneralTopologyRegister
from .real_analysis import RealAnalysisRegister
from .combinatorics import CombinatoricsRegister

register_discipline("number_theory", NumberTheoryRegister)
register_discipline("linear_algebra", LinearAlgebraRegister)
register_discipline("general_topology", GeneralTopologyRegister)
register_discipline("real_analysis", RealAnalysisRegister)
register_discipline("combinatorics", CombinatoricsRegister)

# Batch 2 disciplines
from .representation_theory import RepresentationTheoryRegister
from .commutative_algebra import CommutativeAlgebraRegister
from .homological_algebra import HomologicalAlgebraRegister
from .complex_analysis import ComplexAnalysisRegister
from .measure_theory import MeasureTheoryRegister

register_discipline("representation_theory", RepresentationTheoryRegister)
register_discipline("commutative_algebra", CommutativeAlgebraRegister)
register_discipline("homological_algebra", HomologicalAlgebraRegister)
register_discipline("complex_analysis", ComplexAnalysisRegister)
register_discipline("measure_theory", MeasureTheoryRegister)

# Batch 3 disciplines
from .functional_analysis import FunctionalAnalysisRegister
from .differential_equations import DifferentialEquationsRegister
from .differential_geometry import DifferentialGeometryRegister
from .graph_theory import GraphTheoryRegister
from .order_theory import OrderTheoryRegister

register_discipline("functional_analysis", FunctionalAnalysisRegister)
register_discipline("differential_equations", DifferentialEquationsRegister)
register_discipline("differential_geometry", DifferentialGeometryRegister)
register_discipline("graph_theory", GraphTheoryRegister)
register_discipline("order_theory", OrderTheoryRegister)

# Batch 4 disciplines
from .lattice_theory import LatticeTheoryRegister
from .coding_theory import CodingTheoryRegister
from .cryptography import CryptographyRegister
from .algorithms import AlgorithmsRegister
from .optimization import OptimizationRegister
from .operations_research import OperationsResearchRegister

register_discipline("lattice_theory", LatticeTheoryRegister)
register_discipline("coding_theory", CodingTheoryRegister)
register_discipline("cryptography", CryptographyRegister)
register_discipline("algorithms", AlgorithmsRegister)
register_discipline("optimization", OptimizationRegister)
register_discipline("operations_research", OperationsResearchRegister)

# Batch 5 disciplines
from .algebraic_number_theory import AlgebraicNumberTheoryRegister
from .analytic_number_theory import AnalyticNumberTheoryRegister
from .harmonic_analysis import HarmonicAnalysisRegister
from .calculus_of_variations import CalculusOfVariationsRegister
from .algebraic_topology import AlgebraicTopologyRegister
from .differential_topology import DifferentialTopologyRegister

register_discipline("algebraic_number_theory", AlgebraicNumberTheoryRegister)
register_discipline("analytic_number_theory", AnalyticNumberTheoryRegister)
register_discipline("harmonic_analysis", HarmonicAnalysisRegister)
register_discipline("calculus_of_variations", CalculusOfVariationsRegister)
register_discipline("algebraic_topology", AlgebraicTopologyRegister)
register_discipline("differential_topology", DifferentialTopologyRegister)

# Batch 6 disciplines
from .geometric_topology import GeometricTopologyRegister
from .riemannian_geometry import RiemannianGeometryRegister
from .algebraic_geometry import AlgebraicGeometryRegister
from .complex_geometry import ComplexGeometryRegister
from .symplectic_geometry import SymplecticGeometryRegister
from .discrete_geometry import DiscreteGeometryRegister

register_discipline("geometric_topology", GeometricTopologyRegister)
register_discipline("riemannian_geometry", RiemannianGeometryRegister)
register_discipline("algebraic_geometry", AlgebraicGeometryRegister)
register_discipline("complex_geometry", ComplexGeometryRegister)
register_discipline("symplectic_geometry", SymplecticGeometryRegister)
register_discipline("discrete_geometry", DiscreteGeometryRegister)

# Batch 7 disciplines
from .matroid_theory import MatroidTheoryRegister
from .operator_theory import OperatorTheoryRegister
from .spectral_theory import SpectralTheoryRegister
from .complexity_theory import ComplexityTheoryRegister
from .information_theory import InformationTheoryRegister
from .automata_theory import AutomataTheoryRegister

register_discipline("matroid_theory", MatroidTheoryRegister)
register_discipline("operator_theory", OperatorTheoryRegister)
register_discipline("spectral_theory", SpectralTheoryRegister)
register_discipline("complexity_theory", ComplexityTheoryRegister)
register_discipline("information_theory", InformationTheoryRegister)
register_discipline("automata_theory", AutomataTheoryRegister)

# Batch 8 disciplines
from .arithmetic_geometry import ArithmeticGeometryRegister
from .ordinary_differential_equations import OrdinaryDifferentialEquationsRegister
from .partial_differential_equations import PartialDifferentialEquationsRegister
from .control_theory import ControlTheoryRegister
from .quantum_information import QuantumInformationRegister
from .mathematical_physics import MathematicalPhysicsRegister
from .mathematical_biology import MathematicalBiologyRegister
from .formal_languages import FormalLanguagesRegister
from .programming_language_theory import ProgrammingLanguageTheoryRegister
from .scientific_computing import ScientificComputingRegister
from .machine_learning_theory import MachineLearningTheoryRegister

register_discipline("arithmetic_geometry", ArithmeticGeometryRegister)
register_discipline("ordinary_differential_equations", OrdinaryDifferentialEquationsRegister)
register_discipline("partial_differential_equations", PartialDifferentialEquationsRegister)
register_discipline("control_theory", ControlTheoryRegister)
register_discipline("quantum_information", QuantumInformationRegister)
register_discipline("mathematical_physics", MathematicalPhysicsRegister)
register_discipline("mathematical_biology", MathematicalBiologyRegister)
register_discipline("formal_languages", FormalLanguagesRegister)
register_discipline("programming_language_theory", ProgrammingLanguageTheoryRegister)
register_discipline("scientific_computing", ScientificComputingRegister)
register_discipline("machine_learning_theory", MachineLearningTheoryRegister)


__all__ = [
    "DisciplineRegister",
    "register_discipline",
    "SetTheoryRegister",
    "CategoryTheoryRegister",
    "LogicRegister",
    "ModelTheoryRegister",
    "ProofTheoryRegister",
    "ComputabilityTheoryRegister",
    "TypeTheoryRegister",
    "HomotopyTypeTheoryRegister",
    "ConstructiveMathRegister",
    "ReverseMathRegister",
    "NonclassicalLogicsRegister",
    "GroupTheoryRegister",
    "RingTheoryRegister",
    "FieldTheoryRegister",
    "GaloisTheoryRegister",
    "NumberTheoryRegister",
    "LinearAlgebraRegister",
    "GeneralTopologyRegister",
    "RealAnalysisRegister",
    "CombinatoricsRegister",
    "RepresentationTheoryRegister",
    "CommutativeAlgebraRegister",
    "HomologicalAlgebraRegister",
    "ComplexAnalysisRegister",
    "MeasureTheoryRegister",
    "FunctionalAnalysisRegister",
    "DifferentialEquationsRegister",
    "DifferentialGeometryRegister",
    "GraphTheoryRegister",
    "OrderTheoryRegister",
    "LatticeTheoryRegister",
    "CodingTheoryRegister",
    "CryptographyRegister",
    "AlgorithmsRegister",
    "OptimizationRegister",
    "OperationsResearchRegister",
    "AlgebraicNumberTheoryRegister",
    "AnalyticNumberTheoryRegister",
    "HarmonicAnalysisRegister",
    "CalculusOfVariationsRegister",
    "AlgebraicTopologyRegister",
    "DifferentialTopologyRegister",
    "GeometricTopologyRegister",
    "RiemannianGeometryRegister",
    "AlgebraicGeometryRegister",
    "ComplexGeometryRegister",
    "SymplecticGeometryRegister",
    "DiscreteGeometryRegister",
    "MatroidTheoryRegister",
    "OperatorTheoryRegister",
    "SpectralTheoryRegister",
    "ComplexityTheoryRegister",
    "InformationTheoryRegister",
    "AutomataTheoryRegister",
    "list_disciplines",
    "get_discipline",
    "_DISCIPLINE_REGISTRY",
]
