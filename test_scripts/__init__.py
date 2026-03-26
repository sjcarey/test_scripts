"""
Test Scripts Package

A simple test package for verifying repository functionality.
"""

__version__ = "1.0.0"
__author__ = "sjcarey"

# Import main functions for easy access 
from .hello import say_hello

__all__ = ["say_hello"]