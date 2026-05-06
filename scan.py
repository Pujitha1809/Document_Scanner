import argparse
import cv2

from utils.io_utils import (
    load_image,
    display_image,
    save_image,
    resize_image
)

from utils.enhance import (
    adaptive_threshold,
    apply_clahe
)

from utils.preprocess import (
    convert_to_gray,
    blur_image,
    detect_edges,
    close_edges
)

from utils.detect import (
    find_document_contour,
    warp_document
)


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--input",
        required=True,
        help="Path to input image"
    )

    parser.add_argument(
        "--debug",
        action="store_true",
        help="Show debug images"
    )

    args = parser.parse_args()

    try:

        image = load_image(args.input)

        image = resize_image(image)

        h, w = image.shape[:2]

        print(f"Width: {w}")
        print(f"Height: {h}")

        gray = convert_to_gray(image)

        blurred = blur_image(
            gray,
            method="gaussian",
            ksize=5
        )

        edges = detect_edges(
            blurred,
            low=30,
            high=120
        )

        edges = close_edges(edges)

        document_contour = find_document_contour(edges)

        contour_image = image.copy()

        if document_contour is not None:

            print("Document detected successfully")

            warped = warp_document(
                image,
                document_contour
            )

            save_image(
                warped,
                "outputs/warped.jpg"
            )

            binary_scan = adaptive_threshold(warped)

            clahe_scan = apply_clahe(warped)

            save_image(
                binary_scan,
                "outputs/binary.jpg"
            )

            save_image(
                clahe_scan,
                "outputs/clahe.jpg"
            )

            print("Warped image saved")

            cv2.drawContours(
                contour_image,
                [document_contour],
                -1,
                (0, 255, 0),
                3
            )

            for point in document_contour:

                x, y = point[0]

                cv2.circle(
                    contour_image,
                    (x, y),
                    8,
                    (0, 0, 255),
                    -1
                )

        else:

            print("No document contour detected")

            warped = image.copy()

        save_image(gray, "outputs/gray.jpg")

        save_image(
            blurred,
            "outputs/blurred.jpg"
        )

        save_image(
            edges,
            "outputs/edges.jpg"
        )

        save_image(
            contour_image,
            "outputs/contour.jpg"
        )

        print("Preprocessing completed")

        if args.debug:

            display_image("Original", image)

            display_image("Gray", gray)

            display_image("Blurred", blurred)

            display_image("Edges", edges)

            display_image("Contour", contour_image)

            display_image("Warped", warped)

            if document_contour is not None:

                display_image(
                    "Binary Scan",
                    binary_scan
                )

                display_image(
                    "CLAHE Scan",
                    clahe_scan
                )

    except Exception as e:

        print(f"Error: {e}")


if __name__ == "__main__":
    main()