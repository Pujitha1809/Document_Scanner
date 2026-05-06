import cv2
import os


def load_image(path):
    """
    Load image from given path.

    Parameters:
        path (str): Path to image

    Returns:
        image: Loaded BGR image
    """

    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")

    image = cv2.imread(path)

    if image is None:
        raise ValueError("Unsupported or corrupted image file")

    return image


def save_image(image, path):
    """
    Save image to disk.
    """

    cv2.imwrite(path, image)


def display_image(title, image):
    """
    Display image in a window.
    """

    cv2.imshow(title, image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def resize_image(image, width=1024):
    """
    Resize image while maintaining aspect ratio.
    """

    h, w = image.shape[:2]

    if w <= width:
        return image

    ratio = width / w
    new_height = int(h * ratio)

    resized = cv2.resize(image, (width, new_height))

    return resized