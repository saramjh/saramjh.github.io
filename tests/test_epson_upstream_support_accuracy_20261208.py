"""Prevent broad printer compatibility claims unsupported by the pinned upstream source."""
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
PAGES = {
    'ko': ROOT / '_posts/epson-waste-ink-pad-reset-without-key/2026-09-15-epson-waste-ink-pad-reset-without-key.md',
    'en': ROOT / '_posts/en-epson-waste-ink-pad-reset-without-key/2026-09-15-en-epson-waste-ink-pad-reset-without-key.md',
}

class EpsonUpstreamAccuracy(unittest.TestCase):
    def test_both_pages_distinguish_db_entries_from_confirmed_devices(self):
        for lang, path in PAGES.items():
            text = path.read_text(encoding='utf-8')
            with self.subTest(lang=lang):
                self.assertIn('L3060', text)
                self.assertIn('https://github.com/LeFZdev/reinkpy-fix', text)
                self.assertNotRegex(text, r'(?:33종|33 models|33 Models|100% 동일|100% identically|전 모델 공통|every future reset cycle)')
                self.assertIn('34 L-series model names' if lang == 'en' else 'L시리즈 모델명은 34개', text)

    def test_unconditional_reset_print_not_treated_as_success(self):
        for lang, path in PAGES.items():
            text = path.read_text(encoding='utf-8')
            with self.subTest(lang=lang):
                self.assertNotIn('print("Waste ink pad counter successfully reset to 0%!")', text)
                self.assertNotIn('print("잉크패드 카운터 초기화 완료")', text)
                self.assertIn('Reset function returned. Verify the counter and printer status separately.' if lang == 'en' else '리셋 함수 호출이 끝났습니다. 실제 카운터 값과 경고 상태를 별도로 확인하세요.', text)
                self.assertEqual(2, text.count('print("Reset function returned. Verify the counter and printer status separately.")') if lang == 'en' else text.count('print("리셋 함수 호출이 끝났습니다. 실제 카운터 값과 경고 상태를 별도로 확인하세요.")'))
                self.assertIn('588e2fb47fe4375ac2c258113ee6e5a801b9a02c/reinkpy/epson.py#L225-L236', text)
                self.assertIn('driver.reset_waste()', text)

if __name__ == '__main__': unittest.main()
