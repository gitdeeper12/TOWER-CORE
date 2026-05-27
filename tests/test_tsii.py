import unittest
from tower_core import TowerCoreAssessor
from tower_core.tsii import TSII


class TestTSII(unittest.TestCase):
    def test_tsii_computation(self):
        tsii = TSII.compute(s_deg=0.1, f_stability=1.68, fatigue_damage=0.35)
        self.assertGreater(tsii, 0)
        self.assertLess(tsii, 1)
    
    def test_classification_steady(self):
        passed, signal, msg = TSII.classify(0.92)
        self.assertEqual(signal.value, "🟢 STEADY STATE")
        self.assertTrue(passed)
    
    def test_classification_critical(self):
        passed, signal, msg = TSII.classify(0.60)
        self.assertEqual(signal.value, "🔴 CRITICAL BREACH")
        self.assertFalse(passed)
    
    def test_classification_monitoring(self):
        passed, signal, msg = TSII.classify(0.80)
        self.assertEqual(signal.value, "🟠 MONITORING PHASE 1")
    
    def test_classification_mitigation(self):
        passed, signal, msg = TSII.classify(0.70)
        self.assertEqual(signal.value, "🟠 MITIGATION PHASE 2")


if __name__ == "__main__":
    unittest.main()
