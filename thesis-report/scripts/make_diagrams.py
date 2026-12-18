# -*- coding: utf-8 -*-
"""Vẽ các sơ đồ khối (quy trình to-be, ngữ cảnh, ERD rút gọn, pipeline CI/CD) bằng matplotlib.
Nội dung lấy từ SRS v3.0 Mục 9b và schema.prisma tại backend@44bd3d3; không có số liệu đo.
Đã tinh chỉnh nhãn có hộp nền trắng (bbox) và đường dẫn mũi tên không chồng đè lên cạnh/khung."""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

plt.rcParams['font.family'] = 'Times New Roman'
OUT = os.path.join(os.path.dirname(__file__), '..', 'assets', 'fig')
os.makedirs(OUT, exist_ok=True)
BLUE, LIGHT, GREY = '#1f4e79', '#deebf7', '#f5f7fa'
LABEL_BBOX = dict(boxstyle='round,pad=0.14', fc='white', ec='none', alpha=0.92)


def box(ax, x, y, w, h, text, fc=LIGHT, fs=9.2, bold=False, shape='round'):
    st = 'round,pad=0.02,rounding_size=0.10' if shape == 'round' else 'square,pad=0.02'
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle=st, fc=fc, ec=BLUE, lw=1.05, zorder=3))
    ax.text(x, y, text, ha='center', va='center', fontsize=fs,
            weight='bold' if bold else 'normal', color='#111111', zorder=4)


def diamond(ax, x, y, w, h, text, fs=8.8):
    ax.add_patch(plt.Polygon([(x, y + h / 2), (x + w / 2, y), (x, y - h / 2), (x - w / 2, y)],
                             fc='#fff2cc', ec=BLUE, lw=1.05, zorder=3))
    ax.text(x, y, text, ha='center', va='center', fontsize=fs, color='#111111', zorder=4)


def arrow(ax, p, q, text='', fs=8.3, rad=0.0, style='-|>', ls='-', lx=None, ly=None, color='#2b2b2b'):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=11.5, color=color, lw=1.0,
                                 connectionstyle=f'arc3,rad={rad}', linestyle=ls, zorder=2))
    if text:
        tx = lx if lx is not None else (p[0] + q[0]) / 2
        ty = ly if ly is not None else (p[1] + q[1]) / 2
        ax.text(tx, ty, text, ha='center', va='center', fontsize=fs,
                style='italic', color='#1f3864', bbox=LABEL_BBOX, zorder=5)


def lanes(ax, names, W, H):
    n = len(names)
    lh = H / n
    for i, nm in enumerate(names):
        y0 = H - (i + 1) * lh
        ax.add_patch(plt.Rectangle((0, y0), W, lh, fc='white' if i % 2 else GREY, ec='#a6a6a6', lw=0.8, zorder=1))
        ax.add_patch(plt.Rectangle((0, y0), 1.15, lh, fc='#d9e2f3', ec='#8ea9db', lw=0.8, zorder=1))
        ax.text(0.58, y0 + lh / 2, nm, rotation=90, ha='center', va='center', fontsize=9.8, weight='bold', color='#1f3864', zorder=2)
    return lh


