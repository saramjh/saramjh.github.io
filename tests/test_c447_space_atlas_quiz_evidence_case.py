"""First-party Space Atlas quiz editorial release and privacy/source boundary checks."""
from pathlib import Path
import json
import hashlib
import re
import unittest

R=Path(__file__).resolve().parents[1]
S='space-atlas-quiz-practice-evidence-20261211'
POSTS={lang:R/'_posts'/f'{S}-{lang}'/f'2026-12-11-{S}-{lang}.md' for lang in ('en','ko')}
ASSET=R/'assets/images/dev/space-atlas-quiz-20261211/quiz-private-results-source.webp'
MANIFEST=R/'assets/data/dev-space-atlas-quiz-evidence-20261211.json'
PORTFOLIO=R/'_projects/space-atlas.md'
SHA='a1ac8a873e6952bc1c9354edbee7a44e1700be61d9955ba5d0d043f29384e941'

class SpaceAtlasOwnedQuizCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.posts={k:p.read_text(encoding='utf8') for k,p in POSTS.items()}
        cls.source=json.loads(MANIFEST.read_text(encoding='utf8'))
        cls.portfolio=PORTFOLIO.read_text(encoding='utf8')

    def test_bilingual_permalinks_reciprocals_and_dates(self):
        for lang,text in self.posts.items():
            other='ko' if lang=='en' else 'en'
            self.assertIn('permalink: /'+S+'-'+lang+'/',text)
            self.assertIn('alternate_lang: '+other,text)
            self.assertIn('alternate_url: /'+S+'-'+other+'/',text)
            self.assertIn('date: 2026-12-11',text)
            self.assertIn('last_modified_at: 2026-12-11',text)
            self.assertIn('/'+S+'-'+other+'/',text)
            self.assertIn('published: true',text)

    def test_source_first_party_bank_alignment_and_pinned_commits(self):
        source=self.source
        self.assertEqual(source['quizProgram']['routes'],28)
        self.assertEqual(source['quizProgram']['astronomyLessons'],27)
        self.assertEqual(source['quizProgram']['homepagePractice'],1)
        self.assertEqual(source['quizProgram']['itemsPerRoute'],16)
        self.assertEqual(source['quizProgram']['questionsPerRound'],10)
        self.assertEqual(source['quizProgram']['totalCanonicalQuestionIDs'],448)
        self.assertEqual(source['quizProgram']['newQuestionsInImmediateSecondRound'],6)
        self.assertEqual(source['quizProgram']['editorialRealignments'],79)
        self.assertEqual(source['quizProgram']['routesWithRealignments'],24)
        self.assertEqual(source['originalProject'],'saramjh/space_atlas_student')
        for text in self.posts.values():
            for ref in ('00db4e224e4f7bd449d529b055d6a67fb024eeb0',
                        'c5b1a3984b8035bb1dd14dd953e2db673b85a6ca',
                        '/assets/data/dev-space-atlas-quiz-evidence-20261211.json'):
                self.assertIn(ref,text)

    def test_authored_screenshot_immutable_and_no_false_student_data(self):
        self.assertTrue(ASSET.read_bytes().startswith(b'RIFF'))
        self.assertEqual(hashlib.sha256(ASSET.read_bytes()).hexdigest(),SHA)
        self.assertEqual(self.source['visual']['status'],'ILLUSTRATIVE_ISOLATED_PREVIEW_NOT_REAL_STUDENT')
        self.assertEqual(self.source['visual']['sha256'],SHA)
        for lang,text in self.posts.items():
            self.assertIn('quiz-private-results-source.webp',text)
            self.assertIn('width="750" height="490"',text)
            self.assertIn(('not a real student' if lang=='en' else '실제 학생'),text)
            self.assertIn('alt=',text)
            self.assertIn('figcaption',text)

    def test_actual_live_source_and_28_dom_routes_recorded(self):
        v=self.source['verification']
        self.assertEqual(v['realOriginalLiveRoutesHTTP200'],28)
        self.assertEqual(v['liveQuizDOMPresent'],28)
        self.assertEqual(len(v['realHydratedRoutesObserved']),3)
        self.assertEqual(v['observedHydratedRouteAnswerOptions'],4)
        self.assertEqual(v['offDomainUserWrites'],0)
        self.assertEqual(v['publicQuizSelectionJavaScript']['sha256'],'e6d6871ce4b2302843691b657d014111dbaaa704d3f9cfd5d1a7d1b6fe834100')

    def test_distinct_bilingual_practical_reader_activity(self):
        for text in self.posts.values():
            self.assertIn('https://spaceatlasedu.org/solar-system/temperature-comparison/',text)
            self.assertIn('https://spaceatlasedu.org/moon/eclipses/',text)
            self.assertIn('/portfolio/space-atlas/',text)
            self.assertIn('/space-atlas-moon-fallback-20261211-',text)
        self.assertIn('first try',self.posts['en'])
        self.assertIn('첫 번째 선택',self.posts['ko'])

    def test_no_unverified_outcome_or_external_quiz_write(self):
        self.assertFalse(self.source['limitations']['learningGainMeasured'])
        self.assertFalse(self.source['limitations']['psychometricValidityEstablished'])
        self.assertFalse(self.source['limitations']['classroomAdoptionVerified'])
        self.assertEqual(self.source['quizProgram']['realQuizAnswerCollection'],'DISABLED_PER_FIRST_PARTY_SOURCE')
        self.assertIn('not a real student',self.posts['en'])
        self.assertIn('learning gains',self.posts['en'])
        self.assertIn('학습 능력 향상',self.posts['ko'])

    def test_project_hub_single_contextual_link_each_language(self):
        for lang in ('en','ko'):
            self.assertEqual(self.portfolio.count('/'+S+'-'+lang+'/'),1)

    def test_no_corrupt_text_or_accidental_unsafe_assets(self):
        for t in self.posts.values():
            self.assertNotIn('\ufffd',t)
            self.assertNotIn('??????',t)
            self.assertNotIn('<script',t)
            self.assertNotIn('personally surveyed',t)
        self.assertNotIn('occurrenceId',self.source)
        self.assertEqual(self.source['limitations']['all28RealBrowserHydratedTested'],False)

    def test_complete_metadata_and_correct_nonfiction_figure_source(self):
        for lang,t in self.posts.items():
            self.assertRegex(t,r'(?m)^seo:$')
            self.assertRegex(t,r'(?m)^  title: ')
            self.assertRegex(t,r'(?m)^  description: ')
            self.assertIn('image_width: 750',t)
            self.assertIn('image_height: 490',t)
            self.assertIn('https://github.com/saramjh/space_atlas_student/blob/8830e3a40b00ac8a64bdfde3fe4f0820a05570e0/docs/screenshots/quiz-private-results-2026-12.webp',t)

if __name__=='__main__':
    unittest.main()
