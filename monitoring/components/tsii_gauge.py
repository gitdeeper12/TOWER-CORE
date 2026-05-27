"""TSII composite index gauge display."""

import streamlit as st


class Tsiigauge:
    """TSII gauge visualization."""
    
    @staticmethod
    def render(tsii: float):
        """Render TSII gauge."""
        st.metric("TSII", f"{tsii:.3f}", delta="Target ≥0.90")
        st.progress(min(tsii, 1.0))
        
        if tsii >= 0.90:
            st.success("🟢 STEADY STATE")
        elif tsii >= 0.75:
            st.warning("🟠 MONITORING PHASE 1")
        elif tsii >= 0.65:
            st.warning("🟠 MITIGATION PHASE 2")
        else:
            st.error("🔴 CRITICAL BREACH")
