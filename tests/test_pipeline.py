import unittest
from tower_core import TowerCoreAssessor


class TestPipeline(unittest.TestCase):
    def setUp(self):
        self.assessor = TowerCoreAssessor(
            tower_config="configs/lattice_120m.yaml",
            sensor_stream="live"
        )
    
    def test_evaluate(self):
        result = self.assessor.evaluate()
        self.assertIsNotNone(result.tsii)
        self.assertIsNotNone(result.signal)
        self.assertGreater(result.tsii, 0)
    
    def test_tsii_range(self):
        result = self.assessor.evaluate()
        self.assertGreaterEqual(result.tsii, 0)
        self.assertLessEqual(result.tsii, 1)


if __name__ == "__main__":
    unittest.main()
