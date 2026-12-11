"""Cap nhat SD_02 theo hau kiem audit 11/12/2026: Q4 (chuyen ky nang khi het cau), P1 (khoa chon cau),
P3 (tong Riemann deu), thu tu dieu kien dung SE > Outlier > 25 cau > het gio.

Dung:  python _tools/build_sd_20261211_q4.py   (sau do: python _tools/render_sd.py SD_02*.xml)
Nhan chi dung ASCII (file XMI ma hoa windows-1252), giu dinh danh UML tieng Anh.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build_sd_20261211 import SD  # noqa: E402


def sd02() -> None:
    d = SD('SD_02')
    TS, CAT, RD = d.p('TestSession'), d.p('CATEngine'), d.p('Redis')
    i = d.find('Tra ve skill ke tiep (round-robin co dinh)') - 1  # thong diep pickNextSkill() dau tien
    d.M[i:i] = [
        (TS, RD, 'P1: acquireNextItemLock(sessionId) - SET session:{id}:next-item-lock token PX 5000 NX'),
        (RD, TS, 'OK: giu khoa; null: request khac dang chon cau -> cho va tra cung currentItemId()'),
    ]
    d.after('Tra ve danh sach Top-5 item()', [
        (CAT, CAT, 'Q4 (11/12/2026): neu ky nang den luot het cau FINAL_APPROVED -> loc lai voi ky nang con lai; '
                   'ca hai het -> stoppingReason=ITEM_BANK_BOUNDARY, COMPLETED, sang computeResult()()'),
    ])
    d.after('Tra ve item da chon()', [
        (TS, RD, 'setState(WAITING_FOR_ANSWER, currentItemId, lastSkillPicked = ky nang thuc te); '
                 'releaseNextItemLock(sessionId, token) - Lua compare-and-del'),
    ])
    d.set('(tich phan so kieu hinh thang)',
          'EAP luoi deu 41 diem tren [-4, +4], buoc 0.2, prior N(0,1) (tong Riemann deu, moi diem cung trong so; '
          'khong MLE fallback)')
    d.set('Dung khi: SE < 0.45 (DC-46)',
          'Dung khi (theo thu tu uu tien): SE < 0.45 (DC-46) | Outlier Early Stop: >= 8 cau, theta > 1.5 hoac < -2.5 '
          'va dSE < 0.01 trong 3 cau lien tiep | du 25 cau | het han expiresAt()')
    d.save()


if __name__ == '__main__':
    sd02()