def fig_exam_process():
    W, H = 20.2, 9.8
    fig, ax = plt.subplots(figsize=(10.6, 5.15))
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis('off')
    lh = lanes(ax, ['Admin', 'Sinh viên', 'Hệ thống', 'Giảng viên'], W, H)
    yA, yS, yC, yG = [H - (i + 0.5) * lh for i in range(4)]
    bw, bh = 2.45, 1.22

    box(ax, 2.65, yA, bw, bh, 'Tạo kỳ thi\n(DRAFT)')
    box(ax, 5.55, yA, bw, bh, 'Import danh sách\nthi (lưới tạm)')
    box(ax, 8.45, yA, bw, bh, 'Công bố kỳ\n(SCHEDULED)')
    arrow(ax, (3.88, yA), (4.32, yA))
    arrow(ax, (6.78, yA), (7.22, yA))

    box(ax, 8.45, yS, bw, bh, 'Đăng nhập, chọn\nkỳ đang mở (OPEN)', fs=8.7)
    arrow(ax, (8.45, yA - bh / 2), (8.45, yS + bh / 2), 'đến giờ mở (opensAt)', lx=8.45, ly=(yA + yS) / 2)

    box(ax, 11.25, yS, bw, bh, 'Bắt đầu phiên\n(BR-10)')
    arrow(ax, (9.68, yS), (10.02, yS))

    box(ax, 14.05, yS, bw, bh, 'Trả lời câu hỏi')
    box(ax, 11.25, yC, 2.75, bh, 'Chọn câu kế tiếp\n(luân phiên kỹ năng, ngẫu\nnhiên 1 trong Top-5 gần θ)', fs=8.0)
    arrow(ax, (11.25, yS - bh / 2), (11.25, yC + bh / 2))
    arrow(ax, (12.62, yC + 0.25), (13.45, yS - bh / 2), 'hiện câu hỏi', lx=12.95, ly=(yS + yC) / 2 + 0.08)

    box(ax, 14.05, yC, bw, bh, 'Cập nhật θ, SE\n(EAP 41 điểm)', fs=8.8)
    arrow(ax, (14.05, yS - bh / 2), (14.05, yC + bh / 2))

    diamond(ax, 16.55, yC, 2.25, 1.55, 'Thỏa điều\nkiện dừng?')
    arrow(ax, (15.28, yC), (15.42, yC))
    arrow(ax, (16.55, yC - 0.78), (11.25, yC - bh / 2 - 0.04), 'Chưa dừng', rad=-0.26, lx=13.9, ly=yC - 1.36)

    box(ax, 18.85, yC, 2.15, bh, 'Lưu hồ sơ\nLanguageProfile', fs=8.6)
    arrow(ax, (17.68, yC), (17.78, yC))
    ax.text(17.72, yC + 0.28, 'Đạt', fontsize=8.3, style='italic', ha='center', color='#1f3864', bbox=LABEL_BBOX, zorder=5)

    box(ax, 18.85, yS, 2.15, bh, 'Xem CEFR,\nhồ sơ, lời giải', fs=8.6)
    arrow(ax, (18.85, yC + bh / 2), (18.85, yS - bh / 2))

    box(ax, 18.85, yG, 2.15, bh, 'Xem báo cáo,\nxuất CSV', fs=8.6)
    arrow(ax, (18.85, yC - bh / 2), (18.85, yG + bh / 2))

    fig.tight_layout(pad=0.15)
    fig.savefig(os.path.join(OUT, 'h3_1_exam_process.png'), dpi=240, bbox_inches='tight', pad_inches=0.05)
    plt.close(fig)


