from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
EPSON = 'https://files.support.epson.com/docid/cpd5/cpd55457/source/troubleshooting/reference/l3110/problem_light_status_l3110.html'
POSTS = {
    'ko': ROOT / '_posts/epson-waste-ink-pad-reset-without-key/2026-09-15-epson-waste-ink-pad-reset-without-key.md',
    'en': ROOT / '_posts/en-epson-waste-ink-pad-reset-without-key/2026-09-15-en-epson-waste-ink-pad-reset-without-key.md',
}

class EpsonL3110IndicatorPrecision(unittest.TestCase):
    def test_exact_official_model_link_and_two_statuses(self):
        for lang, path in POSTS.items():
            with self.subTest(lang=lang):
                text = path.read_text(encoding='utf-8')
                self.assertEqual(text.count(EPSON), 1)
                self.assertIn('modified: 2026-12-10', text)
                self.assertIn('last_modified_at: 2026-12-10', text)
                self.assertNotIn('\ufffd', text)

    def test_korean_avoids_universal_alternating_lock_claim(self):
        text = POSTS['ko'].read_text(encoding='utf-8')
        self.assertIn('전원·용지 램프 동시 점멸', text)
        self.assertIn('여백 없는 인쇄용 패드', text)
        self.assertIn('해당 모델의 공식 램프 상태 안내', text)
        self.assertNotIn('인쇄가 전면 중단되면서', text)

    def test_english_avoids_universal_alternating_lock_claim(self):
        text = POSTS['en'].read_text(encoding='utf-8')
        self.assertIn('simultaneous flashing', text)
        self.assertIn('alternating flashing', text)
        self.assertIn('if the computer offers that option', text)
        self.assertNotIn('printing will suddenly halt', text)

if __name__ == '__main__':
    unittest.main()
