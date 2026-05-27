import unittest
import numpy as np
from tower_core.dynamics.ssi_cov import SSICOV


class TestSSICOV(unittest.TestCase):
    """Unit tests for SSI-COV modal identification."""
    
    def setUp(self):
        self.ssi = SSICOV(fs=100.0, n_modes=3)
    
    def test_identify(self):
        """Test modal identification."""
        # Create synthetic acceleration signal
        t = np.linspace(0, 10, 1000)
        f1, f2 = 0.85, 1.20
        acc = np.sin(2 * np.pi * f1 * t) + 0.5 * np.sin(2 * np.pi * f2 * t)
        acc += np.random.randn(len(t)) * 0.1
        
        result = self.ssi.identify(acc)
        
        self.assertIn("frequencies", result)
        self.assertIn("damping_ratios", result)
        self.assertIn("singular_values", result)
        self.assertGreater(len(result["frequencies"]), 0)
    
    def test_modal_assurance(self):
        """Test Modal Assurance Criterion."""
        phi1 = np.array([1.0, 0.8, 0.6, 0.4, 0.2])
        phi2 = np.array([1.0, 0.79, 0.61, 0.39, 0.21])
        phi3 = np.array([0.2, 0.4, 0.6, 0.8, 1.0])
        
        mac_similar = self.ssi.modal_assurance(phi1, phi2)
        mac_different = self.ssi.modal_assurance(phi1, phi3)
        
        self.assertGreater(mac_similar, 0.9)
        self.assertLess(mac_different, 0.5)
    
    def test_frequency_resolution(self):
        """Test frequency resolution."""
        fs = 100.0
        n = 1024
        expected_resolution = fs / n
        self.assertAlmostEqual(expected_resolution, 0.09765625, places=3)


if __name__ == "__main__":
    unittest.main()
