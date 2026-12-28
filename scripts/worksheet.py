"""Word helpers for TOEFL student worksheets. Requires python-docx."""
import argparse
import json
import re
from docx import Document
from docx.shared import Mm, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

NB = "\u00a0"

def blank(prefix, answer):
    """Input the printed prefix and verified FULL word, not the missing suffix."""
    if not (re.fullmatch('[A-Za-z]+', prefix) and re.fullmatch('[A-Za-z]+', answer)
            and answer.lower().startswith(prefix.lower()) and len(answer)>len(prefix)):
        raise ValueError(f"Verify prefix / full spelling against source: {prefix!r}, {answer!r}")
    return prefix + (NB + "_") * (len(answer)-len(prefix))

def worksheet(section="Reading"):
    """Start a fresh fallback student document without old template contents."""
    if section not in ("Reading","Listening"):
        raise ValueError("Expected Reading or Listening")
    reading=section=="Reading"
    d=Document()
    s=d.sections[0]
    s.page_width,s.page_height=Mm(210),Mm(297)
    s.left_margin=s.right_margin=Mm(15.2 if reading else 19)
    s.top_margin=s.bottom_margin=Mm(14 if reading else 17.5)
    for name,sz,color,after in (
        ("Normal",11,"000000" if reading else "15191C",0),
        ("Title",28 if reading else 24,"1F4E79" if reading else "15191C",4),
        ("Heading 1",18 if reading else 17,"1F4E79" if reading else "1F4E75",4),
        ("Heading 2",14 if reading else 13,"008080" if reading else "1F4E75",4)):
        st=d.styles[name]
        st.font.name="Arial"
        fonts=st.element.get_or_add_rPr().rFonts
        for k in list(fonts.attrib):
            if k.lower().endswith('theme'):del fonts.attrib[k]
        fonts.set(qn("w:eastAsia"),"Arial")
        st.font.size=Pt(sz)
        st.font.bold=name!="Normal"
        st.font.color.rgb=RGBColor.from_string(color)
        fmt=st.paragraph_format
        fmt.keep_with_next=name!="Normal"
        fmt.line_spacing=1.0 if reading else 1.05
        fmt.space_before=Pt(0 if name in ("Title","Normal") else 6)
        fmt.space_after=Pt(after)
        for border in st.element.xpath("./w:pPr/w:pBdr"):
            border.getparent().remove(border)
    d.add_paragraph("TOEFL "+section,"Title")
    if reading:
        p=d.add_paragraph()
        p.paragraph_format.space_after=Pt(12)
        p.paragraph_format.keep_with_next=True
        borders=OxmlElement("w:pBdr")
        line=OxmlElement("w:bottom")
        for k,v in {"val":"single","sz":"8","space":"1","color":"4F81BD"}.items():
            line.set(qn("w:"+k),v)
        borders.append(line)
        p._p.get_or_add_pPr().append(borders)
    return d

def question(doc, stem, options):
    """Preserve the input's question number and option labels; do not generate any."""
    for i,txt in enumerate([stem]+list(options)):
        p=doc.add_paragraph()
        p.add_run(txt).bold=i==0
        fmt=p.paragraph_format
        fmt.keep_with_next=i<len(options)
        fmt.keep_together=True
        fmt.space_before=Pt(5 if i==0 else 0)
        fmt.space_after=Pt(2 if i==0 else 1)

def audit(path, pairs=None):
    """Report suspicious student-document content. Does not replace print preview."""
    d=Document(path)
    issues=[]
    for i,s in enumerate(d.sections,1):
        if any(x is None or abs(x.mm-y)>.4 for x,y in [(s.page_width,210),(s.page_height,297)]):
            issues.append(f"Section {i}: check A4 portrait")
    found=[]
    for i,para in enumerate(d.element.body.iter(qn('w:p')),1):
        txt=''.join(x.text or '' for x in para.iter(qn('w:t')))
        if re.search(r'(?i)audio\s*[:：]|(?:audio|item_level)[/\\]|\.(mp3|m4a|wav)\b|answer key|答案[:：]|正确答案',txt):
            issues.append(f"Paragraph {i}: inspect audio path or answer leak")
        if re.search(r'[a-zA-Z]\s*_{2,}',txt):
            issues.append(f"Paragraph {i}: inspect merged underscores")
        if pairs is not None:
            for m in re.finditer(r'(?<![a-zA-Z])([a-zA-Z]+)((?:[\s\u00a0]*_)+)',txt):
                found.append((m[1],m[2].count('_')))
    if pairs is not None:
        expected=[(pre,blank(pre,word).count('_')) for pre,word in pairs]
        if len(found)!=len(expected):
            issues.append(f"Blank count {len(found)}; expected {len(expected)}")
        for i,(actual,wanted) in enumerate(zip(found,expected),1):
            if actual!=wanted:issues.append(f"Blank {i}: {actual}; expected {wanted}")
    return issues

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('docx')
    ap.add_argument('--pairs',help='UTF-8 JSON list of [prefix, full_word] in student order')
    args=ap.parse_args()
    pairs=None
    if args.pairs:
        with open(args.pairs,encoding='utf-8') as f:pairs=json.load(f)
    issues=audit(args.docx,pairs)
    print('\n'.join(issues) or 'Automatic checks passed. Verify source and page layout visually.')
    raise SystemExit(int(bool(issues)))
