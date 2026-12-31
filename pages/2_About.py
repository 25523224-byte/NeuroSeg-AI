
import streamlit as st
import pandas as pd

from ui_components import (
    render_about_hero,
    render_section_header,
    render_glass_cards,
    render_workflow,
    render_footer
)


# ========================================
# 01. ABOUT HERO
# ========================================

render_about_hero()


# ========================================
# 02. PROJECT OVERVIEW
# ========================================

render_section_header(
    "ABOUT / 01",
    "Project Overview",
    "Understanding the motivation and purpose "
    "behind NeuroSeg AI."
)

st.write(
    "NeuroSeg AI is an educational deep learning "
    "application developed to explore automated "
    "segmentation of annotated abnormal regions "
    "in brain MRI images."
)

st.write(
    "Medical image segmentation involves identifying "
    "specific regions of interest within medical images. "
    "Unlike conventional image classification, "
    "segmentation provides spatial information "
    "at the pixel level."
)

st.write(
    "This project integrates a trained U-Net model "
    "with an interactive web application, allowing "
    "users to explore segmentation predictions, "
    "probability maps, and model evaluation results."
)


render_glass_cards([

    {
        "icon": "brain",
        "label": "Learning Paradigm",
        "value": "Supervised",
        "description": "Labeled training data",
        "color": "ocean"
    },

    {
        "icon": "layers",
        "label": "Architecture",
        "value": "U-Net",
        "description": "Deep learning model",
        "color": "jade"
    },

    {
        "icon": "chart",
        "label": "Framework",
        "value": "PyTorch",
        "description": "Model development",
        "color": "gold"
    }

])


st.divider()


# ========================================
# 03. ARTIFICIAL INTELLIGENCE METHODOLOGY
# ========================================

render_section_header(
    "ABOUT / 02",
    "AI Methodology",
    "The machine learning approach used "
    "in NeuroSeg AI."
)


methodology = pd.DataFrame({

    "Aspect": [

        "Artificial Intelligence Domain",
        "Learning Paradigm",
        "Learning Approach",
        "Prediction Task",
        "Segmentation Type",
        "Neural Network Architecture",
        "Output Classes"

    ],

    "Specification": [

        "Computer Vision",
        "Supervised Learning",
        "Deep Learning",
        "Pixel-wise Classification",
        "Binary Semantic Segmentation",
        "U-Net",
        "Background and Foreground"

    ]

})


st.dataframe(
    methodology,
    hide_index=True,
    width="stretch"
)


with st.container(border=True):

    st.markdown("### Why Supervised Learning?")

    st.write(
        "The model learns from paired MRI images "
        "and annotated ground truth masks. "
        "During training, predicted masks are "
        "compared with their corresponding labels "
        "to optimize model parameters."
    )


with st.container(border=True):

    st.markdown(
        "### Classification or Regression?"
    )

    st.write(
        "NeuroSeg AI performs binary classification "
        "at the pixel level. Each pixel is assigned "
        "to either the background class or the "
        "annotated abnormal-region class."
    )

    st.latex(
        r"""
        \hat{y}_{ij} =
        \begin{cases}
        1, & p_{ij} \geq 0.5 \\
        0, & p_{ij} < 0.5
        \end{cases}
        """
    )

    st.caption(
        "The probability threshold converts model "
        "outputs into a binary segmentation mask."
    )


st.divider()


# ========================================
# 04. MODEL ARCHITECTURE
# ========================================

render_section_header(
    "ABOUT / 03",
    "U-Net Architecture",
    "An encoder-decoder convolutional neural "
    "network for image segmentation."
)


render_glass_cards([

    {
        "icon": "layers",
        "label": "Parameters",
        "value": "1.93M",
        "description": "1,928,417 parameters",
        "color": "ocean"
    },

    {
        "icon": "scan",
        "label": "Input",
        "value": "128 × 128",
        "description": "Three-channel image",
        "color": "jade"
    },

    {
        "icon": "target",
        "label": "Output",
        "value": "128 × 128",
        "description": "Single-channel mask",
        "color": "gold"
    }

])