def fig_item_process():
    W, H = 23.8, 10.2
    fig, ax = plt.subplots(figsize=(12.2, 5.25))
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis('off')
    lh = lanes(ax, ['Admin', 'Hệ thống + AI', 'GV vai A', 'GV vai B'], W, H)
    yA, yS, yGA, yGB = [H - (i + 0.5) * lh for i in range(4)]
    bh = 1.2
    RED = '#fbe5d6'

    # Hai cách tạo lô
    box(ax, 2.55, yA, 2.3, bh, 'Tạo lô AI\n(kỹ năng, CEFR,\nsố câu)', fs=8.5)
    box(ax, 5.0, yA, 2.3, bh, 'Import tệp .xlsx\n(lưới tạm,\nbấm Lưu)', fs=8.5)
    box(ax, 2.55, yS, 2.3, bh, 'Sinh câu + lời giải\n(Gemini, few-shot)', fs=8.5)
    arrow(ax, (2.55, yA - bh / 2), (2.55, yS + bh / 2))
    box(ax, 6.4, yS, 2.7, bh, 'Kiểm định C1 (lô AI)\nhoặc C2 (lô import):\nluật cứng, T1–T3, G5', fs=8.1)
    arrow(ax, (3.7, yS), (5.05, yS), 'lô AI', lx=4.38, ly=yS + 0.3)
    arrow(ax, (5.0, yA - bh / 2), (5.6, yS + bh / 2), 'lô import', lx=5.55, ly=(yA + yS) / 2 - 0.05)

    box(ax, 7.75, yA, 1.95, 1.0, 'AI_REJECTED', fc=RED, fs=8.5, bold=True)
    arrow(ax, (7.45, yS + bh / 2), (7.7, yA - 0.5), 'lỗi cứng', ls='--', lx=7.95, ly=(yA + yS) / 2 + 0.1)

    box(ax, 10.85, yA, 2.65, bh, 'Giao từng câu cho\nGV A; 1 GV B chung', fs=8.5)
    arrow(ax, (7.75, yS + 0.05), (9.55, yA - bh / 2), 'qua → DRAFT', lx=9.0, ly=(yA + yS) / 2 - 0.25)

    box(ax, 10.85, yGA, 2.5, bh, 'Sửa (khi DRAFT),\nDuyệt / Từ chối', fs=8.6)
    arrow(ax, (10.85, yA - bh / 2), (10.85, yGA + bh / 2), 'email + Hộp việc', lx=10.85, ly=yS)

    box(ax, 13.75, yGA, 2.3, 1.0, 'FIRST_APPROVED', fs=8.4, bold=True)
    arrow(ax, (12.1, yGA), (12.6, yGA), 'Duyệt', lx=12.35, ly=yGA + 0.5, fs=7.8)

    box(ax, 10.85, yGB, 2.0, 1.0, 'REJECTED', fc=RED, fs=8.5, bold=True)
    arrow(ax, (10.85, yGA - bh / 2), (10.85, yGB + 0.5), 'Từ chối (lý do)', ls='--', lx=10.85, ly=(yGA + yGB) / 2)

    box(ax, 13.75, yGB, 2.45, bh, 'Xác nhận / Loại bỏ\n(chỉ đọc)', fs=8.6)
    arrow(ax, (13.75, yGA - 0.5), (13.75, yGB + bh / 2))
    arrow(ax, (12.52, yGB), (11.85, yGB), 'Loại bỏ (lý do)', ls='--', lx=12.2, ly=yGB - 0.82, fs=7.8)

    box(ax, 16.65, yGB, 2.5, 1.0, 'SECOND_APPROVED', fs=8.4, bold=True)
    arrow(ax, (14.98, yGB), (15.4, yGB), 'Xác nhận', lx=15.2, ly=yGB + 0.82, fs=7.8)

    box(ax, 16.65, yS, 2.3, bh, 'Kiểm tra C3\n(theo delta)', fs=8.6)
    arrow(ax, (16.65, yGB + 0.5), (16.65, yS - bh / 2), 'Admin bấm Kiểm tra', lx=16.65, ly=yGA, fs=7.8)

    box(ax, 19.6, yS, 1.95, 1.0, 'AI_REJECTED', fc=RED, fs=8.5, bold=True)
    arrow(ax, (17.8, yS - 0.2), (18.62, yS - 0.2), 'lỗi cứng', ls='--', lx=18.2, ly=yS - 0.55, fs=7.8)

    box(ax, 19.6, yA, 2.45, bh, 'Xử lý cờ mềm:\nImport hoặc Loại', fs=8.5)
    arrow(ax, (17.5, yS + bh / 2), (18.6, yA - bh / 2), 'qua / lỗi mềm', lx=17.75, ly=(yA + yS) / 2 + 0.15, fs=7.8)

    box(ax, 22.6, yA, 1.95, 1.0, 'REJECTED', fc=RED, fs=8.5, bold=True)
    arrow(ax, (20.83, yA), (21.62, yA), 'Loại', ls='--', lx=21.22, ly=yA + 0.36, fs=7.8)

    box(ax, 22.55, yS, 2.4, 1.25, 'FINAL_APPROVED\n(đưa vào CAT)', fc='#e2f0d9', fs=7.9, bold=True)
    arrow(ax, (20.6, yA - bh / 2), (22.2, yS + 0.63), 'Import', lx=21.55, ly=(yA + yS) / 2 - 0.1, fs=7.8)

    fig.tight_layout(pad=0.15)
    fig.savefig(os.path.join(OUT, 'h3_2_item_process.png'), dpi=240, bbox_inches='tight', pad_inches=0.05)
    plt.close(fig)


