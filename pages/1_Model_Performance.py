import streamlit as st
import pandas as pd
import altair as alt

from pathlib import Path

from ui_components import (
    render_performance_hero,
    render_section_header,
    render_glass_cards,
    render_footer
)


# ========================================
# 01. FILE PATHS
# ========================================

BASE_DIR = Path(__file__).resolve().parent.parent

ASSETS_DIR = BASE_DIR / "assets"

RESULTS_DIR = BASE_DIR / "results"


# ========================================
# 02. DESIGN SYSTEM
# ========================================

OCEAN = "#003A6C"

JADE = "#336657"

TEAL = "#7BA1A0"

IVORY = "#E7E7DB"

CHAMPAGNE = "#D8B986"

WHITE = "#F8F8F2"


# ========================================
# 03. LOAD EVALUATION DATA
# ========================================

@st.cache_data
def load_evaluation_data():

    history = pd.read_csv(
        RESULTS_DIR / "training_history.csv"
    )

    results = pd.read_csv(
        RESULTS_DIR / "test_results.csv"
    )

    metrics = dict(
        zip(results["Metric"], results["Value"])
    )

    return history, results, metrics


try:

    history, results, metrics = load_evaluation_data()

except Exception as error:

    st.error(
        f"Unable to load evaluation data: {error}"
    )

    st.stop()


# ========================================
# 04. CHART DESIGN FUNCTION
# ========================================

def style_chart(chart):

    return (
        chart
        .configure_view(
            strokeOpacity=0
        )
        .configure_axis(
            labelFont="Inter",
            titleFont="Inter",
            labelColor=OCEAN,
            titleColor=OCEAN,
            gridColor="#D4DDD4",
            domainColor=TEAL,
            tickColor=TEAL
        )
        .configure_legend(
            labelFont="Inter",
            titleFont="Inter",
            labelColor=OCEAN,
            titleColor=OCEAN,
            orient="bottom"
        )
        .configure(
            background="transparent"
        )
    )


# ========================================
# 05. PERFORMANCE HERO
# ========================================

render_performance_hero()

render_section_header(
    "RESEARCH ANALYTICS",
    "Model Performance",
    "Evaluation of the trained U-Net model "
    "on the held-out LGG MRI test dataset."
)


# ========================================
# 06. TEST EVALUATION METRICS
# ========================================

render_section_header(
    "RESEARCH ANALYTICS / 01",
    "Test Evaluation Metrics",
    "Quantitative assessment of segmentation "
    "performance on unseen test patients."
)


render_glass_cards([
    {
        "icon": "target",
        "label": "Dice Score",
        "value": f"{metrics['Dice Score']:.2%}",
        "description": "Segmentation overlap",
        "color": "ocean"
    },
    {
        "icon": "layers",
        "label": "IoU",
        "value": f"{metrics['IoU']:.2%}",
        "description": "Intersection over union",
        "color": "jade"
    },
    {
        "icon": "scan",
        "label": "Precision",
        "value": f"{metrics['Precision']:.2%}",
        "description": "Positive pixel precision",
        "color": "gold"
    },
    {
        "icon": "chart",
        "label": "Recall",
        "value": f"{metrics['Recall']:.2%}",
        "description": "Positive pixel coverage",
        "color": "ocean"
    },
    {
        "icon": "target",
        "label": "Pixel Accuracy",
        "value": f"{metrics['Pixel Accuracy']:.2%}",
        "description": "Overall pixel correctness",
        "color": "jade"
    },
    {
        "icon": "scan",
        "label": "Negative Slice FP",
        "value": f"{metrics['Negative Slice FP Rate']:.2%}",
        "description": "False positive slice rate",
        "color": "gold"
    }
])


with st.container(border=True):

    st.markdown("### Understanding the Results")

    st.write(
        "Dice Score and IoU measure the overlap "
        "between predicted masks and ground truth masks."
    )

    st.write(
        "Precision is higher than recall, indicating "
        "that the model misses a substantial proportion "
        "of annotated positive pixels while producing "
        "relatively fewer false positive pixels."
    )

    st.info(
        "High pixel accuracy does not necessarily "
        "indicate high segmentation quality because "
        "background pixels dominate the dataset."
    )


st.divider()


# ========================================
# 07. DATASET OVERVIEW
# ========================================

render_section_header(
    "RESEARCH ANALYTICS / 02",
    "Dataset Overview",
    "Understanding the dataset composition "
    "and patient-level data distribution."
)