with st.container(border=True):

    st.markdown("### Architecture Flow")

    st.graphviz_chart(
        """
        digraph UNet {

            graph [
                bgcolor="transparent",
                rankdir=TB,
                nodesep=0.45,
                ranksep=0.55
            ]

            node [
                shape=box,
                style="rounded,filled",
                fontname="Inter",
                fontsize=11,
                margin="0.18,0.12",
                color="#336657"
            ]

            edge [
                color="#7BA1A0",
                penwidth=1.6,
                arrowsize=0.7
            ]

            Input [
                label="Input MRI\\n3 × 128 × 128",
                fillcolor="#D8B986",
                fontcolor="#003A6C"
            ]

            E1 [
                label="Encoder 1\\n32 channels",
                fillcolor="#003A6C",
                fontcolor="white"
            ]

            E2 [
                label="Encoder 2\\n64 channels",
                fillcolor="#003A6C",
                fontcolor="white"
            ]

            E3 [
                label="Encoder 3\\n128 channels",
                fillcolor="#003A6C",
                fontcolor="white"
            ]

            B [
                label="Bottleneck\\n256 channels",
                fillcolor="#7BA1A0",
                fontcolor="#003A6C"
            ]

            D3 [
                label="Decoder 3\\n128 channels",
                fillcolor="#336657",
                fontcolor="white"
            ]

            D2 [
                label="Decoder 2\\n64 channels",
                fillcolor="#336657",
                fontcolor="white"
            ]

            D1 [
                label="Decoder 1\\n32 channels",
                fillcolor="#336657",
                fontcolor="white"
            ]

            Output [
                label="Output Logits\\n1 × 128 × 128",
                fillcolor="#D8B986",
                fontcolor="#003A6C"
            ]

            Input -> E1
            E1 -> E2
            E2 -> E3
            E3 -> B
            B -> D3
            D3 -> D2
            D2 -> D1
            D1 -> Output

            E1 -> D1 [
                style=dashed,
                constraint=false,
                color="#B28B48"
            ]

            E2 -> D2 [
                style=dashed,
                constraint=false,
                color="#B28B48"
            ]

            E3 -> D3 [
                style=dashed,
                constraint=false,
                color="#B28B48"
            ]

            {rank=same; E1; D1}
            {rank=same; E2; D2}
            {rank=same; E3; D3}
            {rank=same; Input; Output}
        }
        """,
        width="stretch"
    )

    st.caption(
        "Simplified representation of the implemented "
        "U-Net architecture. Dashed lines represent "
        "skip connections."
    )


col1, col2, col3 = st.columns(3)


with col1:

    with st.container(border=True):

        st.markdown("### Encoder")

        st.write(
            "Extracts hierarchical image features "
            "while reducing spatial resolution."
        )


with col2:

    with st.container(border=True):

        st.markdown("### Bottleneck")

        st.write(
            "Processes high-level image features "
            "at the lowest spatial resolution."
        )


with col3:

    with st.container(border=True):

        st.markdown("### Decoder")

        st.write(
            "Reconstructs spatial resolution using "
            "upsampling and encoder skip connections."
        )


st.divider()


# ========================================
# 05. INFERENCE WORKFLOW
# ========================================

render_section_header(
    "ABOUT / 04",
    "How It Works",
    "From uploaded MRI image to "
    "segmentation visualization."
)


