import unittest

from example import normalize_batch


class BatchTests(unittest.TestCase):
    def test_fixture_and_shape(self):
        self.assertEqual(normalize_batch([[[0, 255], [128, 64]]]),
                         [[[0.0, 1.0], [128 / 255, 64 / 255]]])

    def test_multiple_images(self):
        self.assertEqual(normalize_batch([[[127.5]], [[255]]]), [[[0.5]], [[1.0]]])

    def test_invalid_pixels(self):
        for pixel in (-1, 256, "64", float("nan")):
            with self.subTest(pixel=pixel), self.assertRaises(ValueError):
                normalize_batch([[[0, pixel]]])

    def test_inconsistent_dimensions(self):
        for batch in ([[[0], [1, 2]]], [[[0]], [[1], [2]]]):
            with self.subTest(batch=batch), self.assertRaises(ValueError):
                normalize_batch(batch)
