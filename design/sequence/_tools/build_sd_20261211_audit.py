"""Cap nhat SD_09, SD_12 theo audit 11/12/2026 (D-01, D-02, D-03).

Dung:  python _tools/build_sd_20261211_audit.py   (sau do: python _tools/render_sd.py SD_09*.xml SD_12*.xml)
Nhan chi dung ASCII (file XMI ma hoa windows-1252), giu dinh danh UML tieng Anh.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build_sd_20261211 import SD  # noqa: E402


def sd12() -> None:
    d = SD('SD_12')
    SVC = d.p('ItemBatchService')
    d.set('T1-T2 so voi ngan hang hien tai va cac cau cung lo',
          'T1 tinh lai hash tu noi dung HIEN TAI (khong dung hash cu, khong tu trung chinh minh) + T2 so voi '
          'ngan hang hien tai va cac cau cung lo (D-02)')
    d.set('Tra ve cau trung (cung: >= nguong cao; mem: giua hai nguong)',
          'Tra ve cau trung (cung: T1 DUPLICATE_EXACT hoac T2 >= nguong cao; mem: giua hai nguong)()')
    d.set('T3 embed(chi cau doi hash hoac chua co embedding); so voi ngan hang hien tai',
          'T3 embed(chi cau doi hash hoac chua co embedding); so voi ngan hang hien tai; loi/thieu embedding: '
          '503 T3_UNAVAILABLE, fail-closed (D-03)')
    d.set('G5 checkAnswers chi cho cau A da sua (hash khac C1 / C2), gop nhom',
          'G5 checkAnswers chi cho cau A da sua (hash khac C1 / C2), gop nhom; thieu/loi Groq: 503, '
          'khong fallback Gemini (D-03)')
    d.after('importBatch(batchId)', [
        (SVC, SVC, 'D-01: trong tx Serializable dem cau DRAFT / FIRST_APPROVED cua lo; con >= 1 -> 409 Conflict, '
                   'chan tuyet doi, khong import()'),
    ])
    d.save()


def sd09() -> None:
    d = SD('SD_09')
    d.set('Goi Gemini Flash (co du phong nha cung cap)',
          'Goi Gemini Flash qua LLM Gateway (LiteLLM chi dung khi LITELLM_BASE_URL cau hinh tuong minh)')
    d.set('C1 tang 5 - G5 checkAnswers(nhom cau, khong kem dap an dung) va hoi giai thich co ung ho dap an khong',
          'C1 tang 5 - G5 checkAnswers(nhom cau, khong kem dap an dung) qua LLM Gateway toi Groq; '
          'thieu/loi Groq: 503, KHONG fallback Gemini (D-03, fail-closed)')
    d.save()


if __name__ == '__main__':
    sd12()
    sd09()