render_workflow([

    {
        "title": "MRI Image Input",
        "description": (
            "Upload a compatible three-channel "
            "brain MRI image in TIFF or PNG format."
        )
    },

    {
        "title": "Image Preprocessing",
        "description": (
            "Decode the image, convert it to RGB, "
            "resize it to 128 × 128 pixels, "
            "and normalize pixel values to [0, 1]."
        )
    },

    {
        "title": "U-Net Inference",
        "description": (
            "The pretrained model extracts image "
            "features and produces pixel-level logits."
        )
    },

    {
        "title": "Probability Estimation",
        "description": (
            "Apply the sigmoid function to convert "
            "logits into pixel-level scores between "
            "zero and one."
        )
    },

    {
        "title": "Binary Mask Generation",
        "description": (
            "Apply a threshold of 0.5 to classify "
            "each pixel as background or foreground."
        )
    },

    {
        "title": "Result Visualization",
        "description": (
            "Display the predicted mask, MRI overlay, "
            "probability heatmap, and predicted "
            "foreground area."
        )
    }

])


st.caption(
    "The inference process uses an already trained "
    "model. No model retraining occurs when "
    "a user uploads an image."
)


st.divider()


# ========================================
# 06. TRAINING METHODOLOGY
# ========================================

render_section_header(
    "ABOUT / 05",
    "Training Methodology",
    "Dataset preparation, model optimization, "
    "and evaluation strategy."
)


with st.container(border=True):

    st.markdown("### Dataset")

    st.write(
        "The model was trained using the LGG MRI "
        "Segmentation dataset, containing brain MRI "
        "images and corresponding manually annotated "
        "FLAIR abnormality masks."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "MRI Slices",
        "3,929"
    )

    col2.metric(
        "Patients",
        "110"
    )

    col3.metric(
        "Image Resolution",
        "128 × 128"
    )


    dataset_split = pd.DataFrame({

        "Subset": [
            "Training",
            "Validation",
            "Testing"
        ],

        "Patients": [
            77,
            16,
            17
        ],

        "MRI Slices": [
            2750,
            618,
            561
        ]

    })


    st.dataframe(
        dataset_split,
        hide_index=True,
        width="stretch"
    )

    st.caption(
        "The dataset was split at the patient level "
        "to avoid patient overlap between training, "
        "validation, and testing subsets."
    )


with st.container(border=True):

    st.markdown("### Training Configuration")

    configuration = pd.DataFrame({

        "Parameter": [

            "Architecture",
            "Framework",
            "Training Environment",
            "GPU",
            "Epochs",
            "Batch Size",
            "Optimizer",
            "Learning Rate",
            "Loss Function",
            "Checkpoint Selection",
            "Inference Threshold"

        ],

        "Value": [

            "U-Net",
            "PyTorch",
            "Google Colab",
            "NVIDIA Tesla T4",
            "10",
            "16",
            "Adam",
            "0.001",
            "BCE + Dice Loss",
            "Minimum validation loss",
            "0.5"

        ]

    })

    st.dataframe(
        configuration,
        hide_index=True,
        width="stretch"
    )


with st.container(border=True):

    st.markdown("### Combined Loss Function")

    st.latex(
        r"""
        \mathcal{L}_{total}
        =
        0.5\mathcal{L}_{BCE}
        +
        0.5\mathcal{L}_{Dice}
        """
    )

    st.write(
        "Binary cross-entropy measures pixel-level "
        "classification errors, while Dice Loss "
        "encourages overlap between predicted "
        "and ground truth masks."
    )

    st.write(
        "The combination helps address the "
        "foreground-background imbalance commonly "
        "encountered in image segmentation."
    )


st.divider()


# ========================================
# 07. TECHNOLOGY STACK
# ========================================

render_section_header(
    "ABOUT / 06",
    "Technology Stack",
    "Tools and technologies supporting "
    "model development and deployment."
)


