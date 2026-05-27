import unittest
import numpy as np
from tower_core.modules.gsoam import GSOAM


class TestGSOAM(unittest.TestCase):
    def test_overturning(self):
        gsoam = GSOAM()
        f_stab = gsoam.overturning_stability(M_restoring=1000, M_wind=500)
        self.assertEqual(f_stab, 2.0)
    
    def test_gust_factor(self):
        gsoam = GSOAM()
        G = gsoam.gust_response_factor(z=50)
        self.assertGreater(G, 1.0)
    
    def test_pdelta(self):
        gsoam = GSOAM()
        M_pd = gsoam.pdelta_effect(P=1000, delta=0.1, h=50)
        self.assertEqual(M_pd, 100)


if __name__ == "__main__":
    unittest.main()
