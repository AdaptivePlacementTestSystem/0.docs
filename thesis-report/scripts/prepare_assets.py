# -*- coding: utf-8 -*-
"""Chuẩn bị và cắt gọn các ảnh giao diện / biểu đồ minh chứng từ testing/evidence/
để chèn vào Chương 5 và Chương 6 với bố cục đồng bộ, không bị bể thanh bên cố định (sticky sidebar)
và không bị lặp tiêu đề trong biểu đồ."""
import os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOCS = os.path.dirname(ROOT)
UI_OUT = os.path.join(ROOT, 'assets', 'ui')
FIG_OUT = os.path.join(ROOT, 'assets', 'fig')
os.makedirs(UI_OUT, exist_ok=True)
os.makedirs(FIG_OUT, exist_ok=True)


def save_framed(im, out_path):
    """Thêm viền xám mảnh 1px quanh ảnh giao diện nền trắng để tách biệt rõ với trang giấy A4."""
    im = im.convert('RGB')
    draw = ImageDraw.Draw(im)
    w, h = im.size
    draw.rectangle([0, 0, w - 1, h - 1], outline=(210, 216, 224), width=2)
    im.save(out_path, optimize=True)


def build_ui_assets():
    ev_final = os.path.join(DOCS, 'testing', 'evidence', '20261212-final-acceptance')
    ev_verify = os.path.join(DOCS, 'testing', 'evidence', '20261212-staging-verify')
    ev_shots = os.path.join(DOCS, 'testing', 'evidence', 'screenshots')

    # 1. h5_take.png: Màn hình làm bài thi thích ứng (giữ nguyên trang thi tập trung)
    p_take = os.path.join(ev_shots, 'staging-exam-take-20261211.png')
    if os.path.exists(p_take):
        with Image.open(p_take) as im:
            save_framed(im, os.path.join(UI_OUT, 'h5_take.png'))

    # 2. h5_result.png: Màn hình kết quả xếp lớp theo CEFR (dùng ảnh C2 hoặc DEF_024 đầy đủ, không dính thanh cuộn trình duyệt, cắt gọn phần đầu-giữa cân đối)
    p_res = os.path.join(ev_verify, 'DEF_024_S05_result.png')
    if os.path.exists(p_res):
        with Image.open(p_res) as im:
            w, h = im.size
            # Cắt bỏ khoảng trắng rìa hai bên quá rộng và lấy trọn từ header đến hết khối Kỹ năng & Chủ đề cần cải thiện
            crop_box = (int(w * 0.08), 0, int(w * 0.92), min(h, int(h * 0.77)))
            save_framed(im.crop(crop_box), os.path.join(UI_OUT, 'h5_result.png'))

    # 3. h5_gva.png / h5_gvb.png: Dùng C2_GV_B_confirm_view.png (viewport 1920x1600 sạch 100%, không bị dính thanh topbar/sidebar cố định giữa trang)
    p_gvb = os.path.join(ev_final, 'C2_GV_B_confirm_view.png')
    if os.path.exists(p_gvb):
        with Image.open(p_gvb) as im:
            w, h = im.size
            save_framed(im.crop((0, 0, w, min(h, 1520))), os.path.join(UI_OUT, 'h5_gva.png'))

    # 4. h5_admin_batch.png: Trang chi tiết lô câu hỏi của Admin sau kiểm tra cuối
    p_adm = os.path.join(ev_final, 'C2_admin_final_check_result.png')
    if os.path.exists(p_adm):
        with Image.open(p_adm) as im:
            w, h = im.size
            # Lấy phần đầu + 4 câu đầu tiên (tỉ lệ ~16:10 đồng bộ với báo cáo thống kê)
            save_framed(im.crop((0, 0, w, min(h, 1140))), os.path.join(UI_OUT, 'h5_admin_batch.png'))

    # 5. h5_report.png: Báo cáo thống kê kết quả thi của giảng viên
    p_rep = os.path.join(ev_final, 'TCH_023_step3_reports_all_rounds.png')
    if not os.path.exists(p_rep):
        p_rep = os.path.join(UI_OUT, 'h5_report.png')
    if os.path.exists(p_rep):
        with Image.open(p_rep) as im:
            w, h = im.size
            save_framed(im.crop((0, 0, w, min(h, 1130))), os.path.join(UI_OUT, 'h5_report.png'))

    # 6. h6_1_def026.png: Cắt bỏ dòng suptitle kỹ thuật phía trên cùng của DEF_026_theta_se_trajectory.png để không lặp với FigureCaption chuẩn bên dưới
    p_def26 = os.path.join(ev_final, 'DEF_026_theta_se_trajectory.png')
    if os.path.exists(p_def26):
        with Image.open(p_def26) as im:
            w, h = im.size
            # Bỏ 10% phía trên chứa dòng chữ 'DEF-026 — Staging BE@44bd3d3...'
            im.crop((0, int(h * 0.095), w, h)).save(os.path.join(FIG_OUT, 'h6_1_def026.png'), optimize=True)


if __name__ == '__main__':
    build_ui_assets()
    print('Prepared clean UI and trajectory assets.')
