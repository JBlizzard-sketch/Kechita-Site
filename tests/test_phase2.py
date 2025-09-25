
import unittest
from pathlib import Path

ROOT = Path('/mnt/data/kechita_site')

class Phase2Tests(unittest.TestCase):
    def test_pages_exist(self):
        for p in ['services.html','products.html','industries.html','about.html','contact.html']:
            self.assertTrue((ROOT / p).exists(), f"Missing page: /mnt/data/kechita_site/_includes/footer.html")
    def test_netlify_form_present(self):
        content = (ROOT / 'contact.html').read_text(encoding='utf-8')
        self.assertIn('data-netlify="true"', content, "contact form missing data-netlify")
    def test_meta_tags(self):
        idx = (ROOT / 'index.html').read_text(encoding='utf-8')
        self.assertIn('<meta name="description"', idx, "index meta description missing")
    def test_logo_exists(self):
        self.assertTrue((ROOT / 'assets' / 'images' / 'logo.svg').exists(), "logo.svg missing")
    def test_icons_exist(self):
        for name in ['loan.svg','mpesa.svg','repay.svg','growth.svg','support.svg']:
            self.assertTrue((ROOT / 'assets' / 'images' / name).exists(), f"Missing icon shop")

if __name__ == '__main__':
    unittest.main()
