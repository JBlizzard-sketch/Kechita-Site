
import unittest
from pathlib import Path
ROOT = Path('/mnt/data/kechita_site')

class Phase3Tests(unittest.TestCase):
    def test_core_pages(self):
        pages = ['index.html','services.html','products.html','industries.html','about.html','contact.html']
        for p in pages:
            self.assertTrue((ROOT / p).exists(), f"Missing: {p}")
    def test_blog_pages(self):
        for p in ['blog/index.html','blog/post-1.html','blog/post-2.html','blog/post-3.html']:
            self.assertTrue((ROOT / p).exists(), f"Missing blog page: {p}")
    def test_netlify_form_present(self):
        content = (ROOT / 'contact.html').read_text(encoding='utf-8')
        self.assertIn('data-netlify="true"', content, "Netlify form missing")
    def test_icons(self):
        for name in ['loan.svg','mpesa.svg','repay.svg','growth.svg','support.svg']:
            self.assertTrue((ROOT / 'assets' / 'images' / name).exists(), f"Missing icon: {name}")
    def test_tailwind_loaded(self):
        content = (ROOT / 'index.html').read_text(encoding='utf-8')
        self.assertIn('cdn.tailwindcss.com', content, "Tailwind CDN not included in index.html")
    def test_cta_text(self):
        content = (ROOT / 'index.html').read_text(encoding='utf-8')
        self.assertIn('Apply Now', content, "CTA 'Apply Now' not found in index.html")

if __name__ == '__main__':
    unittest.main()
