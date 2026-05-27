"""Safety signal panel component."""

import streamlit as st


class SignalPanel:
    """Safety signal panel with 🟢🟠🔴 indicators."""
    
    SIGNALS = {
        "STEADY_STATE": {"icon": "🟢", "color": "green", "message": "Normal operation — all constraints satisfied"},
        "MONITORING_PHASE_1": {"icon": "🟠", "color": "orange", "message": "Enhanced monitoring — frequency drift detected"},
        "MITIGATION_PHASE_2": {"icon": "🟠", "color": "orange", "message": "Load restriction — damage accumulation"},
        "CRITICAL_BREACH": {"icon": "🔴", "color": "red", "message": "Immediate shutdown — emergency assessment"}
    }
    
    def __init__(self):
        self.current_signal = "STEADY_STATE"
        self.tsii = 0.86
        
    def render(self):
        """Render the signal panel."""
        signal = self.SIGNALS.get(self.current_signal)
        
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col1:
            st.markdown(f"<h1 style='text-align: center;'>{signal['icon']}</h1>", 
                       unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"<h3 style='text-align: center;'>{self.current_signal}</h3>",
                       unsafe_allow_html=True)
            st.markdown(f"<p style='text-align: center;'>{signal['message']}</p>",
                       unsafe_allow_html=True)
        
        with col3:
            st.metric("TSII", f"{self.tsii:.3f}")
        
        st.progress(min(self.tsii, 1.0))
        
    def update(self, signal: str, tsii: float):
        """Update signal panel values."""
        self.current_signal = signal
        self.tsii = tsii
