# -*- coding: utf-8 -*-
"""Sinh báo cáo Tiểu luận chuyên ngành (.docx) từ các tệp nội dung DSL trong ../content.

Khung trang (bìa có viền / phần đầu số La Mã / nội dung số Ả-rập + hỗ trợ trang ngang A4 Landscape
cho sơ đồ kiến trúc lớn) và các style được lấy từ bản sao của D:/BaoCao-Mau-ThayPhung.docx,
sau đó chuẩn hóa đồng bộ 100% theo D:/Mau-5-TrinhBay-KLTN.pdf.
Chạy:  python scripts/build_report.py
"""
import copy
import os
import re
import sys

import docx
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from lxml import etree

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                      # thesis-report/
DOCS = os.path.dirname(ROOT)                      # docs-repo/
sys.path.insert(0, HERE)
from equations import EQ  # noqa: E402

TEMPLATE = 'D:/BaoCao-Mau-ThayPhung.docx'
XSL = 'C:/Program Files/Microsoft Office/root/Office16/MML2OMML.XSL'
OUT = os.path.join(ROOT, 'build', 'Nhom06_BaoCao_TLCN_CAT-Rasch.docx')
LOGO = os.path.join(ROOT, 'assets', 'logo_fit_hcmute.png')
TEXT_W_PORTRAIT_CM = 16.0   # A4 dọc: 21.0 - 3.0 (trái) - 2.0 (phải)
TEXT_W_LANDSCAPE_CM = 24.7  # A4 ngang: 29.7 - 3.0 - 2.0

COVER = {
    'school': 'TRƯỜNG ĐẠI HỌC CÔNG NGHỆ KỸ THUẬT TP. HỒ CHÍ MINH',
    'faculty': 'KHOA CÔNG NGHỆ THÔNG TIN',
    'dept': 'BỘ MÔN CÔNG NGHỆ PHẦN MỀM',
    'students': ['HUỲNH HOÀI PHƯƠNG – 23110289', 'PHẠM TRẦN THIÊN ĐĂNG – 23110203'],
    'title': 'XÂY DỰNG HỆ THỐNG CHẨN ĐOÁN NĂNG LỰC NGÔN NGỮ TOÀN DIỆN CHO SINH VIÊN TÍCH HỢP TRÍ TUỆ NHÂN TẠO TỰ THÍCH ỨNG',
    'kind': 'TIỂU LUẬN CHUYÊN NGÀNH CÔNG NGHỆ THÔNG TIN',
    'advisor': 'TS. MAI ANH THƠ',
    'course': 'KHÓA 2023 – 2027',
    'date': 'TP. HỒ CHÍ MINH, THÁNG 12 NĂM 2026',
}

_xslt = None


def mathml_to_omml(mml):
    global _xslt
    if _xslt is None:
        _xslt = etree.XSLT(etree.parse(XSL))
    return _xslt(etree.fromstring(mml)).getroot()


def set_run_font_tnr(rPr):
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = OxmlElement('w:rFonts')
        rPr.insert(0, rFonts)
    for attr in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'):
        rFonts.set(qn(attr), 'Times New Roman')


def set_cell_margins(cell_or_tc, top=75, bottom=75, left=105, right=105):
    """Đặt cell padding (đơn vị dxa = 1/20 pt) để bảng thoáng, đồng nhất toàn báo cáo."""
    tc = cell_or_tc._tc if hasattr(cell_or_tc, '_tc') else cell_or_tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = tcPr.find(qn('w:tcMar'))
    if tcMar is None:
        tcMar = OxmlElement('w:tcMar')
        tcPr.append(tcMar)
    for name, val in (('top', top), ('bottom', bottom), ('left', left), ('right', right)):
        node = tcMar.find(qn(f'w:{name}'))
        if node is None:
            node = OxmlElement(f'w:{name}')
            tcMar.append(node)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')


def set_cell_border(tc, **kwargs):
    """Tùy chỉnh đường viền ô (ví dụ ẩn viền cho bảng hành chính/chữ ký)."""
    tcPr = tc.get_or_add_tcPr()
    tcBorders = tcPr.find(qn('w:tcBorders'))
    if tcBorders is None:
        tcBorders = OxmlElement('w:tcBorders')
        tcPr.append(tcBorders)
    for edge, val in kwargs.items():
        edge_el = tcBorders.find(qn(f'w:{edge}'))
        if edge_el is None:
            edge_el = OxmlElement(f'w:{edge}')
            tcBorders.append(edge_el)
        edge_el.set(qn('w:val'), val.get('val', 'none'))
        if 'sz' in val:
            edge_el.set(qn('w:sz'), str(val['sz']))
        if 'color' in val:
            edge_el.set(qn('w:color'), val['color'])


