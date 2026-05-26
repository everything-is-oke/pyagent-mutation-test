"""Mutation testing framework that introduces code mutations and verifies test suite quality by measuring kill rates"""

from .core import MutationTest

__all__ = ["MutationTest"]
__version__ = "1.0.0"
