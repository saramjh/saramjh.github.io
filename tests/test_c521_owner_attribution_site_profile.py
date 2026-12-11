"""Guard the original blog profile against owner-contribution erasure."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class OwnerAttributionSiteProfileTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = (ROOT / '_config.yml').read_text(encoding='utf-8')
        cls.author = (ROOT / '_includes' / 'author.html').read_text(encoding='utf-8')

    def test_global_metadata_starts_from_first_party_engineering(self):
        self.assertIn('Independent web products, data pipelines and interactive learning tools', self.config)
        self.assertIn('automation, coding agents and troubleshooting', self.config)
        self.assertNotIn('Practical notes on AI-assisted development', self.config)

    def test_english_profile_credits_actual_projects_and_implementation(self):
        self.assertIn('I build and maintain KoreAves, Space Atlas and Spoonie', self.config)
        self.assertIn('data pipelines, interactive lessons and web product engineering', self.config)
        self.assertIn('{{ site.author.bio }}', self.author)
        self.assertNotIn('Independent developer writing practical notes on AI-assisted development', self.config)

    def test_korean_home_profile_credits_original_implementation(self):
        self.assertIn('KoreAves·Space Atlas·Spoonie를 직접 설계·구현하고 운영하는 독립 개발자', self.author)
        self.assertIn('데이터 파이프라인과 학습 도구의 개발·검증 과정을 기록합니다.', self.author)
        self.assertIn("page.url == '/ko/'", self.author)
        self.assertNotIn('AI 개발과 자동화, 웹 도구를 직접 실험하고 기록하는 독립 개발자', self.author)

if __name__ == '__main__':
    unittest.main()