def note(ax, x, y, w, h, text, fs=7.9):
    """Ô ghi chú điểm đau của quy trình hiện tại (số liệu từ khảo sát Mục 1.3)."""
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle='round,pad=0.02,rounding_size=0.08',
                                fc='#fff5f5', ec='#c00000', lw=0.9, ls='--', zorder=3))
    ax.text(x, y, text, ha='center', va='center', fontsize=fs, style='italic', color='#9c0006', zorder=4)


def fig_exam_asis():
    W, H = 20.2, 7.9
    fig, ax = plt.subplots(figsize=(10.6, 4.15))
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis('off')
    lh = lanes(ax, ['Bộ môn /\nGiảng viên', 'Phòng đào tạo', 'Sinh viên'], W, H)
    yG, yP, yS = [H - (i + 0.5) * lh for i in range(3)]
    bw, bh = 2.5, 1.2

    box(ax, 2.65, yG, bw, bh, 'Soạn đề cố định\n40–50 câu')
    box(ax, 5.6, yP, bw, bh, 'Lập danh sách,\nxếp ca thi')
    arrow(ax, (3.9, yG - 0.3), (4.6, yP + bh / 2))
    box(ax, 8.55, yP, bw, bh, 'Tổ chức ca thi\n(giấy hoặc phần mềm)', fs=8.6)
    arrow(ax, (6.85, yP), (7.3, yP))
    box(ax, 11.0, yS, bw, bh, 'Làm toàn bộ đề\n(cùng một bộ đề)', fs=8.8)
    arrow(ax, (9.3, yP - bh / 2), (10.0, yS + bh / 2))
    box(ax, 12.6, yG, bw, bh, 'Chấm, tổng hợp\nđiểm thô')
    arrow(ax, (11.6, yS + bh / 2), (12.3, yG - bh / 2))
    box(ax, 15.5, yP, bw, bh, 'Xếp lớp theo\nngưỡng điểm, công bố', fs=8.6)
    arrow(ax, (13.85, yG - 0.3), (14.6, yP + bh / 2))
    box(ax, 18.4, yS, 2.6, bh, 'Nhận điểm tổng\n(không CEFR,\nkhông lời giải)', fs=8.6)
    arrow(ax, (16.75, yP - 0.3), (17.4, yS + bh / 2), 'sau ≥ 1 ngày', lx=17.55, ly=(yP + yS) / 2 + 0.1, fs=7.9)

    note(ax, 4.1, yS, 3.3, 1.0, '70% bài thi > 30 câu;\n48% > 45 phút')
    note(ax, 6.3, yG, 3.3, 1.0, '87% đề cố định hoặc\ncùng độ khó')
    note(ax, 7.75, yS, 2.9, 1.0, '57% nghi đề bị\nbiết trước')
    note(ax, 14.85, yS, 3.4, 1.0, '61% chờ ≥ 1 ngày;\n61% chỉ có điểm tổng')

    fig.tight_layout(pad=0.15)
    fig.savefig(os.path.join(OUT, 'h3_0_exam_asis.png'), dpi=240, bbox_inches='tight', pad_inches=0.05)
    plt.close(fig)


