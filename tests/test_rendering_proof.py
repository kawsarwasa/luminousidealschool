from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from scripts.rendering_proof import MATHML, QUESTION, TITLE, build_proof


class RenderingProofTests(TestCase):
    def test_word_has_editable_equation_and_bengali(self):
        with TemporaryDirectory() as tmp:
            destination = Path(tmp)
            build_proof(destination)
            with ZipFile(destination / "proof.docx") as docx:
                self.assertIsNone(docx.testzip())
                for filename in docx.namelist():
                    ET.fromstring(docx.read(filename))
                root = ET.fromstring(docx.read("word/document.xml"))
            self.assertIn(QUESTION, "".join(root.itertext()))
            self.assertIn(TITLE, "".join(root.itertext()))
            self.assertEqual(root.findtext(".//{*}sSup/{*}sup/{*}r/{*}t"), "2")
            self.assertEqual(root.findtext(".//{*}f/{*}num/{*}r/{*}t"), "22")
            self.assertEqual(root.findtext(".//{*}f/{*}den/{*}r/{*}t"), "7")
            html = (destination / "proof.html").read_text(encoding="utf-8")
            self.assertIn(QUESTION, html)
            self.assertIn(MATHML, html)
