#!/usr/bin/env python3
"""Launch Streamlit live dashboard for TOWER-CORE."""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def main():
    import streamlit as st
    from monitoring.dashboard import Dashboard
    
    st.set_page_config(
        page_title="TOWER-CORE Live Dashboard",
        page_icon="🗼",
        layout="wide"
    )
    
    st.title("🗼 TOWER-CORE Live Dashboard")
    dashboard = Dashboard()
    dashboard.render()


if __name__ == "__main__":
    main()