technologies = [

    (
        "Python",
        "Primary programming language."
    ),

    (
        "PyTorch",
        "Neural network development, training, "
        "and model inference."
    ),

    (
        "OpenCV",
        "Image decoding, preprocessing, "
        "and heatmap generation."
    ),

    (
        "NumPy",
        "Numerical operations and image arrays."
    ),

    (
        "Pandas",
        "Evaluation data processing and analysis."
    ),

    (
        "Altair",
        "Interactive model performance visualization."
    ),

    (
        "Streamlit",
        "Interactive web application framework."
    ),

    (
        "Google Colab",
        "GPU-accelerated model training environment."
    ),

    (
        "HTML & CSS",
        "Custom visual design and interface styling."
    )

]


for start in range(0, len(technologies), 3):

    columns = st.columns(3)

    for column, technology in zip(
        columns,
        technologies[start:start + 3]
    ):

        with column:

            with st.container(border=True):

                st.markdown(
                    f"### {technology[0]}"
                )

                st.write(
                    technology[1]
                )


st.divider()


# ========================================
# 08. RESPONSIBLE AI
# ========================================

render_section_header(
    "ABOUT / 07",
    "Responsible Artificial Intelligence",
    "Transparency, limitations, and responsible "
    "use of medical imaging technology."
)


with st.container(border=True):

    st.markdown("### Intended Use")

    st.write(
        "NeuroSeg AI is designed for educational "
        "demonstration and experimental research "
        "in deep learning image segmentation."
    )


with st.container(border=True):

    st.markdown("### Known Limitations")

    st.markdown("""
- The model processes individual 2D MRI slices.
- Input images must match the training data format.
- Resizing may remove fine spatial details.
- False positive and false negative predictions
  may occur.
- The model has not been externally validated
  on independent clinical datasets.
- Probability scores are not calibrated
  clinical confidence estimates.
- Predicted foreground area is not a physical
  tumor size or volume measurement.
    """)


with st.container(border=True):

    st.markdown("### Data Privacy")

    st.write(
        "Users should only upload public research "
        "images or appropriately de-identified data "
        "that they are authorized to use."
    )

    st.write(
        "This educational prototype has not undergone "
        "a formal clinical privacy or security audit."
    )


st.warning(
    "NeuroSeg AI is not a medical diagnostic tool. "
    "Its predictions must not be used to determine "
    "diagnosis, treatment, or patient care."
)


st.divider()


# ========================================
# 09. DEVELOPER PROFILE
# ========================================

render_section_header(
    "ABOUT / 08",
    "Meet the Developer",
    "The student behind NeuroSeg AI."
)


st.html("""
<div class="neuro-developer-profile">

    <div class="neuro-developer-avatar">
        MN
    </div>

    <div class="neuro-developer-role">
        STUDENT DEVELOPER
    </div>

    <div class="neuro-developer-name">
        Madina Nurbaiti
    </div>

    <div class="neuro-developer-institution">
        Informatics International Program<br>
        Faculty of Industrial Technology<br>
        Universitas Islam Indonesia
    </div>

</div>
""")


st.divider()


# ========================================
# 10. REFERENCES
# ========================================

render_section_header(
    "ABOUT / 09",
    "References & Resources",
    "Scientific foundations and technical "
    "resources used in this project."
)


with st.container(border=True):

    st.markdown("""
**1. U-Net Architecture**

Ronneberger, O., Fischer, P., & Brox, T. (2015).
U-Net: Convolutional Networks for Biomedical
Image Segmentation. MICCAI 2015.

[Read the original paper](https://arxiv.org/abs/1505.04597)

**2. Brain MRI Segmentation Dataset**

LGG MRI Segmentation Dataset.

[Access the dataset on Kaggle](https://www.kaggle.com/datasets/mateuszbuda/lgg-mri-segmentation)

**3. PyTorch Documentation**

[PyTorch official documentation](https://pytorch.org/docs/stable/index.html)

**4. Streamlit Documentation**

[Streamlit official documentation](https://docs.streamlit.io/)

**5. OpenCV Documentation**

[OpenCV official documentation](https://docs.opencv.org/)
    """)


# ========================================
# 11. APPLICATION FOOTER
# ========================================

render_footer()
