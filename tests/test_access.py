import unittest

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
