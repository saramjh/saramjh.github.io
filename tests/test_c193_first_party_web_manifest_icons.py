"""Prevent first-party blog install metadata from referencing missing icons."""
from pathlib import Path
from urllib.parse import urljoin, urlparse
import json
import struct
import unittest

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / 'assets/favicons/site.webmanifest'
HEADER = ROOT / '_includes/header.html'


class FirstPartyBlogManifest(unittest.TestCase):
    def test_native_public_manifest_has_existing_blog_identity(self):
        doc = json.loads(MANIFEST.read_text(encoding='utf-8'))
        self.assertEqual(doc['name'], 'DevTestudinidae')
        self.assertEqual(doc['short_name'], 'DevTestudinidae')
        self.assertEqual(doc['display'], 'standalone')
        self.assertNotIn('scope', doc, 'Root-site manifest must not claim independently hosted project paths')
        self.assertIn('href="/assets/favicons/site.webmanifest"', HEADER.read_text(encoding='utf-8'))

    def test_manifest_icon_urls_resolve_to_deployed_source_files(self):
        manifest_url = 'https://saramjh.github.io/assets/favicons/site.webmanifest'
        doc = json.loads(MANIFEST.read_text(encoding='utf-8'))
        self.assertEqual(len(doc['icons']), 2)
        for icon in doc['icons']:
            with self.subTest(icon=icon['src']):
                full_url = urljoin(manifest_url, icon['src'])
                self.assertEqual(urlparse(full_url).netloc, 'saramjh.github.io')
                file_path = ROOT / urlparse(full_url).path.lstrip('/')
                self.assertTrue(file_path.is_file(), f'Broken icon URL: {full_url}')
                png = file_path.read_bytes()
                self.assertEqual(png[:8], b'\x89PNG\r\n\x1a\n')
                width, height = struct.unpack('>II', png[16:24])
                requested = tuple(int(v) for v in icon['sizes'].split('x'))
                self.assertEqual((width, height), requested)
                self.assertEqual(icon['type'], 'image/png')

    def test_root_windows_tile_stays_source_bound(self):
        import xml.etree.ElementTree as ET
        root = ET.fromstring((ROOT / 'browserconfig.xml').read_text(encoding='utf-8'))
        logo = root.find('./msapplication/tile/square150x150logo')
        self.assertIsNotNone(logo)
        self.assertTrue((ROOT / logo.attrib['src'].lstrip('/')).is_file())


if __name__ == '__main__':
    unittest.main()
