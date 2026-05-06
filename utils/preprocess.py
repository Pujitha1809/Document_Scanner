import cv2


def convert_to_gray(image):
    """
    Convert BGR image to grayscale.
    """

    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    return gray


def blur_image(image, method="gaussian", ksize=5):
    """
    Apply blur to reduce noise.
    """

    if method == "gaussian":

        blurred = cv2.GaussianBlur(
            image,
            (ksize, ksize),
            0
        )

    elif method == "median":

        blurred = cv2.medianBlur(
            image,
            ksize
        )

    elif method == "bilateral":

        blurred = cv2.bilateralFilter(
            image,
            9,
            75,
            75
        )

    else:
        raise ValueError("Invalid blur method")

    return blurred


def detect_edges(image, low=20, high=80):
    """
    Perform Canny edge detection.
    """

    edges = cv2.Canny(
        image,
        low,
        high
    )

    return edges


def close_edges(edges):
    """
    Close gaps in edges using morphology.
    """

    kernel = cv2.getStructuringElement(
        cv2.MORPH_RECT,
        (5, 5)
    )

    closed = cv2.morphologyEx(
        edges,
        cv2.MORPH_CLOSE,
        kernel
    )

    return closed