def fig_item_asis():
    W, H = 20.2, 5.6
    fig, ax = plt.subplots(figsize=(10.6, 2.95))
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis('off')
    lh = lanes(ax, ['Giảng viên', 'Bộ môn'], W, H)
    yG, yB = [H - (i + 0.5) * lh for i in range(2)]
    bw, bh = 2.6, 1.2

    box(ax, 2.75, yG, bw, bh, 'Soạn câu hỏi\nthủ công')
    box(ax, 5.9, yB, bw, bh, 'Rà soát thủ công\n(không lưu vết)', fs=8.8)
    arrow(ax, (3.6, yG - bh / 2), (5.0, yB + bh / 2))
    diamond(ax, 9.0, yB, 2.0, 1.5, 'Đạt?')
    arrow(ax, (7.2, yB), (8.0, yB))
    box(ax, 9.0, yG, bw, bh, 'Sửa theo góp ý')
    arrow(ax, (9.0, yB + 0.75), (9.0, yG - bh / 2), 'Chưa đạt', lx=9.0, ly=(yG + yB) / 2 + 0.05, fs=7.9)
    arrow(ax, (7.7, yG), (5.9, yB + bh / 2), rad=0.25)
    box(ax, 12.4, yB, 2.9, bh, 'Chốt đề cố định\n(không có độ khó đo\nlường, không lời giải)', fs=8.4)
    arrow(ax, (10.0, yB), (10.95, yB), 'Đạt', lx=10.45, ly=yB + 0.33, fs=7.9)
    box(ax, 15.9, yB, 2.7, bh, 'Dùng lại cho\nnhiều ca, nhiều kỳ', fs=8.8)
    arrow(ax, (13.85, yB), (14.55, yB))
    note(ax, 15.2, yG, 5.6, 1.05, 'Không có kiểm định tự động, không nhật ký\nduyệt; cùng bộ đề qua nhiều ca dễ lộ đề', fs=8.0)

    fig.tight_layout(pad=0.15)
    fig.savefig(os.path.join(OUT, 'h3_0_item_asis.png'), dpi=240, bbox_inches='tight', pad_inches=0.05)
    plt.close(fig)


