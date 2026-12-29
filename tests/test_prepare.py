import unittest

from prepare import H, W, rasterize


class AnnotationTests(unittest.TestCase):
    def test_masks_preserve_overlap_and_orientation(self):
        annotations = [dict(category_id=2, segmentation=[[0,100,100,100,100,200,0,200]]),
                       dict(category_id=1, bbox=[25, 80, 50, 40])]
        floor, boxes = rasterize(dict(width=100, height=200), annotations)
        self.assertEqual(floor.shape, (H,W))
        self.assertEqual(floor[0].sum(), 0)
        self.assertEqual(floor[-1].sum(), W)
        self.assertEqual(boxes[H//2, W//2], 1)
        self.assertEqual(floor[H//2, W//2], 1)
        self.assertEqual(boxes[H//2, 0], 0)

    def test_missing_mask(self):
        with self.assertRaises(ValueError):
            rasterize(dict(width=100, height=200), [])
