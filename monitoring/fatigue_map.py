"""Spatial fatigue damage visualization."""

import plotly.graph_objects as go
import numpy as np


class FatigueMap:
    """Fatigue damage distribution along tower height."""
    
    @staticmethod
    def render(damages: list, heights: list, damage_limit: float = 0.80) -> go.Figure:
        """Render fatigue damage bar chart."""
        fig = go.Figure()
        fig.add_trace(go.Bar(x=damages, y=heights, orientation='h', name='Fatigue Damage'))
        fig.add_vline(x=damage_limit, line_dash="dash", line_color="red", annotation_text="Limit")
        fig.update_layout(title="Fatigue Damage Distribution", height=500)
        return fig