def fig_context():
    fig, ax = plt.subplots(figsize=(10.8, 5.8))
    ax.set_xlim(0, 21.6)
    ax.set_ylim(0, 11.6)
    ax.axis('off')

    # Central system
    box(ax, 10.8, 5.8, 5.0, 3.0, 'HỆ THỐNG\nADAPTIVE PLACEMENT TEST\n(CAT–Rasch 1PL)', fc='#bdd7ee', fs=11, bold=True)

    # Left side actors (x=1.85) -> generous horizontal gap so middle labels never touch boxes
    left_actors = [
        ('Sinh viên', 9.7, 'Làm bài thi, xem kết quả, lời giải', 'Câu hỏi thích ứng, hồ sơ CEFR'),
        ('Giảng viên', 5.8, 'Duyệt vòng 1 (GV A) / xác nhận vòng 2 (GV B)', 'Báo cáo thống kê, xuất CSV, Hộp việc'),
        ('Admin', 1.9, 'Quản lý kỳ thi, tài khoản, lô câu hỏi, import cuối', 'Tổng quan hệ thống, kết quả kiểm định lô'),
    ]
    for name, y, tin, tout in left_actors:
        box(ax, 1.85, y, 2.9, 1.15, name, fc='white', fs=10, bold=True, shape='square')
        ty = 5.8 + (y - 5.8) * 0.28
        p_in_s, p_in_e = (3.32, y + 0.22), (8.28, ty + 0.24)
        p_out_s, p_out_e = (8.28, ty - 0.24), (3.32, y - 0.22)
        arrow(ax, p_in_s, p_in_e, tin, fs=7.8,
              lx=(p_in_s[0] + p_in_e[0]) / 2, ly=(p_in_s[1] + p_in_e[1]) / 2 + 0.34, color='#1f4e79')
        arrow(ax, p_out_s, p_out_e, tout, fs=7.8,
              lx=(p_out_s[0] + p_out_e[0]) / 2, ly=(p_out_s[1] + p_out_e[1]) / 2 - 0.34, color='#7f3f00')

    # Right side external systems (x=19.75) — đồng bộ phạm vi Tiểu luận (không vẽ EduZ LMS)
    right_actors = [
        ('Gemini API', 9.7, 'Câu hỏi sinh, lời giải, vector nhúng', 'Prompt few-shot & văn bản cần nhúng'),
        ('Groq API', 5.8, 'Đáp án tự giải độc lập (G5)', 'Câu hỏi không kèm đáp án gốc'),
        ('SMTP (Brevo)', 1.9, '', 'Mật khẩu tạm, mã OTP, nhắc hạn duyệt'),
    ]
    for name, y, tin, tout in right_actors:
        box(ax, 19.75, y, 3.0, 1.1, name, fc='white', fs=9.8, bold=True, shape='square')
        ty = 5.8 + (y - 5.8) * 0.30
        if tin:
            # External -> System (response/input)
            p1, p2 = (18.23, y + 0.18), (13.32, ty + 0.20)
            arrow(ax, p1, p2, tin, fs=7.8,
                  lx=(p1[0] + p2[0]) / 2, ly=(p1[1] + p2[1]) / 2 + 0.32, color='#1f4e79')
            # System -> External (request/output)
            q1, q2 = (13.32, ty - 0.20), (18.23, y - 0.18)
            arrow(ax, q1, q2, tout, fs=7.8,
                  lx=(q1[0] + q2[0]) / 2, ly=(q1[1] + q2[1]) / 2 - 0.32, color='#7f3f00')
        else:
            q1, q2 = (13.32, ty - 0.10), (18.23, y)
            arrow(ax, q1, q2, tout, fs=7.8,
                  lx=(q1[0] + q2[0]) / 2, ly=(q1[1] + q2[1]) / 2 - 0.34, color='#7f3f00')

    fig.tight_layout(pad=0.15)
    fig.savefig(os.path.join(OUT, 'h4_1_context.png'), dpi=240, bbox_inches='tight', pad_inches=0.05)
    plt.close(fig)


