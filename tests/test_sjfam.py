import unittest
import numpy as np
from tower_core.modules.sjfam import SJFAM


class TestSJFAM(unittest.TestCase):
    def test_cycles_to_failure(self):
        sjfam = SJFAM(fatigue_class="FAT90")
        N = sjfam.cycles_to_failure(delta_sigma_MPa=100)
        self.assertGreater(N, 0)
    
    def test_palmgren_miner(self):
        sjfam = SJFAM()
        damage = sjfam.palmgren_miner([1000], [100])
        self.assertGreater(damage, 0)
    
    def test_goodman(self):
        sjfam = SJFAM()
        sigma_eq = sjfam.goodman_correction(sigma_a=100, sigma_m=50, sigma_UTS=500)
        self.assertGreater(sigma_eq, 100)


if __name__ == "__main__":
    unittest.main()
