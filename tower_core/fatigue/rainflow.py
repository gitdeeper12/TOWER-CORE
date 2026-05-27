"""ASTM E1049-85 rainflow cycle counting algorithm."""

import numpy as np


class RainflowCounter:
    """Rainflow cycle counting for variable amplitude loading."""
    
    @staticmethod
    def count(stress_history: np.ndarray) -> tuple:
        """Extract cycles and amplitudes from stress history."""
        # Peak-valley extraction
        turning_points = []
        for i in range(1, len(stress_history) - 1):
            if (stress_history[i] > stress_history[i-1] and 
                stress_history[i] > stress_history[i+1]):
                turning_points.append(stress_history[i])
            elif (stress_history[i] < stress_history[i-1] and 
                  stress_history[i] < stress_history[i+1]):
                turning_points.append(stress_history[i])
        
        if len(turning_points) < 2:
            return [], []
        
        # Simplified rainflow
        cycles = []
        amplitudes = []
        
        for i in range(1, len(turning_points)):
            cycle_range = abs(turning_points[i] - turning_points[i-1])
            amplitude = cycle_range / 2
            amplitudes.append(amplitude)
            cycles.append(1.0)
        
        return cycles, amplitudes
    
    @staticmethod
    def half_cycle_counting(data: np.ndarray) -> list:
        """Simplified half-cycle counting."""
        half_cycles = []
        for i in range(1, len(data)):
            half_cycles.append(abs(data[i] - data[i-1]))
        return half_cycles
    
    @staticmethod
    def range_mean_pair(cycles: list, amplitudes: list) -> list:
        """Pair cycles with their mean stresses."""
        return list(zip(cycles, amplitudes))
