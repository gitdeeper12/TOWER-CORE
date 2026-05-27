"""Main TSII governance dashboard layout."""

import streamlit as st
import plotly.graph_objects as go
import numpy as np


class Dashboard:
    """Main dashboard for TOWER-CORE real-time monitoring."""
    
    def __init__(self):
        self.tsii = 0.86
        self.nfs = 2.5
        self.fatigue_damage = 0.35
        self.f_stability = 1.68
        self.s_deg = 0.12
        
    def render(self):
        """Render the full dashboard."""
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("TSII", f"{self.tsii:.3f}", delta="≥0.90")
        with col2:
            st.metric("NFS", f"{self.nfs:.1f}%", delta="≤5.0%")
        with col3:
            st.metric("Fatigue Damage", f"{self.fatigue_damage:.2f}", delta="≤0.80")
        with col4:
            st.metric("F_stability", f"{self.f_stability:.2f}", delta="≥1.50")
        
        tab1, tab2, tab3 = st.tabs(["Frequency Monitoring", "Fatigue Map", "Stability"])
        
        with tab1:
            self._render_frequency_plot()
        with tab2:
            self._render_fatigue_map()
        with tab3:
            self._render_stability_panel()
    
    def _render_frequency_plot(self):
        """Render natural frequency trend."""
        fig = go.Figure()
        time = np.arange(0, 72, 6)
        freq = 0.85 - 0.02 * time / 72
        
        fig.add_trace(go.Scatter(x=time, y=freq, mode='lines+markers', name='Natural Frequency'))
        fig.add_hline(y=0.85, line_dash="dash", line_color="green")
        fig.add_hline(y=0.85*0.95, line_dash="dash", line_color="orange", annotation_text="Warning")
        fig.add_hline(y=0.85*0.90, line_dash="dash", line_color="red", annotation_text="Critical")
        fig.update_layout(title="Natural Frequency Trend", height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    def _render_fatigue_map(self):
        """Render fatigue damage map."""
        fig = go.Figure()
        heights = np.linspace(0, 120, 20)
        damage = 0.35 * np.exp(-heights / 30)
        
        fig.add_trace(go.Bar(x=damage, y=heights, orientation='h', name='Fatigue Damage'))
        fig.add_vline(x=0.80, line_dash="dash", line_color="red", annotation_text="Limit")
        fig.update_layout(title="Fatigue Damage Distribution", height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    def _render_stability_panel(self):
        """Render stability panel."""
        fig = go.Figure()
        speeds = np.linspace(0, 40, 50)
        stab = 2.5 / (1 + speeds / 20)
        
        fig.add_trace(go.Scatter(x=speeds, y=stab, mode='lines', name='F_stability'))
        fig.add_hline(y=1.50, line_dash="dash", line_color="red", annotation_text="Minimum")
        fig.update_layout(title="Overturning Stability vs Wind Speed", height=400)
        st.plotly_chart(fig, use_container_width=True)