# ----------------------------------------------------------------------------- styles
def fix_styles(d):
    st = d.styles

    def setf(name, size, bold=None, italic=None, align=None, ls=None, sb=None, sa=None, caps=None):
        s = st[name]
        s.font.name = 'Times New Roman'
        set_run_font_tnr(s.element.get_or_add_rPr())
        s.font.size = Pt(size)
        s.font.color.rgb = RGBColor(0, 0, 0)
        if bold is not None:
            s.font.bold = bold
        if italic is not None:
            s.font.italic = italic
        if caps is not None:
            s.font.all_caps = caps
        pf = s.paragraph_format
        if align is not None:
            pf.alignment = align
        if ls is not None:
            pf.line_spacing = ls
        if sb is not None:
            pf.space_before = Pt(sb)
        if sa is not None:
            pf.space_after = Pt(sa)
        pf.widow_control = True

    # Quy chuẩn Mẫu 5 Khoa CNTT:
    # Tên chương: 14pt, IN HOA, ĐẬM, Giữa
    # Tiểu mục mức 1 (1.1): 13pt, IN HOA, ĐẬM, Trái
    # Tiểu mục mức 2 (1.1.1): 13pt, Chữ thường, đậm, Trái
    # Tiểu mục mức 3 (1.1.1.1): 13pt, Chữ thường, nghiêng, Trái
    # Nội dung: 13pt, Normal, Đều 2 bên, giãn dòng 1.5 lines
    # Tên bảng: 11pt, Đậm, Giữa, trên bảng
    # Tên hình: 11pt, Đậm, Giữa, dưới hình
    # Chú thích bảng: 10pt, Nghiêng, Giữa, dưới bảng
    # Tài liệu tham khảo: 11pt, Thường, Trái
    setf('Normal', 13, False, False, WD_ALIGN_PARAGRAPH.JUSTIFY, 1.5, 0, 6)
    setf('Heading 1', 14, True, False, WD_ALIGN_PARAGRAPH.CENTER, 1.5, 0, 12, caps=True)
    setf('Heading 2', 13, True, False, WD_ALIGN_PARAGRAPH.LEFT, 1.5, 12, 6, caps=True)
    setf('Heading 3', 13, True, False, WD_ALIGN_PARAGRAPH.LEFT, 1.5, 8, 4, caps=False)
    setf('Heading 4', 13, False, True, WD_ALIGN_PARAGRAPH.LEFT, 1.5, 6, 3, caps=False)
    setf('TableCaption', 11, True, False, WD_ALIGN_PARAGRAPH.CENTER, 1.3, 8, 4)
    setf('FigureCaption', 11, True, False, WD_ALIGN_PARAGRAPH.CENTER, 1.3, 4, 10)
    setf('TOCTitle', 14, True, False, WD_ALIGN_PARAGRAPH.CENTER, 1.5, 0, 8, caps=True)
    setf('List Bullet', 13, False, False, WD_ALIGN_PARAGRAPH.JUSTIFY, 1.5, 0, 4)

    for h in ('Heading 1', 'Heading 2', 'Heading 3', 'Heading 4', 'TableCaption'):
        st[h].paragraph_format.keep_with_next = True
        st[h].paragraph_format.keep_together = True

    # TOC levels
    for i in (1, 2, 3):
        try:
            s = st[f'TOC {i}']
        except KeyError:
            s = st.add_style(f'TOC {i}', 1)
        s.font.name = 'Times New Roman'
        set_run_font_tnr(s.element.get_or_add_rPr())
        s.font.size = Pt(13)
        s.font.color.rgb = RGBColor(0, 0, 0)
        s.paragraph_format.left_indent = Cm(0.55 * (i - 1))
        s.paragraph_format.space_before = Pt(1.5 if i == 1 else 0)
        s.paragraph_format.space_after = Pt(1)
        s.paragraph_format.line_spacing = 1.12
        s.font.bold = (i == 1)

    try:
        s = st['Table of Figures']
    except KeyError:
        s = st.add_style('Table of Figures', 1)
    s.font.name = 'Times New Roman'
    set_run_font_tnr(s.element.get_or_add_rPr())
    s.font.size = Pt(13)
    s.font.color.rgb = RGBColor(0, 0, 0)
    s.paragraph_format.line_spacing = 1.12
    s.paragraph_format.space_after = Pt(1)


