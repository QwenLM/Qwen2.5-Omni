import unittest
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

from qwen_omni_utils.v2_5 import audio_process


class AudioProbeTest(unittest.TestCase):
    def test_closes_probe_with_and_without_audio(self):
        for types in (["video"], ["video", "audio"]):
            with self.subTest(streams=types):
                container = MagicMock()
                container.__enter__.return_value = container
                container.streams = [SimpleNamespace(type=t) for t in types]
                with patch.object(audio_process.av, "open", return_value=container):
                    self.assertEqual(audio_process._check_if_video_has_audio("clip.mp4"), "audio" in types)
                container.__exit__.assert_called_once_with(None, None, None)
