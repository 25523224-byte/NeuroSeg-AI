import cv2
import numpy as np
import torch

IMG_SIZE = 128


# Image preprocessing
def preprocess_image(uploaded_file):

    file_bytes = np.frombuffer(
        uploaded_file.getvalue(),
        dtype=np.uint8
    )

    image = cv2.imdecode(
        file_bytes,
        cv2.IMREAD_COLOR
    )

    if image is None:
        raise ValueError("Unable to read image.")

    image = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2RGB
    )

    image = cv2.resize(
        image,
        (IMG_SIZE, IMG_SIZE)
    )

    image = image.astype(np.float32) / 255.0

    return image


# Model inference
def predict_mask(model, image, threshold=0.5):

    tensor = torch.from_numpy(image)
    tensor = tensor.permute(2, 0, 1)
    tensor = tensor.unsqueeze(0)

    device = next(model.parameters()).device
    tensor = tensor.to(device)

    with torch.no_grad():

        logits = model(tensor)

        probability = torch.sigmoid(logits)

        probability = (
            probability.squeeze().cpu().numpy()
        )

    mask = (probability >= threshold).astype(np.uint8)

    return probability, mask


# Segmentation overlay
def create_overlay(image, mask, alpha=0.4):

    overlay = image.copy()

    red = np.array([1.0, 0.0, 0.0])

    overlay[mask == 1] = (
        (1 - alpha) * image[mask == 1]
        + alpha * red
    )

    return np.clip(overlay, 0, 1)


# Predicted area percentage
def calculate_area(mask):

    positive_pixels = np.count_nonzero(mask)

    total_pixels = mask.size

    percentage = (
        positive_pixels / total_pixels
    ) * 100

    return percentage

# ========================================
# HUMAN-READABLE SEGMENTATION SUMMARY
# ========================================

def generate_segmentation_summary(mask):

    total_pixels = int(mask.size)

    segmented_pixels = int(
        np.count_nonzero(mask)
    )

    area = (
        segmented_pixels / total_pixels * 100
        if total_pixels > 0 else 0.0
    )

    # Dynamic prediction explanation

    if segmented_pixels == 0:

        finding = (
            "The AI model did not highlight any "
            "region in the uploaded image at the "
            "current prediction threshold."
        )

        interpretation = (
            "This does not guarantee the absence "
            "of a tumor or other abnormality. "
            "The model may miss relevant regions."
        )

    else:

        finding = (
            "The AI model highlighted parts of "
            "the MRI image based on patterns "
            "learned from annotated MRI examples."
        )

        interpretation = (
            "The highlighted region is an AI "
            "prediction, not confirmation of a tumor. "
            "The percentage does not indicate tumor "
            "volume, cancer stage, or disease severity."
        )

    # Pixel explanation

    pixel_explanation = (
        f"Imagine the processed MRI image as a mosaic "
        f"made of {total_pixels:,} tiny squares. "
        f"These squares are called pixels. "
        f"The AI highlighted {segmented_pixels:,} "
        f"of those squares, representing "
        f"{area:.2f}% of the processed image."
    )

    return {
        "total_pixels": total_pixels,
        "segmented_pixels": segmented_pixels,
        "area": area,
        "finding": finding,
        "pixel_explanation": pixel_explanation,
        "interpretation": interpretation
    }