# ----------------------------------------------------------------------------- builder
class Builder:
    def __init__(self):
        self.d = docx.Document(TEMPLATE)
        body = self.d.element.body
        secs = [s._sectPr for s in self.d.sections]
        self.sect_cover = copy.deepcopy(secs[0])
        self.sect_front = copy.deepcopy(secs[1])
        self.sect_body_template = copy.deepcopy(secs[2])

        # Gắn footer đánh số trang vào sect_body_template (lấy rId từ sect_front để cả tài liệu đánh số ở giữa bên dưới)
        front_fref = self.sect_front.find(qn('w:footerReference'))
        if front_fref is not None and self.sect_body_template.find(qn('w:footerReference')) is None:
            self.sect_body_template.insert(0, copy.deepcopy(front_fref))

        # Cover: viền đôi trên cả trang bìa chính và bìa phụ
        pb = self.sect_cover.find(qn('w:pgBorders'))
        if pb is not None:
            pb.set(qn('w:display'), 'allPages')

        # Xóa toàn bộ nội dung mẫu, chỉ giữ lại sectPr cuối cùng của body
        for el in list(body):
            if el.tag != qn('w:sectPr'):
                body.remove(el)
        # Đồng bộ sectPr cuối cùng của body (có sẵn footerReference)
        final_sect = body.find(qn('w:sectPr'))
        if final_sect is not None and front_fref is not None and final_sect.find(qn('w:footerReference')) is None:
            final_sect.insert(0, copy.deepcopy(front_fref))

        fix_styles(self.d)
        self.body = body
        self.counts = {'table': 0, 'fig': 0, 'eq': 0}
        self.chapter = None
        self.is_landscape = False

    @property
    def text_w_cm(self):
        return TEXT_W_LANDSCAPE_CM if self.is_landscape else TEXT_W_PORTRAIT_CM

    def _make_body_sectpr(self, landscape=False, restart_decimal=False):
        sp = copy.deepcopy(self.sect_body_template)
        pgSz = sp.find(qn('w:pgSz'))
        pgMar = sp.find(qn('w:pgMar'))
        if landscape:
            pgSz.set(qn('w:w'), '16838')
            pgSz.set(qn('w:h'), '11906')
            pgSz.set(qn('w:orient'), 'landscape')
            # Lề trang ngang: trên 3.0 cm (gáy đóng sách), dưới 2.0 cm, trái 2.0 cm, phải 2.0 cm -> vùng ngang 25.7 cm, vùng cao 16.0 cm
            pgMar.set(qn('w:top'), '1701')
            pgMar.set(qn('w:bottom'), '1134')
            pgMar.set(qn('w:left'), '1134')
            pgMar.set(qn('w:right'), '1134')
        else:
            pgSz.set(qn('w:w'), '11906')
            pgSz.set(qn('w:h'), '16838')
            if qn('w:orient') in pgSz.attrib:
                del pgSz.attrib[qn('w:orient')]
            pgMar.set(qn('w:top'), '1134')
            pgMar.set(qn('w:bottom'), '1134')
            pgMar.set(qn('w:left'), '1701')
            pgMar.set(qn('w:right'), '1134')

        pgNum = sp.find(qn('w:pgNumType'))
        if restart_decimal:
            if pgNum is None:
                pgNum = OxmlElement('w:pgNumType')
                sp.append(pgNum)
            pgNum.set(qn('w:fmt'), 'decimal')
            pgNum.set(qn('w:start'), '1')
        else:
            # Tiếp tục đánh số trang liên tục từ section trước
            if pgNum is not None:
                if qn('w:start') in pgNum.attrib:
                    del pgNum.attrib[qn('w:start')]
                pgNum.set(qn('w:fmt'), 'decimal')
        return sp

    # --- low level
    def p(self, text='', style=None, align=None):
        para = self.d.add_paragraph(style=style)
        if text:
            self.inline(para, text)
        if align is not None:
            para.alignment = align
        return para

    def inline(self, para, text, size=None, bold=None, italic=None, color=None):
        # Hỗ trợ **bold**, *italic*, `code` — thống nhất font Times New Roman (không đổi sang Courier nhưng định dạng chuẩn xác)
        tokens = re.split(r'(\*\*[^*]+\*\*|\*[^*\s][^*]*\*|`[^`]+`)', text)
        for t in tokens:
            if not t:
                continue
            b, i = bold, italic
            if t.startswith('**') and t.endswith('**') and len(t) > 4:
                t, b = t[2:-2], True
            elif t.startswith('`') and t.endswith('`') and len(t) > 2:
                t = t[1:-1]
            elif t.startswith('*') and t.endswith('*') and len(t) > 2:
                t, i = t[1:-1], True
            t = t.replace('`', '')
            r = para.add_run(t)
            r.font.name = 'Times New Roman'
            set_run_font_tnr(r._r.get_or_add_rPr())
            if b is not None:
                r.bold = b
            if i is not None:
                r.italic = i
            if size:
                r.font.size = Pt(size)
            if color:
                r.font.color.rgb = color
        return para

    def page_break(self):
        para = self.d.add_paragraph()
        para.add_run().add_break(WD_BREAK.PAGE)
        para.paragraph_format.space_after = Pt(0)
        para.paragraph_format.space_before = Pt(0)
        para.paragraph_format.line_spacing = 1.0
        return para

    def section_break(self, sectpr):
        """Kết thúc section hiện tại (đặt sectPr vào đoạn cuối cùng)."""
        para = self.d.add_paragraph()
        para.paragraph_format.space_after = Pt(0)
        para.paragraph_format.space_before = Pt(0)
        para.paragraph_format.line_spacing = Pt(1)
        pPr = para._p.get_or_add_pPr()
        pPr.append(copy.deepcopy(sectpr))

    def set_orientation(self, landscape: bool):
        if self.is_landscape == landscape:
            return
        # Kết thúc section hiện tại với hướng trang cũ
        is_first_body_break = (not self._has_switched_body_section)
        sp_prev = self._make_body_sectpr(landscape=self.is_landscape, restart_decimal=is_first_body_break)
        self._has_switched_body_section = True
        self.section_break(sp_prev)
        self.is_landscape = landscape

    def field(self, para, instr, placeholder='Nhấn chuột phải và chọn Update Field (F9) để cập nhật.'):
        def fc(t):
            r = OxmlElement('w:r')
            f = OxmlElement('w:fldChar')
            f.set(qn('w:fldCharType'), t)
            r.append(f)
            return r
        para._p.append(fc('begin'))
        r = OxmlElement('w:r')
        it = OxmlElement('w:instrText')
        it.set(qn('xml:space'), 'preserve')
        it.text = f' {instr} '
        r.append(it)
        para._p.append(r)
        para._p.append(fc('separate'))
        r = OxmlElement('w:r')
        t = OxmlElement('w:t')
        t.text = placeholder
        r.append(t)
        para._p.append(r)
        para._p.append(fc('end'))

    # --- blocks
    def heading(self, level, text):
        if level == 1:
            first = len(self.body) <= 1 or self._last_is_break()
            m = re.match(r'(CHƯƠNG|PHỤ LỤC)\s+([0-9A-K]+)', text)
            self.chapter = m.group(2) if m else None
        h = self.d.add_paragraph(style=f'Heading {level}')
        if level == 1 and not first:
            h.paragraph_format.page_break_before = True
        # Đảm bảo chữ tiểu mục mức 1 (Heading 2) và Tên chương (Heading 1) viết IN HOA thực sự cả trong TOC
        if level in (1, 2):
            text = text.upper()
        self.inline(h, text)
        return h

    def _last_is_break(self):
        last = [e for e in self.body if e.tag == qn('w:p')]
        if not last:
            return True
        x = last[-1]
        return bool(x.findall('.//' + qn('w:sectPr'))) or bool(x.findall('.//' + qn('w:br')))

    def bullet(self, text, level=0):
        para = self.d.add_paragraph(style='List Bullet')
        if level:
            para.paragraph_format.left_indent = Cm(1.2 + 0.6 * level)
        self.inline(para, text)
        return para

    def table_caption(self, text):
        self.counts['table'] += 1
        return self.p(text, style='TableCaption')

    def table(self, rows, font=12, widths=None, has_note=False):
        """Quy chuẩn Mẫu 5: Bảng (table) cỡ chữ chuẩn 12pt (chỉ thu về 11pt cho bảng cực nhiều cột nếu khai báo tường minh, không nhỏ hơn 11pt)."""
        font = max(float(font), 11.0)
        ncol = max(len(r) for r in rows)
        rows = [r + [''] * (ncol - len(r)) for r in rows]
        t = self.d.add_table(rows=len(rows), cols=ncol)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.autofit = False

        tblPr = t._tbl.tblPr
        borders = OxmlElement('w:tblBorders')
        for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
            b = OxmlElement(f'w:{e}')
            b.set(qn('w:val'), 'single')
            b.set(qn('w:sz'), '6' if e in ('top', 'bottom') else '4')
            b.set(qn('w:color'), '222222')
            borders.append(b)
        tblPr.append(borders)
        lay = OxmlElement('w:tblLayout')
        lay.set(qn('w:type'), 'fixed')
        tblPr.append(lay)

        avail_w = self.text_w_cm
        if widths is None:
            lens = []
            for c in range(ncol):
                L = max(min(len(r[c]), 85) for r in rows)
                lens.append(max(L, 6) ** 0.78)
            tot = sum(lens)
            widths = [avail_w * x / tot for x in lens]
            widths = [max(w, 1.45) for w in widths]
            s = sum(widths)
            widths = [w * avail_w / s for w in widths]
        else:
            s = sum(widths)
            if abs(s - avail_w) > 0.05:
                widths = [w * avail_w / s for w in widths]

        # Thiết lập tblGrid chuẩn để Word không tự bóp cột
        tblGrid = t._tbl.tblGrid
        for g in list(tblGrid):
            tblGrid.remove(g)
        for w in widths:
            gc = OxmlElement('w:gridCol')
            gc.set(qn('w:w'), str(int(round(w * 567))))
            tblGrid.append(gc)

        # Kiểm tra cột nào toàn giá trị ngắn (mã, số thứ tự, trạng thái <= 12 ký tự) để căn giữa đồng bộ cả cột
        col_align = []
        for ci in range(ncol):
            data_cells = [rows[ri][ci].strip() for ri in range(1, len(rows)) if rows[ri][ci].strip()]
            max_len = max((len(x) for x in data_cells), default=0)
            is_short_col = (max_len <= 11 and ci == 0) or (max_len <= 9)
            col_align.append(WD_ALIGN_PARAGRAPH.CENTER if is_short_col else WD_ALIGN_PARAGRAPH.LEFT)

        last_ri = len(rows) - 1
        for ri, r in enumerate(rows):
            tr = t.rows[ri]
            trPr = tr._tr.get_or_add_trPr()
            if ri == 0:
                h = OxmlElement('w:tblHeader')
                h.set(qn('w:val'), 'true')
                trPr.append(h)
            cs = OxmlElement('w:cantSplit')
            trPr.append(cs)

            for ci, txt in enumerate(r):
                cell = tr.cells[ci]
                cell.width = Cm(widths[ci])
                cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER if ri == 0 else WD_ALIGN_VERTICAL.TOP
                set_cell_margins(cell, top=75, bottom=75, left=100, right=100)

                para = cell.paragraphs[0]
                for k, line in enumerate(txt.split('<br>')):
                    if k:
                        para = cell.add_paragraph()
                    pf = para.paragraph_format
                    pf.space_before = Pt(1)
                    pf.space_after = Pt(1)
                    pf.line_spacing = 1.15
                    pf.first_line_indent = Cm(0)
                    # Giữ dòng tiêu đề gắn với dòng dữ liệu đầu; nếu có chú thích dưới bảng thì gắn dòng cuối với chú thích
                    if ri == 0 or (has_note and ri == last_ri):
                        pf.keep_with_next = True
                    if ri == 0:
                        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        self.inline(para, line.strip(), size=font, bold=True)
                    else:
                        para.alignment = col_align[ci]
                        self.inline(para, line.strip(), size=font)
                if ri == 0:
                    tcPr = cell._tc.get_or_add_tcPr()
                    shd = OxmlElement('w:shd')
                    shd.set(qn('w:val'), 'clear')
                    shd.set(qn('w:color'), 'auto')
                    shd.set(qn('w:fill'), 'E8EEF7')
                    tcPr.append(shd)
        return t

    def table_note(self, text):
        """Quy chuẩn Mẫu 5: Chú thích bảng 10pt, Nghiêng, Giữa, dưới bảng."""
        para = self.p('', align=WD_ALIGN_PARAGRAPH.CENTER)
        self.inline(para, text, size=10, italic=True)
        para.paragraph_format.space_before = Pt(3)
        para.paragraph_format.space_after = Pt(8)
        para.paragraph_format.line_spacing = 1.2
        para.paragraph_format.first_line_indent = Cm(0)
        return para

    def figure(self, path, caption, width_cm=15.2, max_h_cm=None):
        full = path if os.path.isabs(path) else os.path.join(DOCS, path)
        if not os.path.exists(full):
            raise FileNotFoundError(full)
        from PIL import Image
        with Image.open(full) as im:
            w, h = im.size
        avail_w = self.text_w_cm
        if max_h_cm is None:
            max_h_cm = 14.2 if self.is_landscape else 20.5
        width_cm = min(width_cm, avail_w)
        if h / w * width_cm > max_h_cm:
            width_cm = max_h_cm * w / h
        para = self.p('', align=WD_ALIGN_PARAGRAPH.CENTER)
        para.paragraph_format.keep_with_next = True
        para.paragraph_format.line_spacing = 1.0
        para.paragraph_format.space_before = Pt(6)
        para.paragraph_format.space_after = Pt(2)
        para.paragraph_format.first_line_indent = Cm(0)
        para.add_run().add_picture(full, width=Cm(width_cm))
        self.counts['fig'] += 1
        cap_p = self.p(caption, style='FigureCaption')
        cap_p.paragraph_format.first_line_indent = Cm(0)

    def equation(self, key, number):
        para = self.d.add_paragraph()
        pf = para.paragraph_format
        pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf.first_line_indent = Cm(0)
        pf.space_before = Pt(4)
        pf.space_after = Pt(6)
        pf.line_spacing = 1.3
        w = self.text_w_cm
        pf.tab_stops.add_tab_stop(Cm(w / 2), 1)   # center
        pf.tab_stops.add_tab_stop(Cm(w), 2)       # right
        para.add_run('\t')
        para._p.append(mathml_to_omml(EQ[key]))
        r = para.add_run(f'\t({number})')
        r.font.name = 'Times New Roman'
        r.font.size = Pt(13)
        self.counts['eq'] += 1

    def placeholder(self, text):
        """Khung chờ bổ sung minh chứng thật: trình bày trang trọng trong bảng 1 ô viền nét đứt mảnh, nền xám nhạt."""
        t = self.d.add_table(rows=1, cols=1)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.autofit = False
        cell = t.rows[0].cells[0]
        cell.width = Cm(self.text_w_cm - 0.6)
        set_cell_margins(cell, top=110, bottom=110, left=160, right=160)
        border_spec = {'val': 'dashed', 'sz': 6, 'color': '7F7F7F'}
        set_cell_border(cell._tc, top=border_spec, bottom=border_spec, left=border_spec, right=border_spec)
        tcPr = cell._tc.get_or_add_tcPr()
        shd = OxmlElement('w:shd')
        shd.set(qn('w:val'), 'clear')
        shd.set(qn('w:color'), 'auto')
        shd.set(qn('w:fill'), 'F8F9FA')
        tcPr.append(shd)

        para = cell.paragraphs[0]
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pf = para.paragraph_format
        pf.space_before = Pt(2)
        pf.space_after = Pt(2)
        pf.line_spacing = 1.3
        pf.first_line_indent = Cm(0)
        self.inline(para, f'[{text}]', size=11.5, bold=True, italic=True, color=RGBColor(60, 60, 60))

        sp = self.p('')
        sp.paragraph_format.space_before = Pt(0)
        sp.paragraph_format.space_after = Pt(4)
        sp.paragraph_format.line_spacing = 1.0
        return t

    # ------------------------------------------------------------------ DSL
    def render_file(self, path):
        lines = open(path, encoding='utf-8').read().split('\n')
        i = 0
        while i < len(lines):
            ln = lines[i].rstrip()
            s = ln.strip()
            if not s or s.startswith('<!--'):
                i += 1
                continue
            if s == 'LANDSCAPE_START':
                self.set_orientation(True)
                i += 1
                continue
            if s == 'LANDSCAPE_END':
                self.set_orientation(False)
                i += 1
                continue
            if s.startswith('#'):
                self.refmode = False
                m = re.match(r'(#+)\s+(.*)', s)
                self.heading(len(m.group(1)), m.group(2))
                i += 1
                continue
            if s.startswith('TABLE:'):
                cap = s[6:].strip()
                opts = {}
                m = re.match(r'(.*)\s+\{(.*)\}$', cap)
                if m:
                    cap = m.group(1)
                    for kv in m.group(2).split(','):
                        k, v = kv.split('=')
                        opts[k.strip()] = v.strip()
                i += 1
                rows = []
                while i < len(lines) and lines[i].strip().startswith('|'):
                    raw = lines[i].strip()
                    if re.match(r'^\|[\s:\-|]+\|$', raw):
                        i += 1
                        continue
                    cells = [c.strip() for c in re.split(r'(?<!\\)\|', raw.strip('|'))]
                    rows.append([c.replace('\\|', '|') for c in cells])
                    i += 1
                has_note = (i < len(lines) and lines[i].strip().startswith('NOTE:'))
                if cap != '-':
                    self.table_caption(cap)
                widths = [float(x) for x in opts['w'].split('/')] if 'w' in opts else None
                # Mặc định cỡ chữ trong bảng là 12pt theo Mẫu 5
                self.table(rows, font=float(opts.get('font', 12)), widths=widths, has_note=has_note)
                if has_note:
                    self.table_note(lines[i].strip()[5:].strip())
                    i += 1
                else:
                    sp = self.p('')
                    sp.paragraph_format.space_after = Pt(2)
                    sp.paragraph_format.space_before = Pt(0)
                    sp.paragraph_format.line_spacing = 1.0
                continue
            if s.startswith('FIG:'):
                parts = [x.strip() for x in s[4:].split('|')]
                w = float(parts[2]) if len(parts) > 2 else (23.5 if self.is_landscape else 15.0)
                max_h = float(parts[3]) if len(parts) > 3 else None
                self.figure(parts[0], parts[1], w, max_h)
                i += 1
                continue
            if s.startswith('EQ:'):
                k, n = [x.strip() for x in s[3:].split('|')]
                self.equation(k, n)
                i += 1
                continue
            if s.startswith('PLACEHOLDER:'):
                self.placeholder(s[12:].strip())
                i += 1
                continue
            if s == 'REFS:':
                self.refmode = True
                i += 1
                continue
            if getattr(self, 'refmode', False) and re.match(r'^\[\d+\]', s):
                # Quy chuẩn Mẫu 5: Tài liệu tham khảo cỡ 11pt, Thường, Canh lề Trái
                para = self.d.add_paragraph()
                pf = para.paragraph_format
                pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
                pf.line_spacing = 1.35
                pf.space_after = Pt(4)
                pf.left_indent = Cm(0.95)
                pf.first_line_indent = Cm(-0.95)
                pf.tab_stops.add_tab_stop(Cm(0.95))
                m = re.match(r'^(\[\d+\])\s*(.*)$', s)
                self.inline(para, m.group(1) + '\t' + m.group(2), size=11)
                i += 1
                continue
            if s == 'PAGEBREAK':
                self.page_break()
                i += 1
                continue
            if s.startswith('- '):
                self.bullet(s[2:])
                i += 1
                continue
            if s.startswith('  - '):
                self.bullet(s[4:], 1)
                i += 1
                continue
            if s.startswith('CENTER:'):
                para = self.p(s[7:].strip(), align=WD_ALIGN_PARAGRAPH.CENTER)
                para.paragraph_format.first_line_indent = Cm(0)
                i += 1
                continue
            if s.startswith('RIGHT:'):
                para = self.p(s[6:].strip(), align=WD_ALIGN_PARAGRAPH.RIGHT)
                para.paragraph_format.first_line_indent = Cm(0)
                i += 1
                continue
            if s.startswith('NOIND:'):
                para = self.p(s[6:].strip())
                para.paragraph_format.first_line_indent = Cm(0)
                i += 1
                continue
            # Paragraph thường (gộp các dòng liên tiếp)
            buf = [s]
            i += 1
            while i < len(lines) and lines[i].strip() and not re.match(
                r'^(#|TABLE:|FIG:|EQ:|PLACEHOLDER:|PAGEBREAK|LANDSCAPE_START|LANDSCAPE_END|- |  - |\||NOTE:|CENTER:|RIGHT:|NOIND:)',
                lines[i].strip()
            ):
                buf.append(lines[i].strip())
                i += 1
            para = self.p(' '.join(buf))
            para.paragraph_format.first_line_indent = Cm(1.0)

    # ------------------------------------------------------------------ front matter
    def cover(self):
        C = COVER

        def line(text, size, bold=True, sa=0, sb=0, align=WD_ALIGN_PARAGRAPH.CENTER, ls=1.2):
            para = self.d.add_paragraph()
            para.alignment = align
            pf = para.paragraph_format
            pf.space_after = Pt(sa)
            pf.space_before = Pt(sb)
            pf.line_spacing = ls
            pf.first_line_indent = Cm(0)
            r = para.add_run(text)
            r.bold = bold
            r.font.size = Pt(size)
            r.font.name = 'Times New Roman'
            set_run_font_tnr(r._r.get_or_add_rPr())
            return para

        for k in range(2):
            line(C['school'], 14, sb=4)
            line(C['faculty'], 14)
            line(C['dept'], 14, sa=22)
            para = line('', 12, sa=22)
            if os.path.exists(LOGO):
                para.add_run().add_picture(LOGO, width=Cm(3.6))
            for idx, s in enumerate(C['students']):
                line(s, 14, sa=(36 if idx == len(C['students']) - 1 else 2))
            line('ĐỀ TÀI:', 13, align=WD_ALIGN_PARAGRAPH.LEFT, sa=8)
            line(C['title'], 17.5, sa=42, ls=1.25)
            line(C['kind'], 14, sa=42)
            line('GIẢNG VIÊN HƯỚNG DẪN', 13, sa=4)
            line(C['advisor'], 14, sa=64)
            line(C['course'], 13, sa=4)
            line(C['date'], 13, bold=False, sa=0)
            if k == 0:
                self.d.paragraphs[-1].add_run().add_break(WD_BREAK.PAGE)
        self.section_break(self.sect_cover)

    def review_form(self, form_title, role_label, is_first=False):
        """Phiếu nhận xét Mẫu 5A / 5B: Quốc hiệu - Tiêu ngữ đặt ở ĐẦU trang (không có dòng tiêu đề thừa phía trên),
        và không gắn vào Mục lục chính theo đúng cấu trúc BaoCao-Mau-ThayPhung.docx & Mau-5-TrinhBay-KLTN.pdf."""
        if not is_first:
            self.page_break()
        t = self.d.add_table(rows=1, cols=2)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.autofit = False
        left = ['ĐH CÔNG NGHỆ KỸ THUẬT TP.HCM', 'KHOA CÔNG NGHỆ THÔNG TIN', '*******']
        right = ['CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM', 'Độc lập – Tự do – Hạnh phúc', '*******']
        no_b = {'val': 'none'}
        for cell, lines_ in ((t.rows[0].cells[0], left), (t.rows[0].cells[1], right)):
            cell.width = Cm(8.0)
            set_cell_border(cell._tc, top=no_b, bottom=no_b, left=no_b, right=no_b)
            for k, s in enumerate(lines_):
                para = cell.paragraphs[0] if k == 0 else cell.add_paragraph()
                para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                para.paragraph_format.line_spacing = 1.15
                para.paragraph_format.space_after = Pt(0)
                para.paragraph_format.first_line_indent = Cm(0)
                self.inline(para, s, size=12, bold=True)

        title_p = self.p('', align=WD_ALIGN_PARAGRAPH.CENTER)
        title_p.paragraph_format.space_before = Pt(14)
        title_p.paragraph_format.space_after = Pt(12)
        title_p.paragraph_format.first_line_indent = Cm(0)
        self.inline(title_p, form_title, size=15, bold=True)

        info = [
            'Họ và tên Sinh viên 1: Huỳnh Hoài Phương\tMSSV 1: 23110289',
            'Họ và tên Sinh viên 2: Phạm Trần Thiên Đăng\tMSSV 2: 23110203',
            'Ngành: Công nghệ Thông tin',
            'Tên đề tài: Xây dựng hệ thống chẩn đoán năng lực ngôn ngữ toàn diện cho sinh viên tích hợp trí tuệ nhân tạo tự thích ứng',
            f'Họ và tên {role_label}: ' + ('TS. Mai Anh Thơ' if 'hướng dẫn' in role_label else '........................................................'),
        ]
        for s in info:
            para = self.p(s)
            para.paragraph_format.tab_stops.add_tab_stop(Cm(10.8))
            para.paragraph_format.space_after = Pt(3)
            para.paragraph_format.line_spacing = 1.3
            para.paragraph_format.first_line_indent = Cm(0)

        h = self.p('', align=WD_ALIGN_PARAGRAPH.LEFT)
        h.paragraph_format.space_before = Pt(8)
        h.paragraph_format.space_after = Pt(4)
        h.paragraph_format.first_line_indent = Cm(0)
        self.inline(h, 'NHẬN XÉT', size=13, bold=True)

        items = [
            ('1. Về nội dung đề tài và khối lượng thực hiện:', 3),
            ('2. Ưu điểm:', 3),
            ('3. Khuyết điểm:', 3),
            ('4. Đề nghị cho bảo vệ hay không?', 1),
            ('5. Đánh giá loại:', 1),
            ('6. Điểm:', 1),
        ]
        for label, n_lines in items:
            para = self.p(label)
            para.paragraph_format.space_before = Pt(3)
            para.paragraph_format.space_after = Pt(1)
            para.paragraph_format.line_spacing = 1.25
            para.paragraph_format.first_line_indent = Cm(0)
            for _ in range(n_lines):
                q = self.p('.' * 145)
                q.paragraph_format.space_after = Pt(2)
                q.paragraph_format.line_spacing = 1.25
                q.paragraph_format.first_line_indent = Cm(0)
                q.runs[0].font.size = Pt(10)

        # Bảng chữ ký 2 cột không viền ở góc phải (căn giữa trong cột phải chuẩn hành chính Việt Nam)
        sig_tbl = self.d.add_table(rows=1, cols=2)
        sig_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        sig_tbl.autofit = False
        c_left, c_right = sig_tbl.rows[0].cells[0], sig_tbl.rows[0].cells[1]
        c_left.width = Cm(7.5)
        c_right.width = Cm(8.5)
        for c in (c_left, c_right):
            set_cell_border(c._tc, top=no_b, bottom=no_b, left=no_b, right=no_b)
        sig_lines = [
            ('TP. Hồ Chí Minh, ngày ..... tháng ..... năm 2026', False, True),
            (role_label[0].upper() + role_label[1:], True, False),
            ('(Ký và ghi rõ họ tên)', False, True),
        ]
        for k, (stxt, sb, si) in enumerate(sig_lines):
            sp = c_right.paragraphs[0] if k == 0 else c_right.add_paragraph()
            sp.alignment = WD_ALIGN_PARAGRAPH.CENTER
            sp.paragraph_format.space_before = Pt(8 if k == 0 else 2)
            sp.paragraph_format.space_after = Pt(0)
            sp.paragraph_format.line_spacing = 1.2
            sp.paragraph_format.first_line_indent = Cm(0)
            self.inline(sp, stxt, size=12.5, bold=sb, italic=si)

    def toc(self, title, instr, style='TOCTitle'):
        if style == 'TOCTitle':
            self.page_break()
            self.p(title, style='TOCTitle')
        else:
            self.heading(1, title)
        para = self.d.add_paragraph()
        self.field(para, instr)
        ef = para.paragraph_format
        ef.space_after = Pt(0)
        ef.space_before = Pt(0)
        ef.line_spacing = Pt(1)
        rpr = OxmlElement('w:rPr')
        sz = OxmlElement('w:sz')
        sz.set(qn('w:val'), '2')
        rpr.append(sz)
        para._p.get_or_add_pPr().append(rpr)

    def build(self):
        self._has_switched_body_section = False
        self.cover()
        self.review_form('PHIẾU NHẬN XÉT CỦA GIẢNG VIÊN HƯỚNG DẪN', 'Giảng viên hướng dẫn', is_first=True)
        self.review_form('PHIẾU NHẬN XÉT CỦA GIẢNG VIÊN PHẢN BIỆN', 'Giảng viên phản biện', is_first=False)
        self.page_break()
        self.render_file(os.path.join(ROOT, 'content', '00_front.md'))
        self.toc('MỤC LỤC', 'TOC \\o "1-3" \\h \\z \\u')
        self.toc('DANH MỤC HÌNH', 'TOC \\h \\z \\t "FigureCaption,1"', style='h1')
        self.toc('DANH MỤC BẢNG', 'TOC \\h \\z \\t "TableCaption,1"', style='h1')
        self.render_file(os.path.join(ROOT, 'content', '00_abbrev.md'))

        # Kết thúc phần đầu (số trang La Mã i, ii, iii...), bắt đầu Chương 1 (số Ả-rập 1, 2, 3...)
        self.section_break(self.sect_front)
        self.is_landscape = False
        self._has_switched_body_section = True  # Chương 1 đã nằm trong section mới bắt đầu từ 1

        # Cấu hình sectPr cuối cùng của body bắt đầu từ trang 1 (trường hợp không có chuyển hướng trang)
        # Nếu giữa chừng có chuyển Landscape -> Portrait thì sectPr đầu tiên của body sẽ giữ start=1, các sectPr sau tiếp nối.
        self._body_sect_count = 0

        for fn in sorted(os.listdir(os.path.join(ROOT, 'content'))):
            if re.match(r'^[1-9]\d_.*\.md$', fn):
                self.render_file(os.path.join(ROOT, 'content', fn))

        # Đảm bảo kết thúc tài liệu ở hướng dọc A4 Portrait
        if self.is_landscape:
            self.set_orientation(False)

        # Đồng bộ hóa các section của phần Nội dung chính: section đầu tiên sau sect_front có start=1, các section tiếp theo không reset số trang!
        all_sectprs = self.body.findall('.//' + qn('w:sectPr'))
        # all_sectprs[0] = sect_cover, all_sectprs[1] = sect_front, all_sectprs[2:] = body sections
        for idx, sp in enumerate(all_sectprs[2:]):
            pgNum = sp.find(qn('w:pgNumType'))
            if pgNum is None:
                pgNum = OxmlElement('w:pgNumType')
                sp.append(pgNum)
            pgNum.set(qn('w:fmt'), 'decimal')
            if idx == 0:
                pgNum.set(qn('w:start'), '1')
            elif qn('w:start') in pgNum.attrib:
                del pgNum.attrib[qn('w:start')]

        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        self.d.core_properties.title = 'Báo cáo Tiểu luận chuyên ngành – Hệ thống CAT–Rasch'
        self.d.core_properties.author = 'Huỳnh Hoài Phương, Phạm Trần Thiên Đăng'
        self.d.save(OUT)
        print('Saved', OUT, self.counts)


if __name__ == '__main__':
    Builder().build()
