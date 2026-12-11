import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from portal_tables import parse_html_tables, validate_public_url, PortalScrapeError

class ScraperTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html=(Path(__file__).parent/"fixtures"/"sample_portal.html").read_text(encoding="utf-8")
    def test_multiple_tables(self):
        t=parse_html_tables(self.html)
        self.assertEqual(len(t),2)
        self.assertEqual(t[0].iloc[0]["Clinic"],"CityCare")
    def test_css_selector(self):
        self.assertEqual(len(parse_html_tables(self.html,"#clinics")),1)
    def test_empty_html(self):
        with self.assertRaises(PortalScrapeError): parse_html_tables("")
    def test_missing_table(self):
        with self.assertRaises(PortalScrapeError): parse_html_tables("<p>none</p>")
    def test_header_only(self):
        with self.assertRaises(PortalScrapeError): parse_html_tables("<table><tr><th>Name</th></tr></table>")
    def test_url_validation(self):
        self.assertEqual(validate_public_url("https://example.org"),"https://example.org")
        for u in ["","example.org","ftp://example.org","https://u:p@example.org"]:
            with self.subTest(url=u), self.assertRaises(PortalScrapeError): validate_public_url(u)

if __name__=="__main__": unittest.main()
