
import streamlit as st
import base64

from pathlib import Path
from html import escape


# ========================================
# PROJECT PATHS
# ========================================

BASE_DIR = Path(__file__).resolve().parent

CSS_PATH = BASE_DIR / "assets" / "style.css"


# ========================================
# SVG ICON LIBRARY
# ========================================

ICONS = {

    "brain": """
        <svg xmlns="http://www.w3.org/2000/svg"
             viewBox="0 0 24 24"
             width="28"
             height="28"
             fill="none"
             stroke="currentColor"
             stroke-width="1.5"
             stroke-linecap="round"
             stroke-linejoin="round">

            <path d="M12 5
                     C8 -1 2 4 4 9
                     C0 12 3 18 7 18
                     C7 23 12 21 12 18
                     V5Z"/>

            <path d="M12 5
                     C16 -1 22 4 20 9
                     C24 12 21 18 17 18
                     C17 23 12 21 12 18"/>

            <path d="M4 9 Q10 8 9 14"/>

            <path d="M20 9 Q14 8 15 14"/>

        </svg>
    """,

    "target": """
        <svg xmlns="http://www.w3.org/2000/svg"
             viewBox="0 0 24 24"
             width="28"
             height="28"
             fill="none"
             stroke="currentColor"
             stroke-width="1.5"
             stroke-linecap="round"
             stroke-linejoin="round">

            <circle cx="12" cy="12" r="8"/>

            <circle cx="12" cy="12" r="4"/>

            <path d="M12 1V5"/>

            <path d="M12 19V23"/>

            <path d="M1 12H5"/>

            <path d="M19 12H23"/>

        </svg>
    """,

    "layers": """
        <svg xmlns="http://www.w3.org/2000/svg"
             viewBox="0 0 24 24"
             width="28"
             height="28"
             fill="none"
             stroke="currentColor"
             stroke-width="1.5"
             stroke-linecap="round"
             stroke-linejoin="round">

            <path d="M12 2L22 7L12 12L2 7Z"/>

            <path d="M2 12L12 17L22 12"/>

            <path d="M2 17L12 22L22 17"/>

        </svg>
    """,

    "scan": """
        <svg xmlns="http://www.w3.org/2000/svg"
             viewBox="0 0 24 24"
             width="28"
             height="28"
             fill="none"
             stroke="currentColor"
             stroke-width="1.5"
             stroke-linecap="round"
             stroke-linejoin="round">

            <path d="M8 3H3V8"/>

            <path d="M16 3H21V8"/>

            <path d="M21 16V21H16"/>

            <path d="M8 21H3V16"/>

            <circle cx="12" cy="12" r="4"/>

        </svg>
    """,

    "chart": """
        <svg xmlns="http://www.w3.org/2000/svg"
             viewBox="0 0 24 24"
             width="28"
             height="28"
             fill="none"
             stroke="currentColor"
             stroke-width="1.5"
             stroke-linecap="round"
             stroke-linejoin="round">

            <path d="M3 3V21H21"/>

            <path d="M7 15L11 10L15 13L21 5"/>

        </svg>
    """,

    "database": """
        <svg xmlns="http://www.w3.org/2000/svg"
             viewBox="0 0 24 24"
             width="28"
             height="28"
             fill="none"
             stroke="currentColor"
             stroke-width="1.5"
             stroke-linecap="round"
             stroke-linejoin="round">

            <ellipse cx="12" cy="5" rx="8" ry="3"/>

            <path d="M4 5V19"/>

            <path d="M20 5V19"/>

            <path d="M4 12C4 16 20 16 20 12"/>

            <path d="M4 19C4 23 20 23 20 19"/>

        </svg>
    """
}


# ========================================
# SVG TO BASE64 IMAGE
# ========================================

def get_icon_image(icon_name, color="ocean"):

    # Get icon from the trusted icon library

    svg = ICONS.get(
        icon_name,
        ICONS["layers"]
    )

    # Select high-contrast icon color

    if color == "gold":

        stroke_color = "#003A6C"

    else:

        stroke_color = "#FFFFFF"

    # Replace dynamic SVG color

    svg = svg.replace(
        "currentColor",
        stroke_color
    )

    # Convert SVG into Base64

    encoded_svg = base64.b64encode(
        svg.encode("utf-8")
    ).decode("utf-8")

    # Return image element

    return (
        f'<img class="neuro-svg-icon" '
        f'src="data:image/svg+xml;base64,{encoded_svg}" '
        f'alt="" aria-hidden="true">'
    )


