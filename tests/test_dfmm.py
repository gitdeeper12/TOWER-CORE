import unittest
import numpy as np
from tower_core.modules.dfmm import DFMM


class TestDFMM(unittest.TestCase):
    def test_frequency_shift(self):
        dfmm = DFMM(f0=0.85)
        f = dfmm.natural_frequency_shift(P=0.5, P_cr=1.0)
        self.assertAlmostEqual(f, 0.85 * np.sqrt(0.5), places=4)
    
    def test_resonance_margin(self):
        dfmm = DFMM(f0=0.85)
        rsm = dfmm.resonance_safety_margin(f_excitation=1.0)
        self.assertGreater(rsm, 0)
    
    def test_mac(self):
        dfmm = DFMM()
        phi1 = np.array([1, 0, 0])
        phi2 = np.array([0, 1, 0])
        mac = dfmm.mac(phi1, phi2)
        self.assertEqual(mac, 0)


if __name__ == "__main__":
    unittest.main()
