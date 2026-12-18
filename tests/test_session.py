import unittest
from pathlib import Path
from xml.etree import ElementTree


class SessionPolicy(unittest.TestCase):
    def test_cookie_only(self):
        path = Path(__file__).resolve().parents[1] / "src/main/webapp/WEB-INF/web.xml"
        session = ElementTree.parse(path).find("{*}session-config")
        self.assertEqual(session.findtext("{*}cookie-config/{*}http-only"), "true")
        self.assertEqual([e.text for e in session.findall("{*}tracking-mode")], ["COOKIE"])
        self.assertEqual(session.findtext("{*}session-timeout"), "30")