distribution = pd.DataFrame({

    "Dataset": [
        "Training",
        "Validation",
        "Testing"
    ],

    "MRI Slices": [
        2750,
        618,
        561
    ],

    "Patients": [
        77,
        16,
        17
    ]

})


render_glass_cards([

    {
        "icon": "database",
        "label": "MRI Slices",
        "value": f"{distribution['MRI Slices'].sum():,}",
        "description": "Total dataset",
        "color": "ocean"
    },

    {
        "icon": "brain",
        "label": "Patients",
        "value": str(distribution["Patients"].sum()),
        "description": "Unique patients",
        "color": "jade"
    },

    {
        "icon": "layers",
        "label": "Input Resolution",
        "value": "128 × 128",
        "description": "Resized MRI input",
        "color": "gold"
    }

])


with st.container(border=True):

    st.markdown("### Dataset Distribution")

    distribution_chart = (

        alt.Chart(distribution)

        .mark_bar(
            cornerRadiusEnd=5
        )

        .encode(

            x=alt.X(
                "MRI Slices:Q",
                title="Number of MRI Slices"
            ),

            y=alt.Y(
                "Dataset:N",
                sort=[
                    "Training",
                    "Validation",
                    "Testing"
                ],
                title=None
            ),

            color=alt.Color(
                "Dataset:N",

                scale=alt.Scale(
                    domain=[
                        "Training",
                        "Validation",
                        "Testing"
                    ],

                    range=[
                        OCEAN,
                        JADE,
                        CHAMPAGNE
                    ]
                ),

                legend=None
            ),

            tooltip=[
                "Dataset:N",
                "MRI Slices:Q",
                "Patients:Q"
            ]

        )

        .properties(
            height=230
        )

    )


    st.altair_chart(
        style_chart(distribution_chart),
        width="stretch"
    )


    st.dataframe(
        distribution,
        hide_index=True,
        width="stretch"
    )


    st.caption(
        "Patient-level splitting was applied to prevent "
        "the same patient from appearing in multiple "
        "dataset subsets."
    )


st.divider()


# ========================================
# 08. TRAINING HISTORY
# ========================================

render_section_header(
    "RESEARCH ANALYTICS / 03",
    "Training History",
    "Monitoring the learning behavior of the "
    "U-Net model across training epochs."
)


best_epoch = history.loc[
    history["val_loss"].idxmin()
]


best_dice_epoch = history.loc[
    history["val_dice"].idxmax()
]


render_glass_cards([

    {
        "icon": "target",
        "label": "Best Checkpoint",
        "value": f"Epoch {int(best_epoch['Epoch'])}",
        "description": "Lowest validation loss",
        "color": "ocean"
    },

    {
        "icon": "chart",
        "label": "Best Validation Loss",
        "value": f"{best_epoch['val_loss']:.4f}",
        "description": "Checkpoint selection",
        "color": "jade"
    },

    {
        "icon": "scan",
        "label": "Best Validation Dice",
        "value": f"{best_dice_epoch['val_dice']:.2%}",
        "description": (
            f"Epoch {int(best_dice_epoch['Epoch'])}"
        ),
        "color": "gold"
    }

])


st.caption(
    f"Total training epochs: {len(history)}. "
    "The saved checkpoint was selected using "
    "minimum validation loss, not maximum "
    "validation Dice Score."
)


# ========================================
# 09. LEARNING CURVES
# ========================================

def create_learning_curve(
    train_column,
    validation_column,
    y_title,
    percentage=False
):

    chart_data = history[

        [
            "Epoch",
            train_column,
            validation_column
        ]

    ].rename(

        columns={

            train_column: "Training",

            validation_column: "Validation"

        }

    ).melt(

        id_vars="Epoch",

        var_name="Dataset",

        value_name="Value"

    )


    y_axis = alt.Axis(
        format=".0%" if percentage else ".2f"
    )


    line = (

        alt.Chart(chart_data)

        .mark_line(
            point=True,
            strokeWidth=2.5
        )

        .encode(

            x=alt.X(
                "Epoch:Q",
                title="Epoch",
                axis=alt.Axis(
                    tickMinStep=1
                )
            ),

            y=alt.Y(
                "Value:Q",
                title=y_title,
                axis=y_axis,
                scale=alt.Scale(
                    zero=True
                )
            ),

            color=alt.Color(

                "Dataset:N",

                scale=alt.Scale(

                    domain=[
                        "Training",
                        "Validation"
                    ],

                    range=[
                        OCEAN,
                        JADE
                    ]

                ),

                title=None

            ),

            tooltip=[

                alt.Tooltip(
                    "Epoch:Q",
                    format=".0f"
                ),

                alt.Tooltip(
                    "Dataset:N"
                ),

                alt.Tooltip(
                    "Value:Q",
                    format=".2%" if percentage else ".4f"
                )

            ]

        )

    )


    checkpoint_data = pd.DataFrame({

        "Epoch": [
            int(best_epoch["Epoch"])
        ]

    })


    checkpoint_line = (

        alt.Chart(checkpoint_data)

        .mark_rule(
            color="#B28B48",
            strokeDash=[5, 4],
            strokeWidth=2
        )

        .encode(
            x="Epoch:Q"
        )

    )


    combined_chart = (

        line + checkpoint_line

    ).properties(

        height=280

    )


    return style_chart(combined_chart)