# ========================================
# LOAD CUSTOM CSS
# ========================================

def load_css():

    if CSS_PATH.exists():

        css = CSS_PATH.read_text(
            encoding="utf-8"
        )

        st.html(
            f"<style>{css}</style>"
        )

    else:

        st.warning(
            "Custom stylesheet not found."
        )


# ========================================
# BRAND HEADER
# ========================================

def render_brand_header():

    html = """
<div class="neuro-brand-header">

    <div class="neuro-brand">
        neuroseg<span>.ai</span>
    </div>

    <div class="neuro-workspace">
        RESEARCH WORKSPACE
    </div>

</div>
"""

    st.html(html)


# ========================================
# ANIMATED HERO BANNER
# ========================================

def render_hero():

    # Display branding above hero banner

    render_brand_header()

    # Display animated hero

    html = """
<div class="neuro-hero">

    <div class="glass-ring"
         aria-hidden="true">
    </div>

    <div class="glass-cube"
         aria-hidden="true">
    </div>

    <div class="glass-sphere"
         aria-hidden="true">
    </div>

    <div class="neuro-hero-content">

        <div class="neuro-eyebrow">

            INTELLIGENT MEDICAL IMAGING

        </div>

        <h1>

            Beyond the visible.

        </h1>

        <p>

            Exploring brain MRI segmentation
            through deep learning.

        </p>

        <div class="neuro-hero-footer">

            PRECISION · RESEARCH · INNOVATION

        </div>

    </div>

</div>
"""

    st.html(html)


# ========================================
# REUSABLE THIN GLASS CARDS
# ========================================

def render_glass_cards(cards):

    html = '<div class="neuro-card-grid">'

    for card in cards:

        # Get card information

        icon_name = str(
            card.get("icon", "layers")
        )

        label = escape(
            str(card["label"])
        )

        value = escape(
            str(card["value"])
        )

        description = escape(
            str(card["description"])
        )

        color = card.get(
            "color",
            "ocean"
        )

        # Validate card color

        if color not in [
            "ocean",
            "jade",
            "gold"
        ]:

            color = "ocean"

        # Generate SVG image

        icon_image = get_icon_image(
            icon_name,
            color
        )

        # Build individual glass card

        html += f"""
<div class="neuro-glass-card {color}">

    <div class="neuro-card-icon"
         aria-hidden="true">

        {icon_image}

    </div>

    <div class="neuro-card-label">

        {label}

    </div>

    <div class="neuro-card-value">

        {value}

    </div>

    <div class="neuro-card-description">

        {description}

    </div>

</div>
"""

    # Close card grid

    html += "</div>"

    # Render cards

    st.html(html)


# ========================================
# HOME PAGE OVERVIEW
# ========================================

def render_overview():

    cards = [

        {
            "icon": "brain",
            "label": "Architecture",
            "value": "U-Net",
            "description": "Deep learning",
            "color": "ocean"
        },

        {
            "icon": "target",
            "label": "Dice Score",
            "value": "65.67%",
            "description": "Test evaluation",
            "color": "jade"
        },

        {
            "icon": "layers",
            "label": "MRI Slices",
            "value": "3,929",
            "description": "Total dataset",
            "color": "gold"
        }

    ]

    render_glass_cards(cards)

# ========================================
# SHARED SIDEBAR COMPONENTS
# ========================================

def render_sidebar_brand():

    html = """
    <div class="neuro-sidebar-brand">

        <div class="neuro-sidebar-logo">
            NS
        </div>

        <div>
            <div class="neuro-sidebar-title">
                neuroseg<span>.ai</span>
            </div>

            <div class="neuro-sidebar-subtitle">
                Research workspace
            </div>
        </div>

    </div>
    """

    with st.sidebar:
        st.html(html)


def render_sidebar_details():

    html = """
    <div class="neuro-sidebar-section">

        <div class="neuro-sidebar-heading">
            MODEL SPECIFICATIONS
        </div>

        <div class="neuro-spec-row">
            <span>Architecture</span>
            <strong>U-Net</strong>
        </div>

        <div class="neuro-spec-row">
            <span>Framework</span>
            <strong>PyTorch</strong>
        </div>

        <div class="neuro-spec-row">
            <span>Input size</span>
            <strong>128 × 128</strong>
        </div>

        <div class="neuro-spec-row">
            <span>Device</span>
            <strong>CPU</strong>
        </div>

        <div class="neuro-spec-row">
            <span>Threshold</span>
            <strong>0.50</strong>
        </div>

    </div>

    <div class="neuro-sidebar-notice">

        <strong>Research prototype</strong>

        <p>
            For educational and research purposes
            only. Not intended for clinical diagnosis.
        </p>

    </div>

    <div class="neuro-sidebar-footer">
        NEUROSEG AI · VERSION 1.0
    </div>
    """

    with st.sidebar:
        st.html(html)

