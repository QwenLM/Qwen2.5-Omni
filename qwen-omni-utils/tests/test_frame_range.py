import unittest

from qwen_omni_utils.v2_5.vision_process import calculate_video_frame_range


class FrameRangeTest(unittest.TestCase):
    def test_decimal_times_on_frame_boundaries(self):
        clip = {"video_start": 0.07, "video_end": 0.29}
        self.assertEqual(calculate_video_frame_range(clip, 200, 100), (7, 29, 23))

    def test_fractional_positions_still_round_inwards(self):
        clip = {"video_start": 0.070001, "video_end": 0.289999}
        self.assertEqual(calculate_video_frame_range(clip, 200, 100), (8, 28, 21))

    def test_clamp_to_last_frame(self):
        self.assertEqual(calculate_video_frame_range({"video_end": 3}, 200, 100), (0, 199, 200))
