
import streamlit as st
import numpy as np
import cv2

from model import load_model

from utils import (
    preprocess_image,
    predict_mask,
    create_overlay,
    calculate_area,
    generate_segmentation_summary
)

from ui_components import (
    render_hero,
    render_overview,
    render_section_header,
    render_image_header,
    render_analysis_metrics,
    render_segmentation_summary,
    render_footer
)


# ========================================
# 01. LOAD TRAINED MODEL
# ========================================

@st.cache_resource
def get_model():

    return load_model()


model = get_model()


# ========================================
# 02. APPLICATION HEADER
# ========================================

render_hero()

render_overview()


render_section_header(
    "RESEARCH WORKSPACE",
    "MRI Segmentation",
    "Explore AI-powered brain MRI segmentation "
    "using a trained U-Net model."
)

st.write(
    "NeuroSeg AI is an educational deep learning "
    "application designed to segment abnormal "
    "regions in compatible brain MRI images."
)


# ========================================
# 03. UPLOAD MRI IMAGE
# ========================================

render_section_header(
    "INPUT WORKSPACE / 01",
    "Upload MRI Image",
    "Provide a compatible MRI image to begin "
    "the segmentation process."
)

st.info(
    "Upload a compatible three-channel MRI image "
    "from the LGG MRI segmentation dataset "
    "or an equivalent preprocessed image."
)

uploaded_file = st.file_uploader(
    "Choose an MRI image",
    type=["tif", "tiff", "png"],
    help="Supported formats: TIFF, TIF, and PNG."
)


# ========================================
# 04. IMAGE PREPROCESSING
# ========================================

