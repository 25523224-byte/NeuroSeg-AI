import streamlit as st

from ui_components import (
    load_css,
    render_sidebar_brand,
    render_sidebar_details
)


st.set_page_config(
    page_title="NeuroSeg AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)


load_css()

render_sidebar_brand()


# MRI Segmentation

segmentation_page = st.Page(
    "mri_segmentation.py",
    title="MRI Segmentation",
    icon=":material/neurology:",
    default=True
)


# Model Performance

performance_page = st.Page(
    "pages/1_Model_Performance.py",
    title="Model Performance",
    icon=":material/monitoring:"
)


# About NeuroSeg AI

about_page = st.Page(
    "pages/2_About.py",
    title="About NeuroSeg AI",
    icon=":material/info:"
)


# Navigation

navigation = st.navigation({

    "Workspace": [
        segmentation_page,
        performance_page
    ],

    "Information": [
        about_page
    ]

})


render_sidebar_details()

navigation.run()