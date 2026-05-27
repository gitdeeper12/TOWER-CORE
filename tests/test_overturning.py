import unittest
import numpy as np
from tower_core.stability.overturning import OverturningStability


class TestOverturning(unittest.TestCase):
    """Unit tests for overturning stability."""
    
    def setUp(self):
        self.stability = OverturningStability(f_stab_min=1.50)
    
    def test_stability_factor(self):
        """Test stability factor calculation."""
        f_stab = self.stability.factor(M_restoring=1000, M_overturning=500)
        self.assertEqual(f_stab, 2.0)
    
    def test_restoring_moment(self):
        """Test restoring moment calculation."""
        M = self.stability.restoring_moment(W=10000, B=10)
        self.assertEqual(M, 50000)
    
    def test_overturning_moment(self):
        """Test overturning moment calculation."""
        M = self.stability.overturning_moment(F_h=100, H=50)
        self.assertEqual(M, 5000)
    
    def test_is_stable(self):
        """Test stability check."""
        self.assertTrue(self.stability.is_stable(2.0))
        self.assertFalse(self.stability.is_stable(1.4))
    
    def test_stability_margin(self):
        """Test stability margin percentage."""
        margin = self.stability.stability_margin(1.80)
        expected = (1.80 - 1.50) / 1.50 * 100
        self.assertAlmostEqual(margin, expected, places=2)
    
    def test_edge_cases(self):
        """Test edge cases."""
        # Zero overturning moment
        f_stab = self.stability.factor(M_restoring=1000, M_overturning=0)
        self.assertEqual(f_stab, float('inf'))
        
        # Very small overturning moment
        f_stab = self.stability.factor(M_restoring=1000, M_overturning=1e-6)
        self.assertGreater(f_stab, 1e6)


if __name__ == "__main__":
    unittest.main()
