"""Prepare a synthetic batch of grayscale images for the GAN lesson."""

from numbers import Real


def normalize_batch(batch):
    """Scale pixels in a rectangular batch of images from [0, 255] to [0, 1]."""
    height = width = None
    normalized = []
    for image in batch:
        if height is None:
            height = len(image)
        if len(image) != height:
            raise ValueError("Images must have the same height")
        output_image = []
        for row in image:
            if width is None:
                width = len(row)
            if len(row) != width:
                raise ValueError("Rows must have the same width")
            output_row = []
            for pixel in row:
                if isinstance(pixel, bool) or not isinstance(pixel, Real) or not 0 <= pixel <= 255:
                    raise ValueError("Expected a numeric pixel between 0 and 255")
                output_row.append(pixel / 255)
            output_image.append(output_row)
        normalized.append(output_image)
    return normalized


if __name__ == "__main__":
    print(normalize_batch([[[0, 255], [128, 64]]]))
