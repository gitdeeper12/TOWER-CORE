"""Overturning stability panel."""

import plotly.graph_objects as go
import numpy as np


class StabilityPanel:
    """Overturning stability factor display."""
    
    @staticmethod
    def render(f_stab_values: list, wind_speeds: list, f_min: float = 1.50) -> go.Figure:
        """Render stability factor vs wind speed."""
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=wind_speeds, y=f_stab_values, mode='lines', name='F_stability'))
        fig.add_hline(y=f_min, line_dash="dash", line_color="red", annotation_text="Minimum")
        fig.update_layout(title="Overturning Stability vs Wind Speed", height=400)
        return fig