col1, col2 = st.columns(2)


with col1:

    with st.container(border=True):

        st.markdown("### Loss Curve")

        loss_chart = create_learning_curve(

            "train_loss",

            "val_loss",

            "Loss"

        )

        st.altair_chart(
            loss_chart,
            width="stretch"
        )

        st.caption(
            "Lower loss indicates better optimization "
            "of the training objective."
        )


with col2:

    with st.container(border=True):

        st.markdown("### Dice Score Curve")

        dice_chart = create_learning_curve(

            "train_dice",

            "val_dice",

            "Dice Score",

            percentage=True

        )

        st.altair_chart(
            dice_chart,
            width="stretch"
        )

        st.caption(
            "Higher Dice Score indicates greater "
            "segmentation overlap."
        )


st.caption(
    "The dashed gold line marks the selected "
    "model checkpoint."
)


with st.container(border=True):

    st.markdown("### Training Interpretation")

    st.write(
        "Training loss decreases overall, while "
        "validation loss and validation Dice Score "
        "fluctuate across epochs."
    )

    st.write(
        "The increasing difference between training "
        "and validation performance suggests "
        "potential overfitting."
    )

    st.write(
        f"The selected checkpoint is Epoch "
        f"{int(best_epoch['Epoch'])}, based on "
        "the lowest validation loss."
    )


with st.expander(
    "View Original Training Graphs"
):

    graph_col1, graph_col2 = st.columns(2)

    with graph_col1:

        loss_path = ASSETS_DIR / "loss_curve.png"

        if loss_path.exists():

            st.image(
                str(loss_path),
                width="stretch"
            )

        else:

            st.info(
                "Original loss graph unavailable."
            )

    with graph_col2:

        dice_path = ASSETS_DIR / "dice_curve.png"

        if dice_path.exists():

            st.image(
                str(dice_path),
                width="stretch"
            )

        else:

            st.info(
                "Original Dice graph unavailable."
            )


st.divider()


# ========================================
# 10. SLICE-LEVEL EVALUATION
# ========================================

render_section_header(
    "RESEARCH ANALYTICS / 04",
    "Slice-Level Evaluation",
    "Evaluating segmentation behavior on "
    "positive and negative MRI slices."
)


positive_count = int(
    metrics["Positive Slices"]
)

negative_count = int(
    metrics["Negative Slices"]
)

false_positive_count = int(
    metrics["False Positive Slices"]
)


render_glass_cards([

    {
        "icon": "scan",
        "label": "Positive Slices",
        "value": f"{positive_count:,}",
        "description": "Annotated positive regions",
        "color": "ocean"
    },

    {
        "icon": "layers",
        "label": "Negative Slices",
        "value": f"{negative_count:,}",
        "description": "Empty ground truth masks",
        "color": "jade"
    },

    {
        "icon": "target",
        "label": "False Positive Slices",
        "value": f"{false_positive_count:,}",
        "description": "Incorrect positive predictions",
        "color": "gold"
    }

])


col1, col2 = st.columns(2)


with col1:

    with st.container(border=True):

        st.metric(

            "Positive Slice Dice",

            f"{metrics['Positive Slice Dice']:.2%}"

        )

        st.caption(
            "Average Dice Score across "
            "ground-truth-positive slices."
        )


with col2:

    with st.container(border=True):

        st.metric(

            "Positive Slice IoU",

            f"{metrics['Positive Slice IoU']:.2%}"

        )

        st.caption(
            "Average IoU across "
            "ground-truth-positive slices."
        )


negative_results = pd.DataFrame({

    "Prediction": [

        "No Predicted Positive Pixels",

        "False Positive"

    ],

    "Slices": [

        negative_count - false_positive_count,

        false_positive_count

    ]

})


