# test_frostbytecore.py
"""
Tests for FrostbyteCore module.
"""

import unittest
from frostbytecore import FrostbyteCore

class TestFrostbyteCore(unittest.TestCase):
    """Test cases for FrostbyteCore class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = FrostbyteCore()
        self.assertIsInstance(instance, FrostbyteCore)
        
    def test_run_method(self):
        """Test the run method."""
        instance = FrostbyteCore()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
