"""Streamlit application entry point for TOWER-CORE."""

import streamlit as st
from .dashboard import Dashboard


def main():
    st.set_page_config(
        page_title="TOWER-CORE Structural Integrity Dashboard",
        page_icon="🗼",
        layout="wide"
    )
    
    st.title("🗼 TOWER-CORE Structural Integrity Dashboard")
    st.caption("A Critical Framework for Structural Integrity Assessment in Vertical Tower Systems")
    
    dashboard = Dashboard()
    dashboard.render()


if __name__ == "__main__":
    main()
