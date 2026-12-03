"""First-party URLmemo article must not promise Base64 confidentiality."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POST = ROOT / '_posts/memo-via-url/2024-09-03-memo-via-url.md'

class URLMemoSecurityCopy(unittest.TestCase):
    def test_readers_are_told_base64_is_not_encryption(self):
        text = POST.read_text('utf8')
        self.assertIn('Base64 is encoding, not encryption', text)
        self.assertIn('Anyone with the link can decode the memo', text)
        self.assertIn('Do not put passwords or sensitive personal information in these links', text)

    def test_browser_data_and_links_are_truthful(self):
        text = POST.read_text('utf8')
        self.assertIn('localStorage', text)
        self.assertIn('data=', text)
        self.assertIn('browser history', text)
        self.assertIn('Reset clears the local browser copy', text)

    def test_no_incorrect_security_claims_remain(self):
        text = POST.read_text('utf8')
        self.assertNotIn('Base64-encrypt', text)
        self.assertNotIn('Decrypt and retrieve', text)
        self.assertNotIn('encrypt them', text)
        self.assertNotIn('not to store sensitive personal information', text)
        self.assertIn('permalink: /memo-via-url/', text)

if __name__ == '__main__':
    unittest.main()
