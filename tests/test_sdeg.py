import unittest
import numpy as np
from tower_core.degradation.sdeg import StiffnessDegradation


class TestStiffnessDegradation(unittest.TestCase):
    """Unit tests for stiffness degradation index S_deg."""
    
    def setUp(self):
        self.sdeg = StiffnessDegradation()
    
    def test_index_computation(self):
        """Test S_deg = 1 - K_damaged/K_intact."""
        s = self.sdeg.index(K_intact=1000, K_damaged=800)
        self.assertAlmostEqual(s, 0.2, places=4)
    
    def test_no_degradation(self):
        """Test zero degradation."""
        s = self.sdeg.index(K_intact=1000, K_damaged=1000)
        self.assertEqual(s, 0.0)
    
    def test_complete_degradation(self):
        """Test complete degradation."""
        s = self.sdeg.index(K_intact=1000, K_damaged=0)
        self.assertEqual(s, 1.0)
    
    def test_effective_stiffness(self):
        """Test effective stiffness calculation."""
        K_eff = self.sdeg.effective_stiffness(K_intact=1000, s_deg=0.2)
        self.assertEqual(K_eff, 800)
    
    def test_frequency_reduction(self):
        """Test natural frequency reduction."""
        omega = self.sdeg.natural_frequency_reduction(omega0=1.0, s_deg=0.19)
        expected = np.sqrt(1 - 0.19)
        self.assertAlmostEqual(omega, expected, places=4)
    
    def test_combine_damage(self):
        """Test combining multiple damage mechanisms."""
        s_combined = self.sdeg.combine_damage_mechanisms(s_fatigue=0.1, s_corrosion=0.1)
        expected = 1 - (1 - 0.1) * (1 - 0.1)
        self.assertAlmostEqual(s_combined, expected, places=4)
    
    def test_from_modal_test(self):
        """Test degradation from modal testing."""
        s = self.sdeg.from_modal_test(f0=1.0, f_damaged=0.9)
        expected = 1 - (0.9)**2
        self.assertAlmostEqual(s, expected, places=4)


if __name__ == "__main__":
    unittest.main()
