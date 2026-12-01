# Normalize a grayscale image batch

A discriminator consumes batches of images. This local simulation covers input preprocessing only. Its synthetic fixture contains one image with two rows and two columns. Each valid pixel is divided by 255 in its original position. An out-of-range pixel raises `ValueError`.

From the repository root with Python 3 (standard library only), run

```sh
python3 lessons/4-ComputerVision/10-GANs/applied-labs/r38-t001/example.py
```

Input `[[[0, 255], [128, 64]]]` produces

```text
[[[0.0, 1.0], [0.5019607843137255, 0.25098039215686274]]]
```
