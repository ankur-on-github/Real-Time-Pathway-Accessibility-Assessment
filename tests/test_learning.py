import unittest

try:
    import torch
except ImportError:
    torch = None


@unittest.skipUnless(torch is not None, "Optional GPU environment")
class LearningTests(unittest.TestCase):
    def test_empty_prediction_denominators(self):
        from learn import metrics, counts
        truth = torch.tensor([[[[1,0]], [[0,0]]]])
        result = metrics(counts(torch.zeros_like(truth), truth))
        self.assertIsNone(result["free_space"]["precision"])
        self.assertEqual(result["free_space"]["recall"], 0)
        self.assertIsNone(result["box_region"]["iou"])

    def test_overlap_metrics(self):
        from learn import metrics, counts
        truth = torch.tensor([[[[1,1,0]], [[0,1,0]]]])
        guess = torch.tensor([[[[0,1,1]], [[0,1,0]]]])
        result = metrics(counts(guess, truth))
        self.assertAlmostEqual(result["free_space"]["iou"], 1/3, places=5)
        self.assertEqual(result["free_space"]["f1"], .5)
        self.assertEqual(result["box_region"]["iou"], 1)
