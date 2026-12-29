import unittest
from study_access import predict, scene_family
from study_access import rank_auc, breakdown
from study_access import held_out, choose, classify, metrics
import numpy as np
from study_access import unit

from study_access import outdoor, profile


class AccessTests(unittest.TestCase):
    def setUp(self):
        self.row = dict(image="a", source_video="v", status="clear", scene="outdoor_a", split="train")

    def test_video_must_stay_together(self):
        with self.assertRaises(ValueError):
            outdoor([self.row, dict(self.row, image="b", split="val")])

    def test_exclude_indoor_and_count_mixed(self):
        rows = [self.row, dict(self.row, image="b", status="constrained"),
                dict(self.row, image="c", scene="indoor_room")]
        result = profile(outdoor(rows)["train"])
        self.assertEqual((result["frames"], result["mixed_videos"]), (2, 1))

    def test_bad_label_and_duplicate(self):
        for row in (self.row, dict(self.row, image="b", status="unknown")):
            with self.assertRaises(ValueError):
                outdoor([self.row, row])

    def test_unit(self):
        values = unit(np.array([[3., 4.], [0, 0]]))
        np.testing.assert_allclose(values, [[.6, .8], [0, 0]])
        with self.assertRaises(ValueError):
            unit(np.array([[np.nan]]))

    def test_held_out_video_excludes_own_labels(self):
        x = np.arange(8.).reshape(-1, 1)
        group = np.repeat([1, 2, 3, 4], 2)
        y = np.tile([0, 1], 4)
        before = held_out(x, y, group)
        y[:2] = [1, 0]
        np.testing.assert_allclose(before[:2], held_out(x, y, group)[:2])

    def test_budget_and_abstention_free_fallback(self):
        y = np.array([0, 0, 0, 1])
        self.assertIsNone(choose(y, np.array([.4, .5, .8, .7])))
        self.assertFalse(classify(np.array([999]), None).any())
        self.assertEqual(choose(y, np.array([0., .2, .1, .3])), .3)
        self.assertIsNone(metrics(y[:2], np.array([True, False]))["balanced_accuracy"])

    def test_auc_and_single_class(self):
        y = np.array([0, 1, 1])
        self.assertEqual(rank_auc(y, np.array([.2, .2, .3])), .75)
        self.assertIsNone(rank_auc(y[1:], np.ones(2)))

    def test_breakdown_preserves_denominators(self):
        group = [self.row, dict(self.row, source_video="w", status="constrained")]
        result = breakdown(group, np.array([.4, .4]), .4)
        self.assertEqual(result["false_clear"], 1)
        self.assertEqual(result["balanced_accuracy"], .5)
        self.assertEqual(sum(d["n"] for d in result["videos"]), 2)

    def test_scene_variants_share_outer_fold(self):
        for a, b in (("passage_1", "passage_2"), ("gravel_path_clear", "gravel_path_low_object")):
            self.assertEqual(scene_family({"scene": "outdoor_"+a}), scene_family({"scene": "outdoor_"+b}))

    def test_prediction_cannot_claim_physical_fit(self):
        from unittest.mock import patch
        import tempfile
        from pathlib import Path
        from PIL import Image
        with tempfile.TemporaryDirectory() as tmp:
            photo = Path(tmp)/"photo.png"
            Image.new("RGB", (60, 100)).save(photo)
            recipe = {"selected": "hog", "training": {"hog": {"threshold": .4}}}
            with patch("study_access.locked_model", return_value=(recipe, {"hog": (np.ones(1), 0)})), \
                    patch("study_access.descriptors", return_value={"hog": np.ones((1, 1))}):
                result = predict(photo)
            self.assertEqual(result["visual_label"], "clear")
            self.assertIn("No physical", result["scope"])
