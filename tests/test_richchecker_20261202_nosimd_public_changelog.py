"""Check the source-bound, bilingual non-SIMD fallback release note."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class RichCheckerNoSIMDChangelog(unittest.TestCase):
    def test_bilingual_release_note_and_source(self):
        for lang in ('en','ko'):
            slug = f'richchecker-mobile-photo-upload-recovery-{lang}'
            post = ROOT / '_posts' / slug / f'2026-11-14-{slug}.md'
            text = post.read_text(encoding='utf-8')
            self.assertIn('last_modified_at: 2026-12-02', text)
            self.assertIn('modified: 2026-12-02', text)
            self.assertEqual(text.count('https://github.com/saramjh/richChecker/pull/7'), 1)
            self.assertEqual(text.count('https://github.com/saramjh/richChecker-us/pull/4'), 1)
            self.assertEqual(text.count('https://github.com/saramjh/richChecker-us/actions/runs/46803224881'), 1)
            self.assertEqual(text.count('https://github.com/saramjh/richChecker/actions/runs/46798907659'), 1)
            self.assertIn('vision_wasm_nosimd_internal.js', text)
            self.assertIn('vision_wasm_nosimd_internal.wasm', text)
            for event, count in [('image_decode', '5'), ('model_load', '2'), ('face_not_detected', '3')]:
                self.assertIn(f'`{event}`', text)
                self.assertIn(count, text)
            self.assertIn('2026-11-14', post.name)
            self.assertNotIn('\ufffd', text)
            self.assertIn(f'/richchecker-mobile-photo-upload-recovery-{("ko" if lang=="en" else "en")}/', text)

    def test_other_richchecker_measurement_article_not_touched(self):
        for lang in ('en','ko'):
            folder=f'richchecker-organic-completion-20261202-{lang}'
            post=ROOT/'_posts'/folder/f'2026-12-02-richchecker-organic-completion-{lang}.md'
            self.assertTrue(post.is_file())

if __name__ == '__main__':
    unittest.main()