def fig_erd():
    # Orthogonal / non-crossing clean ERD layout
    T = {
        'users': (2.5, 8.8, ['id (PK)', 'email (UQ)', 'role, is_active', 'must_change_password']),
        'student_profiles /\nteacher_profiles': (2.5, 5.2, ['user_id (PK, FK)', 'student_code / teacher_code (UQ)']),
        'exam_rounds': (7.4, 8.8, ['id (PK)', 'status', 'opens_at, closes_at', 'duration_minutes']),
        'exam_round_participants /\nroster_import_events': (7.4, 5.2, ['round_id, student_id (PK)', 'operation_id (UQ)']),
        'test_sessions': (12.3, 8.8, ['id (PK)', 'student_id, exam_round_id (FK)', 'status, stopping_reason', 'theta_final, se_final, expires_at']),
        'session_responses': (12.3, 5.2, ['session_id, item_id (UQ)', 'is_correct', 'theta_after, se_after']),
        'language_profiles': (12.3, 1.6, ['test_session_id (UQ, FK)', 'theta, standard_error, cefr_level', 'skill_profiles, error_patterns (JSON)']),
        'item_batches /\nitem_batch_jobs': (17.2, 8.8, ['id (PK), source, status', 'confirmer_id (FK users)', 'ai_call_count, ai_call_limit']),
        'items': (17.2, 5.0, ['id (PK), batch_id (FK)', 'skill, cefr_target, irt_b', 'status, content_hash', 'reviewer_id (FK users)']),
        'explanations /\nitem_embeddings': (17.2, 1.5, ['item_id (UQ, FK)', 'content / vector']),
        'item_check_results /\nitem_review_events': (7.4, 1.6, ['item_id (FK), batch_id (FK)', 'checkpoint, level / action']),
    }
    fig, ax = plt.subplots(figsize=(10.8, 6.3))
    ax.set_xlim(0.1, 19.6)
    ax.set_ylim(-0.2, 10.6)
    ax.axis('off')

    boxes_geom = {}
    for name, (x, y, cols) in T.items():
        header_lines = name.count('\n') + 1
        hh = 0.46 if header_lines == 1 else 0.72
        h = hh + 0.39 * len(cols) + 0.14
        w = 4.25
        boxes_geom[name] = (x, y, w, h)
        ax.add_patch(plt.Rectangle((x - w / 2, y - h / 2), w, h, fc='white', ec=BLUE, lw=1.05, zorder=3))
        ax.add_patch(plt.Rectangle((x - w / 2, y + h / 2 - hh), w, hh, fc='#bdd7ee', ec=BLUE, lw=1.05, zorder=3))
        ax.text(x, y + h / 2 - hh / 2, name, ha='center', va='center', fontsize=8.3, weight='bold', color='#111111', zorder=4)
        for k, c in enumerate(cols):
            ax.text(x - w / 2 + 0.14, y + h / 2 - hh - 0.23 - 0.38 * k, c, fontsize=7.6, va='center', color='#222222', zorder=4)

    def edge(n1, side1, n2, side2, lab, rad=0.0, lx=None, ly=None, off1=(0, 0), off2=(0, 0)):
        x1, y1, w1, h1 = boxes_geom[n1]
        x2, y2, w2, h2 = boxes_geom[n2]
        pts = {
            'R': lambda x, y, w, h: (x + w / 2, y),
            'L': lambda x, y, w, h: (x - w / 2, y),
            'T': lambda x, y, w, h: (x, y + h / 2),
            'B': lambda x, y, w, h: (x, y - h / 2),
        }
        b1 = pts[side1](x1, y1, w1, h1)
        b2 = pts[side2](x2, y2, w2, h2)
        p1 = (b1[0] + off1[0], b1[1] + off1[1])
        p2 = (b2[0] + off2[0], b2[1] + off2[1])
        ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle='-', color='#444444', lw=1.0,
                                     connectionstyle=f'arc3,rad={rad}', zorder=2))
        tx = lx if lx is not None else (p1[0] + p2[0]) / 2
        ty = ly if ly is not None else (p1[1] + p2[1]) / 2
        ax.text(tx, ty, lab, fontsize=7.6, ha='center', va='center', style='italic',
                color='#1f3864', bbox=LABEL_BBOX, zorder=5)

    # Orthogonal polyline helper so no line ever touches an unrelated box!
    def poly(pts, lab, lx, ly):
        xs, ys = zip(*pts)
        ax.plot(xs, ys, color='#444444', lw=1.0, zorder=2)
        ax.text(lx, ly, lab, fontsize=7.6, ha='center', va='center', style='italic',
                color='#1f3864', bbox=LABEL_BBOX, zorder=5)

    edge('users', 'B', 'student_profiles /\nteacher_profiles', 'T', '1 – 0..1')
    edge('users', 'R', 'exam_rounds', 'L', '1 – N')
    edge('exam_rounds', 'B', 'exam_round_participants /\nroster_import_events', 'T', '1 – N')
    # users -> exam_round_participants via corridor x=4.95
    poly([(4.63, 8.15), (4.95, 8.15), (4.95, 5.45), (5.27, 5.45)], '1 – N', 4.95, 6.80)
    edge('exam_rounds', 'R', 'test_sessions', 'L', '1 – N')
    edge('test_sessions', 'B', 'session_responses', 'T', '1 – N')
    # test_sessions -> language_profiles via corridor x=9.85
    poly([(10.17, 8.15), (9.85, 8.15), (9.85, 1.85), (10.17, 1.85)], '1 – 0..1', 9.85, 5.00)
    edge('session_responses', 'R', 'items', 'L', 'N – 1')
    edge('item_batches /\nitem_batch_jobs', 'B', 'items', 'T', '1 – N')
    edge('items', 'B', 'explanations /\nitem_embeddings', 'T', '1 – 0..1')
    # items -> item_check_results via corridor x=14.75 and y=3.35
    poly([(15.07, 4.30), (14.75, 4.30), (14.75, 3.35), (8.60, 3.35), (8.60, 2.38)], '1 – N', 11.80, 3.35)

    fig.tight_layout(pad=0.15)
    fig.savefig(os.path.join(OUT, 'h4_3_erd.png'), dpi=240, bbox_inches='tight', pad_inches=0.05)
    plt.close(fig)


