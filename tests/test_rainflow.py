import unittest
import numpy as np
from tower_core.fatigue.rainflow import RainflowCounter


class TestRainflow(unittest.TestCase):
    """Unit tests for rainflow cycle counting."""
    
    def setUp(self):
        self.counter = RainflowCounter()
    
    def test_count_sine_wave(self):
        """Test counting on sine wave."""
        t = np.linspace(0, 10, 1000)
        stress = 100 * np.sin(2 * np.pi * 1 * t)
        
        cycles, amplitudes = self.counter.count(stress)
        
        self.assertGreater(len(cycles), 0)
        self.assertEqual(len(cycles), len(amplitudes))
        self.assertAlmostEqual(max(amplitudes), 100, delta=10)
    
    def test_count_constant(self):
        """Test counting on constant signal (no cycles)."""
        stress = np.ones(100) * 50
        
        cycles, amplitudes = self.counter.count(stress)
        
        self.assertEqual(len(cycles), 0)
        self.assertEqual(len(amplitudes), 0)
    
    def test_half_cycle_counting(self):
        """Test half-cycle counting."""
        data = np.array([0, 10, 5, 15, 5, 10, 0])
        half_cycles = self.counter.half_cycle_counting(data)
        
        self.assertEqual(len(half_cycles), len(data) - 1)
    
    def test_range_mean_pair(self):
        """Test range-mean pairing."""
        cycles = [1, 2, 3]
        amplitudes = [10, 20, 30]
        pairs = self.counter.range_mean_pair(cycles, amplitudes)
        
        self.assertEqual(len(pairs), 3)
        self.assertEqual(pairs[0], (1, 10))
        self.assertEqual(pairs[2], (3, 30))


if __name__ == "__main__":
    unittest.main()