# ========================================
# SEGMENTATION RESULTS COMPONENTS
# ========================================

def render_section_header(eyebrow, title, description):

    html = f"""
    <div class="neuro-section-header">

        <div class="neuro-section-eyebrow">
            {escape(eyebrow)}
        </div>

        <h2>{escape(title)}</h2>

        <p>{escape(description)}</p>

    </div>
    """

    st.html(html)


def render_image_header(number, category, title):

    html = f"""
    <div class="neuro-image-header">

        <div class="neuro-image-category">
            {escape(number)} / {escape(category)}
        </div>

        <div class="neuro-image-title">
            {escape(title)}
        </div>

    </div>
    """

    st.html(html)


def render_analysis_metrics(area, segmented_pixels, total_pixels):

    cards = [

        {
            "icon": "scan",
            "label": "Predicted Area",
            "value": f"{area:.2f}%",
            "description": "Image area ratio",
            "color": "ocean"
        },

        {
            "icon": "target",
            "label": "Segmented Pixels",
            "value": f"{segmented_pixels:,}",
            "description": "Predicted foreground",
            "color": "jade"
        },

        {
            "icon": "layers",
            "label": "Total Pixels",
            "value": f"{total_pixels:,}",
            "description": "Resized image",
            "color": "gold"
        }

    ]

    render_glass_cards(cards)


# ========================================
# PERFORMANCE DASHBOARD HERO
# ========================================

def render_performance_hero():

    render_brand_header()

    st.html("""
    <div class="neuro-hero">

        <div class="glass-ring"></div>
        <div class="glass-cube"></div>
        <div class="glass-sphere"></div>

        <div class="neuro-hero-content">

            <div class="neuro-hero-eyebrow">
                INTELLIGENT MEDICAL IMAGING
            </div>

            <h1>Beyond the metrics.</h1>

            <p>
                Exploring the performance,
                reliability, and limitations
                of deep learning segmentation.
            </p>

            <div class="neuro-hero-footer">
                EVALUATION · TRANSPARENCY · RESEARCH
            </div>

        </div>

    </div>
    """)


# ========================================
# REUSABLE APPLICATION FOOTER
# ========================================

def render_footer():

    st.divider()

    st.html("""
    <div class="neuro-app-footer">

        <div class="neuro-footer-brand">
            neuroseg<span>.ai</span>
        </div>

        <div class="neuro-footer-description">
            Deep Learning Educational Project
        </div>

        <div class="neuro-footer-credit">
            Designed &amp; Developed by
        </div>

        <div class="neuro-footer-author">
            Madina Nurbaiti
        </div>

        <div class="neuro-footer-university">
            Informatics International Program<br>
            Universitas Islam Indonesia
        </div>

        <div class="neuro-footer-version">
            RESEARCH · EDUCATION · VERSION 1.0
        </div>

    </div>
    """)

# ========================================
# ABOUT PAGE HERO
# ========================================

def render_about_hero():

    render_brand_header()

    st.html("""
    <div class="neuro-hero">

        <div class="glass-ring"></div>
        <div class="glass-cube"></div>
        <div class="glass-sphere"></div>

        <div class="neuro-hero-content">

            <div class="neuro-eyebrow">
                SCIENCE MEETS INTELLIGENCE
            </div>

            <h1>Beyond the algorithm.</h1>

            <p>
                An exploration of artificial intelligence,
                medical imaging, and responsible innovation.
            </p>

            <div class="neuro-hero-footer">
                DISCOVERY · INTELLIGENCE · RESPONSIBILITY
            </div>

        </div>

    </div>
    """)

# ========================================
# WORKFLOW COMPONENT
# ========================================

def render_workflow(steps):

    html = '<div class="neuro-workflow">'

    for index, step in enumerate(steps, start=1):

        title = escape(step["title"])
        description = escape(step["description"])

        html += f"""
        <div class="neuro-workflow-step">

            <div class="neuro-workflow-number">
                {index:02d}
            </div>

            <div class="neuro-workflow-content">

                <div class="neuro-workflow-title">
                    {title}
                </div>

                <div class="neuro-workflow-description">
                    {description}
                </div>

            </div>

        </div>
        """

        if index < len(steps):
            html += """
            <div class="neuro-workflow-arrow">
                ↓
            </div>
            """

    html += "</div>"

    st.html(html)

