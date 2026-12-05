"""Homepage project directory should stay accessible and responsive."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
HOME = ROOT / '_layouts/home.html'
LAYOUT = ROOT / '_sass/klise/_layout.scss'
DARK = ROOT / '_sass/klise/_dark.scss'
TARGETS = ('https://koreaves.com/', 'https://spoonie.kr/', 'https://sigub.kr/', '/scratchLottery/', 'https://spaceatlasedu.org/', '/richChecker/', '/richChecker-us/')

class ProjectShowcaseTests(unittest.TestCase):
    def test_semantic_directory_with_crawlable_destinations(self):
        html = HOME.read_text(encoding='utf-8')
        self.assertIn('<section class="project-showcase" aria-labelledby="projects-heading">', html)
        self.assertIn("""<nav aria-label="{% if page.lang == 'ko' %}프로젝트와 서비스{% else %}Projects and services{% endif %}">""", html)
        self.assertIn('class="home-language-switch"', html)
        self.assertIn('href="/ko/" hreflang="ko"', html)
        self.assertIn('href="/" hreflang="en-US"', html)
        self.assertIn('<ul class="project-showcase-list">', html)
        self.assertIn('</ul>', html)
        self.assertEqual(html.count('class="project-showcase-link"'), len(TARGETS))
        for href in TARGETS:
            self.assertEqual(html.count(f'href="{href}"'), 1, href)
        self.assertNotIn('<p>Interactive projects:', html)
        self.assertIn('class="project-showcase-description"', html)
        self.assertIn('class="project-showcase-arrow" aria-hidden="true"', html)
        self.assertIn('id="projects-heading"', html)
        icons = re.findall(r'src="(/assets/images/project-icons/[^"]+)" alt=""', html)
        self.assertEqual(len(icons), len(TARGETS))
        for icon in icons:
            self.assertTrue((ROOT / icon.lstrip('/')).is_file(), icon)

    def test_source_backed_recognition_archive_is_one_accessible_home_action(self):
        html = HOME.read_text(encoding='utf-8')
        light = LAYOUT.read_text(encoding='utf-8')
        dark = DARK.read_text(encoding='utf-8')
        self.assertTrue((ROOT / 'portfolio/recognition/index.html').is_file())
        self.assertEqual(html.count('href="/portfolio/recognition/"'), 1)
        section = html.split('<section class="project-showcase"', 1)[1].split('</section>', 1)[0]
        self.assertLess(section.index('</nav>'), section.index('class="project-showcase-proof"'))
        self.assertIn('Browse publications and resource listings', section)
        self.assertIn('class="project-showcase-proof-link"', section)
        self.assertIn('aria-hidden="true"', section)
        self.assertIn('.project-showcase-proof-link {', light)
        self.assertIn('min-height: 44px', light)
        self.assertIn('&:focus-visible', light.split('.project-showcase-proof-link {', 1)[1])
        self.assertIn('.project-showcase-proof-link {', dark)
        self.assertEqual(html.count('class="project-showcase-link"'), len(TARGETS))

    def test_keyboard_mobile_and_dark_styles(self):
        light = LAYOUT.read_text(encoding='utf-8')
        dark = DARK.read_text(encoding='utf-8')
        self.assertIn('.project-showcase {', light)
        self.assertIn('grid-template-columns: repeat(2, minmax(0, 1fr))', light)
        self.assertIn('grid-template-columns: 1fr', light)
        self.assertIn('&:focus-visible', light)
        self.assertIn('body[data-theme="dark"]', dark)
        self.assertRegex(dark, r'(?s)\.project-showcase\s*\{')

if __name__ == '__main__':
    unittest.main()
