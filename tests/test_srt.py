import unittest
from captionkaro_oss.srt import parse_srt, clean_cues, to_srt
from captionkaro_oss.hooks import hook_ideas

SAMPLE="""1
00:00:00,000 --> 00:00:02,000
Ruko ye galti mat karna

2
00:00:01,500 --> 00:00:04,000
Dost log dhyaan se suno
"""

class TestSrt(unittest.TestCase):
    def test_parse(self):
        cues=parse_srt(SAMPLE); self.assertEqual(len(cues),2)
    def test_clean_fixes_overlap(self):
        cues=clean_cues(parse_srt(SAMPLE))
        self.assertGreaterEqual(cues[1].start,cues[0].end)
    def test_round_trip(self):
        self.assertIn("-->",to_srt(clean_cues(parse_srt(SAMPLE))))
    def test_hooks(self):
        self.assertTrue(hook_ideas(parse_srt(SAMPLE)))

if __name__=="__main__": unittest.main()
