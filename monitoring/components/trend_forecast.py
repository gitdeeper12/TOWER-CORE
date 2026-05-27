"""24-48 hour TSII trajectory projection."""

import streamlit as st
import plotly.graph_objects as go
import numpy as np


class TrendForecast:
    """TSII trend forecast visualization."""
    
    @staticmethod
    def render(tsii_history: list, tsii_forecast: list, hours: list):
        """Render TSII trend with forecast."""
        fig = go.Figure()
        
        # Historical
        fig.add_trace(go.Scatter(x=hours[:len(tsii_history)], y=tsii_history, 
                                 mode='lines+markers', name='Historical'))
        
        # Forecast
        forecast_hours = hours[len(tsii_history):len(tsii_history)+len(tsii_forecast)]
        fig.add_trace(go.Scatter(x=forecast_hours, y=tsii_forecast, 
                                 mode='lines+markers', name='PINN Forecast', line=dict(dash='dot')))
        
        # Thresholds
        fig.add_hline(y=0.90, line_dash="dash", line_color="green", annotation_text="Steady")
        fig.add_hline(y=0.75, line_dash="dash", line_color="orange", annotation_text="Warning")
        fig.add_hline(y=0.65, line_dash="dash", line_color="red", annotation_text="Critical")
        
        fig.update_layout(title="TSII Trend with 24-48h Forecast", height=400)
        st.plotly_chart(fig, use_container_width=True)
