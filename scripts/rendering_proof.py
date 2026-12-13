"""Build the non-public STEP 01.07 Bengali and equation proof using open formats."""
import argparse
from html import escape
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

TITLE = "গণিত অনুশীলন"
QUESTION = "একটি বৃত্তের ব্যাসার্ধ ৭ সেমি। বৃত্তের ক্ষেত্রফল নির্ণয় করো।"
FONT = "Noto Sans Bengali"
MATHML = """<math xmlns="http://www.w3.org/1998/Math/MathML" display="block">
  <mi>A</mi><mo>=</mo><mi>π</mi><msup><mi>r</mi><mn>2</mn></msup>
  <mo>,</mo><mspace width="1em"/><mi>π</mi><mo>≈</mo><mfrac><mn>22</mn><mn>7</mn></mfrac>
</math>"""
OMML = """<m:oMathPara><m:oMath>
  <m:r><m:t>A = π</m:t></m:r>
  <m:sSup><m:e><m:r><m:t>r</m:t></m:r></m:e><m:sup><m:r><m:t>2</m:t></m:r></m:sup></m:sSup>
  <m:r><m:t xml:space="preserve">,    π ≈ </m:t></m:r>
  <m:f><m:num><m:r><m:t>22</m:t></m:r></m:num><m:den><m:r><m:t>7</m:t></m:r></m:den></m:f>
</m:oMath></m:oMathPara>"""


def paragraph(text, size):
    return f"""<w:p><w:r><w:rPr>
    <w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}" w:cs="{FONT}"/>
    <w:sz w:val="{size}"/><w:szCs w:val="{size}"/><w:lang w:val="bn-BD" w:bidi="bn-BD"/>
    </w:rPr><w:t>{escape(text)}</w:t></w:r></w:p>"""


def build_proof(directory):
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "proof.html").write_text(f"""<!doctype html>
<html lang="bn"><head><meta charset="utf-8"><title>{TITLE}</title>
<style>@page {{ size: A4; margin: 20mm; }} body {{ font: 16pt/1.65 "{FONT}", "Nirmala UI", sans-serif; }}
h1 {{ color: #0a2256; font-size: 24pt; }} math {{ font-size: 20pt; }}</style>
</head><body><h1>{TITLE}</h1><p>{QUESTION}</p>{MATHML}</body></html>""", encoding="utf-8")
    document = f"""<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">
      <w:body>{paragraph(TITLE, 48)}{paragraph(QUESTION, 32)}<w:p>{OMML}</w:p>
      <w:sectPr><w:pgSz w:w="11906" w:h="16838"/>
      <w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134"/></w:sectPr>
      </w:body></w:document>"""
    content_types = """<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
      <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
      <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
      </Types>"""
    rels = """<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
      <Relationship Id="main" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument"
      Target="word/document.xml"/></Relationships>"""
    with ZipFile(directory / "proof.docx", "w", ZIP_DEFLATED) as archive:
        archive.writestr("[Content_Types].xml", content_types)
        archive.writestr("_rels/.rels", rels)
        archive.writestr("word/document.xml", document)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=Path)
    build_proof(parser.parse_args().directory)