def fig_pipeline():
    fig, ax = plt.subplots(figsize=(10.6, 3.6))
    ax.set_xlim(0.0, 21.0)
    ax.set_ylim(0.0, 6.9)
    ax.axis('off')

    box(ax, 1.65, 5.6, 2.65, 1.3, 'PR / push\nvào develop', fc='white', bold=True)
    box(ax, 1.65, 2.3, 2.65, 1.35, 'devkit-checks\nnhánh, commit,\nchecklist, gitleaks', fc='#fff2cc', fs=8.5)
    box(ax, 5.75, 5.6, 3.55, 1.9, 'build-test\nlint · jscpd · tsc · format\nunit + coverage · E2E\nbuild · OpenAPI', fs=8.5)
    box(ax, 5.75, 2.3, 3.55, 1.45, 'security\ngitleaks · npm audit\nreview phụ thuộc', fs=8.5)
    box(ax, 5.75, 0.65, 3.55, 0.8, 'codeql (workflow riêng)', fc='#fff2cc', fs=8.5)
    box(ax, 10.35, 3.95, 2.85, 1.6, 'package\nDocker image\n→ GHCR (sha-xxx)', fs=8.5)
    box(ax, 14.55, 5.6, 3.25, 1.6, 'deploy-staging\n(chạy tay trên develop)\nSSH → deploy.sh', fs=8.5)
    box(ax, 14.55, 2.3, 3.25, 1.6, 'deploy-production\n(push main)\nchưa dùng ở TL', fc=GREY, fs=8.5)
    box(ax, 19.05, 5.6, 3.4, 1.9, 'VPS Staging\npull · migrate ·\nchờ healthy ·\ntự quay về image cũ', fc='#e2f0d9', fs=8.5)
    box(ax, 19.05, 2.3, 3.05, 1.3, 'rollback.yml\n(chạy tay, chọn image)', fc='#fbe5d6', fs=8.5)

    arrow(ax, (2.98, 5.6), (3.97, 5.6))
    arrow(ax, (2.98, 5.25), (3.97, 2.6))
    arrow(ax, (1.65, 4.95), (1.65, 2.98))
    arrow(ax, (7.53, 5.15), (8.92, 4.25), 'cả hai đạt', lx=8.35, ly=4.95)
    arrow(ax, (7.53, 2.65), (8.92, 3.65))
    arrow(ax, (11.78, 4.35), (12.92, 5.4))
    arrow(ax, (11.78, 3.55), (12.92, 2.5))
    arrow(ax, (16.18, 5.6), (17.35, 5.6))
    arrow(ax, (19.05, 2.96), (19.05, 4.65), ls='--')

    fig.tight_layout(pad=0.15)
    fig.savefig(os.path.join(OUT, 'h7_1_pipeline.png'), dpi=240, bbox_inches='tight', pad_inches=0.05)
    plt.close(fig)


if __name__ == '__main__':
    fig_exam_process()
    fig_item_process()
    fig_context()
    fig_erd()
    fig_pipeline()
    fig_exam_asis()
    fig_item_asis()
    print('Regenerated 7 diagrams successfully.')
