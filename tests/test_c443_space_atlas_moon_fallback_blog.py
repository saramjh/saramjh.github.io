"""C443: source-bound original Space Atlas Moon fallback blog release."""
import hashlib
import json
from pathlib import Path
import re
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PAIR = {
    'ko': ROOT / '_posts/space-atlas-moon-fallback-20261211-ko/2026-12-11-space-atlas-moon-fallback-20261211-ko.md',
    'en': ROOT / '_posts/space-atlas-moon-fallback-20261211-en/2026-12-11-space-atlas-moon-fallback-20261211-en.md'
}
DATA = ROOT / 'assets/data/dev-space-atlas-moon-fallback-20261211.json'
SVG = ROOT / 'assets/images/portfolio/space-atlas-moon-fallback-20261211.svg'
SHA = lambda b: hashlib.sha256(b).hexdigest()


class OriginalMoonFallbackRelease(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.articles = {lang: file.read_text(encoding='utf8') for lang, file in PAIR.items()}
        cls.record = json.loads(DATA.read_text(encoding='utf8'))

    def test_first_party_feature_commit_is_exact(self):
        j = self.record
        self.assertEqual(j['project'], 'Space Atlas')
        self.assertEqual(j['originalFeatureCommit']['sha'], '3f9c3af90653f383f7d0b81b796fd49eff9d93e0')
        self.assertEqual(j['originalFeatureCommit']['committedUTC'], '2026-12-05T14:48:54Z')
        self.assertEqual(j['originalFirstPartyRepository'], 'https://github.com/saramjh/space_atlas_student')

    def test_both_original_native_source_readbacks_exact(self):
        x = self.record['readOnlyLiveReadback']
        self.assertEqual(x['lesson']['url'], 'https://spaceatlasedu.org/moon/phases/')
        self.assertEqual(x['lesson']['sha256'], '61bc5fac2097483f7f6b85d32a6d81531da2aee46d521fa61d3346067523118a')
        self.assertEqual(x['lesson']['httpStatus'], 200)
        self.assertEqual(x['localScript']['sha256'], 'f73f470091a96aacc11634575572483150bec72cba21fb6c6971363e1e28034d')
        self.assertEqual(x['localScript']['httpStatus'], 200)

    def test_svg_is_firstparty_and_static(self):
        assert SVG.is_file()
        x = self.record['derivedFirstPartyStaticFigure']
        self.assertEqual(SHA(SVG.read_bytes()), x['sha256'])
        self.assertEqual(x['path'], '/assets/images/portfolio/space-atlas-moon-fallback-20261211.svg')
        self.assertIs(x['isInteractive'], False)
        root = ET.parse(SVG).getroot()
        self.assertEqual(root.attrib['id'], 'moonSystemFallback')
        self.assertEqual(root.attrib['viewBox'], '0 0 320 300')
        self.assertEqual(len(list(root.iter())), 11)

    def test_original_implementation_gates_are_kept_distinct(self):
        j = self.record['observedSourceInvariants']
        self.assertEqual(j['initialInlineSvg'], 'moonSystemFallback')
        self.assertEqual(j['initialHiddenThreeCanvas'], 'moonCanvas')
        self.assertEqual(j['nativeAngleRangeDegrees'], [0, 360])
        for k in ('quizInitializesBeforeOptional3D', 'reactsToWebGLContextLoss',
                  'staticSvgWithoutJavaScript', 'interactiveControlsNeedCoreJavaScript'):
            self.assertIs(j[k], True, k)

    def test_exact_two_new_bilingual_permalinks(self):
        for lang, text in self.articles.items():
            with self.subTest(lang=lang):
                expected = '/space-atlas-moon-fallback-20261211-' + lang + '/'
                other = '/space-atlas-moon-fallback-20261211-' + ('en' if lang == 'ko' else 'ko') + '/'
                self.assertIn('permalink: ' + expected, text)
                self.assertIn('alternate_url: ' + other, text)
                self.assertIn('date: 2026-12-11', text)
                self.assertIn('last_modified_at: 2026-12-11', text)
                self.assertIn('published: true', text)

    def test_one_verified_live_site_and_one_real_source_reference_per_article(self):
        for lang, text in self.articles.items():
            with self.subTest(lang=lang):
                self.assertIn('https://spaceatlasedu.org/moon/phases/', text)
                self.assertIn('https://github.com/saramjh/space_atlas_student/commit/3f9c3af90653f383f7d0b81b796fd49eff9d93e0', text)
                self.assertEqual(text.count('/assets/data/dev-space-atlas-moon-fallback-20261211.json'), 1)
                self.assertEqual(text.count('/assets/images/portfolio/space-atlas-moon-fallback-20261211.svg'), 1)

    def test_primary_screenshot_is_firstparty_and_not_claimed_to_show_fallback(self):
        original = ROOT / 'assets/images/portfolio/space-atlas-moon-phases.png'
        self.assertEqual(SHA(original.read_bytes()), '4d22888c32066518405c380cd9d526c42a5f5de50985f1606ce0a44449808f0e')
        for text in self.articles.values():
            self.assertIn('image: /assets/images/portfolio/space-atlas-moon-phases.png', text)
            self.assertIn('image_width: 1280', text)
            self.assertIn('image_height: 820', text)

    def test_educator_activity_is_factual_and_uses_correct_moon_illumination(self):
        self.assertIn('상현달', self.articles['ko'])
        self.assertIn('절반', self.articles['ko'])
        self.assertIn('First Quarter', self.articles['en'])
        self.assertIn('half of the visible disk', self.articles['en'])
        for lang, text in self.articles.items():
            with self.subTest(lang=lang):
                self.assertIn('/portfolio/space-atlas/', text)
                self.assertIn('/space-atlas-gravity-lab-moon-orbit-catcher-' + lang + '/', text)

    def test_no_unverified_school_device_or_adoption_claims(self):
        scope = self.record['scope']
        for k in ('firstPartyPublicSourceOnly', 'notIndependentSchoolDeviceCompatibilityProof',
                  'notOfflineSitePromise', 'notMeasuredStudentAdoption',
                  'noThirdPartyMediaReused', 'noPersonalData', 'noNewAccountsOrPaidTools'):
            self.assertIs(scope[k], True, k)
        self.assertIn('시험했다는 의미는 아니다', self.articles['ko'])
        self.assertIn('not compatibility across every', self.articles['en'])
        self.assertIn('JavaScript', self.articles['en'])

    def test_public_provenance_json_is_safe_to_ship(self):
        content = DATA.read_text(encoding='utf8').lower()
        for k in ('access_token', 'private_key', 'client_secret', 'password', 'api_key',
                  'session_cookie', 'billing_account', 'student_email'):
            self.assertNotIn(k, content)

    def test_human_readable_evidence_and_voice(self):
        ko, en = self.articles['ko'], self.articles['en']
        self.assertIn('3D가 열리지 않아도', ko)
        self.assertIn('The student', en)
        self.assertIn('the quiz', en)
        self.assertNotIn(chr(0xfffd), ko + en)
        self.assertNotRegex(ko + en, r'\?{5,}')
        self.assertGreater(len(ko), 2000)
        self.assertGreater(len(en), 2500)


if __name__ == '__main__':
    unittest.main()