with st.container(border=True):

    st.markdown(
        "### Negative Slice Predictions"
    )


    negative_chart = (

        alt.Chart(negative_results)

        .mark_bar(
            cornerRadiusEnd=5
        )

        .encode(

            x=alt.X(
                "Slices:Q",
                title="Number of Negative Slices"
            ),

            y=alt.Y(
                "Prediction:N",
                sort=[
                    "No Predicted Positive Pixels",
                    "False Positive"
                ],
                title=None
            ),

            color=alt.Color(

                "Prediction:N",

                scale=alt.Scale(

                    domain=[

                        "No Predicted Positive Pixels",

                        "False Positive"

                    ],

                    range=[
                        JADE,
                        CHAMPAGNE
                    ]

                ),

                legend=None

            ),

            tooltip=[
                "Prediction:N",
                "Slices:Q"
            ]

        )

        .properties(
            height=170
        )

    )


    st.altair_chart(
        style_chart(negative_chart),
        width="stretch"
    )


    st.write(
        f"**{false_positive_count} out of "
        f"{negative_count} negative slices** "
        "contain at least one incorrectly "
        "predicted positive pixel."
    )


    st.caption(
        "A negative slice has an empty annotated mask. "
        "It does not necessarily represent a "
        "patient without a tumor."
    )


st.divider()


# ========================================
# 11. QUALITATIVE EVALUATION
# ========================================

render_section_header(
    "RESEARCH ANALYTICS / 05",
    "Qualitative Segmentation Results",
    "Visual comparison of predicted masks "
    "and annotated ground truth masks."
)


with st.container(border=True):

    segmentation_path = (
        ASSETS_DIR / "segmentation_results.png"
    )


    if segmentation_path.exists():

        st.image(

            str(segmentation_path),

            width="stretch"

        )

    else:

        st.info(
            "Qualitative segmentation image unavailable."
        )


    st.caption(
        "Selected positive test samples illustrate "
        "both successful segmentation and "
        "prediction errors."
    )


st.write(
    "The visual results demonstrate that the model "
    "can identify annotated abnormal regions, "
    "but may also miss parts of these regions "
    "or predict incorrect foreground areas."
)


st.divider()


# ========================================
# 12. MODEL LIMITATIONS
# ========================================

render_section_header(
    "RESEARCH ANALYTICS / 06",
    "Model Limitations",
    "Recognizing the boundaries of the current "
    "research prototype."
)


with st.container(border=True):

    st.markdown("""

    **Input limitations**

    - The model operates on individual 2D MRI slices.
    - Input images must match the training data format.
    - Images are resized to 128 × 128 pixels.

    **Performance limitations**

    - The model may underestimate or overestimate
      annotated abnormal regions.
    - Validation performance suggests potential
      overfitting.
    - High pixel accuracy is influenced by
      background class dominance.

    **Clinical limitations**

    - Performance on external clinical datasets
      has not been validated.
    - Predicted masks do not represent
      confirmed medical diagnoses.
    - The model does not estimate physical
      tumor volume.

    """)


st.warning(
    "NeuroSeg AI is an educational and research "
    "prototype. It is not intended for clinical "
    "diagnosis or treatment decisions."
)


st.divider()


# ========================================
# 13. RESEARCH DATA AND EXPORT
# ========================================

render_section_header(
    "RESEARCH ANALYTICS / 07",
    "Research Data & Export",
    "Access the recorded training history "
    "and quantitative evaluation results."
)


with st.expander(
    "View Raw Evaluation Data"
):

    st.markdown("### Training History")

    st.dataframe(

        history,

        hide_index=True,

        width="stretch"

    )


    st.markdown("### Test Results")

    st.dataframe(

        results,

        hide_index=True,

        width="stretch"

    )


with st.container(border=True):

    col1, col2 = st.columns(2)


    with col1:

        st.markdown("### Test Evaluation")

        st.caption(
            "Quantitative model evaluation metrics."
        )

        st.download_button(

            label="Download Evaluation Results",

            data=results.to_csv(
                index=False
            ).encode("utf-8"),

            file_name="neuroseg_evaluation.csv",

            mime="text/csv",

            icon=":material/download:",

            width="stretch"

        )


    with col2:

        st.markdown("### Training History")

        st.caption(
            "Recorded training and validation metrics."
        )

        st.download_button(

            label="Download Training History",

            data=history.to_csv(
                index=False
            ).encode("utf-8"),

            file_name="neuroseg_training_history.csv",

            mime="text/csv",

            icon=":material/download:",

            width="stretch"

        )


# ========================================
# 14. APPLICATION FOOTER
# ========================================

render_footer()