# ========================================
# HUMAN-READABLE SEGMENTATION SUMMARY
# ========================================

def render_segmentation_summary(summary):

    area = float(summary["area"])
    total = int(summary["total_pixels"])
    segmented = int(summary["segmented_pixels"])

    finding = escape(summary["finding"])
    pixel_text = escape(summary["pixel_explanation"])
    interpretation = escape(summary["interpretation"])

    # Visual pixel illustration
    pixel_grid = ""

    highlighted_cells = {
        19, 20, 26, 27, 28, 34, 35, 36, 43
    }

    for i in range(64):

        cell_class = (
            "neuro-pixel highlighted"
            if i in highlighted_cells
            else "neuro-pixel"
        )

        pixel_grid += (
            f'<div class="{cell_class}"></div>'
        )

    # Summary card
    html = f"""
    <div class="neuro-summary-card">

        <div class="neuro-summary-header">
            <div class="neuro-summary-eyebrow">
                AI-GENERATED EXPLANATION
            </div>

            <h3>Understanding Your Results</h3>

            <p>
                A simple guide to your segmentation results.
            </p>
        </div>

        <div class="neuro-summary-section">

            <h4>What does the result show?</h4>

            <p>{finding}</p>

        </div>

        <div class="neuro-summary-area">

            <div class="neuro-summary-value">
                {area:.2f}%
            </div>

            <div class="neuro-summary-label">
                Portion of the processed image
                highlighted by AI
            </div>

            <div class="neuro-summary-progress">
                <div class="neuro-summary-progress-fill"
                     style="width: {area:.4f}%;">
                </div>
            </div>

            <p>
                {segmented:,} out of {total:,} pixels
                were highlighted.
            </p>

        </div>

        <div class="neuro-summary-section">

            <h4>What is a pixel?</h4>

            <div class="neuro-pixel-education">

                <div class="neuro-pixel-visual">

                    <div class="neuro-pixel-grid">
                        {pixel_grid}
                    </div>

                    <div class="neuro-pixel-caption">
                        Illustrative pixel grid
                    </div>

                </div>

                <div class="neuro-pixel-explanation">

                    <p>{pixel_text}</p>

                    <p>
                        Each pixel is a tiny element
                        that contributes to the image
                        you see on your screen.
                    </p>

                </div>

            </div>

        </div>

        <div class="neuro-summary-section">

            <h4>How to read the visualizations</h4>

            <div class="neuro-summary-legend">

                <div class="neuro-summary-legend-item">

                    <span class="neuro-legend-red"></span>

                    <div>
                        <strong>Red overlay</strong>
                        <p>
                            Shows the areas highlighted
                            by the AI model.
                        </p>
                    </div>

                </div>

                <div class="neuro-summary-legend-item">

                    <span class="neuro-legend-mask"></span>

                    <div>
                        <strong>Black-and-white mask</strong>
                        <p>
                            White represents highlighted
                            areas. Black represents
                            areas below the prediction
                            threshold.
                        </p>
                    </div>

                </div>

                <div class="neuro-summary-legend-item">

                    <span class="neuro-legend-heatmap"></span>

                    <div>
                        <strong>Probability heatmap</strong>
                        <p>
                            Warmer colors represent higher
                            model prediction scores.
                            These scores are not clinical
                            confidence levels.
                        </p>
                    </div>

                </div>

            </div>

        </div>

        <div class="neuro-summary-notice">

            <strong>What does this result mean?</strong>

            <p>{interpretation}</p>

            <p>
                This application is an educational
                research prototype and is not intended
                for medical diagnosis.
            </p>

        </div>

    </div>
    """

    st.html(html)

    # Optional technical information

    with st.expander("Explore technical details"):

        st.markdown(f"""
        | Parameter | Value |
        |---|---:|
        | Total pixels | {total:,} |
        | Highlighted pixels | {segmented:,} |
        | Unhighlighted pixels | {total - segmented:,} |
        | Predicted image area | {area:.4f}% |
        | Prediction threshold | 0.50 |
        | Model architecture | U-Net |
        """)

        st.caption(
            "The percentage is calculated from the "
            "processed two-dimensional image, not "
            "the physical size or volume of a tumor."
        )