if uploaded_file is not None:

    try:

        image = preprocess_image(uploaded_file)

        st.success(
            "MRI image uploaded successfully!"
        )

        with st.container(border=True):

            preview_col, detail_col = st.columns(
                [1, 1]
            )

            with preview_col:

                render_image_header(
                    "01",
                    "PREVIEW",
                    "MRI Input"
                )

                st.image(
                    image,
                    width=280
                )

            with detail_col:

                st.markdown("### Image Information")

                st.write(
                    "**File name:**",
                    uploaded_file.name
                )

                st.write(
                    "**File size:**",
                    f"{uploaded_file.size / 1024:.2f} KB"
                )

                st.write(
                    "**Model input:** 128 × 128 pixels"
                )

                st.write(
                    "**Color channels:** 3 (RGB)"
                )

                st.caption(
                    "The uploaded image has been resized "
                    "and normalized for model inference."
                )


        # ========================================
        # 05. AI SEGMENTATION
        # ========================================

        if st.button(
            "Run AI Segmentation",
            type="primary",
            icon=":material/neurology:",
            width="stretch"
        ):

            # Remove previous prediction

            st.session_state.pop(
                "result",
                None
            )

            with st.spinner(
                "Analyzing MRI image..."
            ):

                probability, mask = predict_mask(
                    model,
                    image
                )

                overlay = create_overlay(
                    image,
                    mask
                )

                area = calculate_area(mask)


            # Store prediction results

            st.session_state["result"] = {

                "image": image,

                "probability": probability,

                "mask": mask,

                "overlay": overlay,

                "area": area,

                "file_bytes": uploaded_file.getvalue()
            }


        # ========================================
        # 06. RETRIEVE PREDICTION RESULTS
        # ========================================

        result = st.session_state.get("result")

        if (
            result is not None
            and result["file_bytes"]
            == uploaded_file.getvalue()
        ):

            image = result["image"]

            probability = result["probability"]

            mask = result["mask"]

            overlay = result["overlay"]

            area = result["area"]


            st.divider()

            st.success(
                "Segmentation completed successfully!"
            )


            # ========================================
            # 07. SEGMENTATION VISUALIZATION
            # ========================================

            render_section_header(
                "ANALYSIS WORKSPACE / 01",
                "Segmentation Results",
                "Compare the original MRI image, "
                "predicted binary mask, and "
                "segmentation overlay."
            )

            col1, col2, col3 = st.columns(3)


            # Original MRI

            with col1:

                with st.container(border=True):

                    render_image_header(
                        "01",
                        "INPUT",
                        "Original MRI"
                    )

                    st.image(
                        image,
                        width="stretch"
                    )

                    st.caption(
                        "Preprocessed input · 128 × 128"
                    )


            # Predicted binary mask

            with col2:

                with st.container(border=True):

                    render_image_header(
                        "02",
                        "PREDICTION",
                        "Binary Mask"
                    )

                    st.image(
                        (mask * 255).astype(np.uint8),
                        width="stretch"
                    )

                    st.caption(
                        "Segmentation threshold · 0.50"
                    )


            # Segmentation overlay

            with col3:

                with st.container(border=True):

                    render_image_header(
                        "03",
                        "OUTPUT",
                        "MRI Overlay"
                    )

                    st.image(
                        overlay,
                        width="stretch"
                    )

                    st.caption(
                        "Highlighted predicted region"
                    )


            # ========================================
            # 08. QUANTITATIVE ANALYSIS
            # ========================================

            render_section_header(
                "ANALYSIS WORKSPACE / 02",
                "Quantitative Analysis",
                "Pixel-level measurements of the "
                "predicted segmentation region."
            )

            segmented_pixels = int(
                np.count_nonzero(mask)
            )

            total_pixels = int(
                mask.size
            )


            # Render reusable glass cards

            render_analysis_metrics(
                area,
                segmented_pixels,
                total_pixels
            )


            st.caption(
                "Predicted area represents the proportion "
                "of segmented pixels in the resized 2D image. "
                "It does not represent physical tumor size "
                "or volume."
            )


            # Additional segmentation information

            if segmented_pixels == 0:

                st.info(
                    "No pixels exceeded the segmentation "
                    "threshold. This does not establish "
                    "the absence of a tumor or abnormality."
                )


            # ========================================
            # 09. SEGMENTATION PROBABILITY MAP
            # ========================================

            render_section_header(
                "ANALYSIS WORKSPACE / 03",
                "Segmentation Summary",
                "Understanding AI predictions through simple explanations."
            )

            summary = generate_segmentation_summary(mask)
            render_segmentation_summary(summary)


            # Convert probabilities to uint8

            probability_uint8 = (
                np.clip(probability, 0, 1) * 255
            ).astype(np.uint8)


            # Generate probability heatmap

            heatmap = cv2.applyColorMap(
                probability_uint8,
                cv2.COLORMAP_JET
            )


            # Convert BGR to RGB

            heatmap = cv2.cvtColor(
                heatmap,
                cv2.COLOR_BGR2RGB
            )


            with st.container(border=True):

                heat_col, info_col = st.columns(
                    [1, 1]
                )


                # Heatmap visualization

                with heat_col:

                    render_image_header(
                        "04",
                        "VISUALIZATION",
                        "Probability Heatmap"
                    )

                    st.image(
                        heatmap,
                        width="stretch"
                    )


                    # Heatmap color legend

                    st.html("""
                    <div class="neuro-heatmap-legend">

                        <div class="neuro-heatmap-gradient">
                        </div>

                        <div class="neuro-heatmap-labels">

                            <span>0.0</span>

                            <span>0.5</span>

                            <span>1.0</span>

                        </div>

                    </div>
                    """)

                    st.caption(
                        "Pixel-level model probability"
                    )


                # Heatmap interpretation

                with info_col:

                    st.markdown(
                        "### Understanding the map"
                    )

                    st.markdown(
                        "The probability map visualizes "
                        "the model's predicted probability "
                        "for each pixel before applying "
                        "the segmentation threshold."
                    )

                    st.markdown(
                        "- **Blue:** Lower predicted probability\n"
                        "- **Green:** Intermediate probability\n"
                        "- **Red:** Higher predicted probability"
                    )

                    st.divider()

                    st.write(
                        "**Segmentation threshold:** 0.50"
                    )

                    st.caption(
                        "These values are model outputs, "
                        "not calibrated clinical confidence "
                        "or diagnostic certainty."
                    )


            # ========================================
            # 10. EXPORT SEGMENTATION RESULTS
            # ========================================

            render_section_header(
                "ANALYSIS WORKSPACE / 04",
                "Export Results",
                "Download the generated segmentation "
                "mask for further research or analysis."
            )


            with st.container(border=True):

                export_col, button_col = st.columns(
                    [1, 1]
                )


                with export_col:

                    st.markdown(
                        "### Binary Segmentation Mask"
                    )

                    st.write(
                        "**Format:** PNG"
                    )

                    st.write(
                        "**Resolution:** 128 × 128 pixels"
                    )

                    st.caption(
                        "Black represents predicted background. "
                        "White represents predicted foreground."
                    )


                with button_col:

                    success, encoded_mask = cv2.imencode(
                        ".png",
                        (mask * 255).astype(np.uint8)
                    )

                    if success:

                        st.download_button(

                            label="Download Segmentation Mask",

                            data=encoded_mask.tobytes(),

                            file_name="neuroseg_prediction_mask.png",

                            mime="image/png",

                            icon=":material/download:",

                            width="stretch"
                        )

                    else:

                        st.error(
                            "Unable to generate the mask file."
                        )


        # Image uploaded, prediction not yet generated

        else:

            st.info(
                "Your MRI image is ready. Select "
                "'Run AI Segmentation' to generate "
                "the prediction."
            )


    # ========================================
    # 11. ERROR HANDLING
    # ========================================

    except Exception as error:

        st.error(
            f"An error occurred: {error}"
        )


# ========================================
# 12. EMPTY UPLOAD STATE
# ========================================

else:

    st.session_state.pop(
        "result",
        None
    )

    st.info(
        "Please upload a compatible MRI image "
        "to begin the segmentation process."
    )

# ========================================
# 13. APPLICATION FOOTER
# ========================================

st.warning(
    "NeuroSeg AI is a research and educational "
    "prototype. Its predictions must not be used "
    "for medical diagnosis or treatment decisions."
)

render_footer()