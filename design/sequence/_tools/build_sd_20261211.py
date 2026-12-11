"""Cập nhật SD_02, SD_03, SD_04, SD_05, SD_07, SD_08, SD_09 theo checklist bàn giao 11/12/2026
(Q-01..Q-06, DC-46, C-4, DG-05, BR-27, DEF-028) — đối chiếu mã backend `develop@679d70f`.

Dùng:  python _tools/build_sd_20261211.py   (sau đó: python _tools/render_sd.py SD_02*.xml ...)
Nhãn chỉ dùng ASCII (file XMI mã hóa windows-1252), giữ định danh UML tiếng Anh.
"""
from __future__ import annotations

import glob
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from sd_build import spec_from_xml, write_sd  # noqa: E402

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')


class SD:
    def __init__(self, prefix: str):
        self.path = glob.glob(os.path.join(HERE, prefix + '_*.xml'))[0]
        self.spec = spec_from_xml(self.path)
        self.P = self.spec['participants']
        self.M = self.spec['messages']

    def p(self, name: str) -> int:
        for i, (n, _) in enumerate(self.P):
            if n == name:
                return i
        raise KeyError(name)

    def find(self, text: str) -> int:
        hits = [i for i, (_, _, t) in enumerate(self.M) if text in t]
        if len(hits) != 1:
            raise ValueError(f'{os.path.basename(self.path)}: "{text}" khop {len(hits)} thong diep')
        return hits[0]

    def set(self, text: str, label: str, a: int | None = None, b: int | None = None) -> None:
        i = self.find(text)
        oa, ob, _ = self.M[i]
        self.M[i] = (oa if a is None else a, ob if b is None else b, label)

    def after(self, text: str, msgs: list[tuple[int, int, str]]) -> None:
        i = self.find(text)
        self.M[i + 1:i + 1] = msgs

    def before(self, text: str, msgs: list[tuple[int, int, str]]) -> None:
        i = self.find(text)
        self.M[i:i] = msgs

    def drop(self, text: str) -> None:
        del self.M[self.find(text)]

    def add_participant(self, name: str, kind: str) -> int:
        self.P.append((name, kind))
        return len(self.P) - 1

    def remove_participant(self, name: str) -> None:
        k = self.p(name)
        if any(k in (a, b) for a, b, _ in self.M):
            raise ValueError(f'{name} con thong diep')
        del self.P[k]
        self.M[:] = [(a - (a > k), b - (b > k), t) for a, b, t in self.M]

    def save(self) -> None:
        write_sd(self.spec, self.path)
        print('da ghi', os.path.basename(self.path), len(self.P), 'lifeline,', len(self.M), 'thong diep')


def sd02() -> None:
    d = SD('SD_02')
    SV, UI, TS, CAT, PG, RD = d.p('Sinh vien'), d.p('Trang Lam bai thi'), d.p('TestSession'), d.p('CATEngine'), d.p('PostgreSQL'), d.p('Redis')
    # Guard RBAC bi lap 2 lan -> giu 1
    i = d.M.index(next(m for m in d.M if m[2].startswith('Guard RBAC: STUDENT owner only')))
    del d.M[i]
    d.set('Khoi tao theta0=-0.5',
          'Khoi tao theta0=-0.5, priorSD=1.0, lastSkillPicked=null, state=READY_FOR_NEXT, itemsUsed=[]; '
          'expiresAt = min(startedAt + durationMinutes, closesAt)()')
    d.set('initSessionCache(state, expiresAt)',
          'initSessionCache(theta0, priorSD, lastSkillPicked=null, state=READY_FOR_NEXT, expiresAt) - Dual-Write dong bo')
    d.set('submitResponse(sessionId, itemId, answer)',
          'submitResponse(sessionId, itemId, answer) - POST /api/v1/sessions/:id/responses')
    d.after('submitResponse(sessionId, itemId, answer)', [
        (TS, TS, 'Guard: STUDENT chu phien (403); phien IN_PROGRESS (400 neu ABANDONED/COMPLETED)()'),
        (TS, RD, 'getState(sessionId)'),
        (RD, TS, 'Tra ve SessionCacheState (hoac cache miss)()'),
        (TS, PG, 'Neu Redis miss: khoi phuc theta, SE, lastSkillPicked, thetaInit, priorSD, itemsAdministered tu DB (C-4)'),
        (PG, TS, 'Tra ve trang thai phien da khoi phuc()'),
        (TS, TS, 'Kiem tra state = WAITING_FOR_ANSWER (chan nop khi READY_FOR_NEXT, 400) va itemId = currentItemId (400)()'),
    ])
    d.set('Neu now > expiresAt: dong phien theo luat K5',
          'K5 - neu now > expiresAt va >= 8 cau: COMPLETED + stoppingReason=TIMEOUT, sang computeResult()()')
    d.after('K5 - neu now > expiresAt va >= 8 cau', [
        (TS, PG, 'K5 - neu now > expiresAt va < 8 cau: status=ABANDONED, KHONG tao LanguageProfile'),
        (TS, UI, 'Tra ve sessionStatus=ABANDONED (Q-03)()'),
    ])
    d.set('updateSessionCache(theta, SE, itemsAdministered, state)',
          'Dual-Write: updateSessionCache(theta, SE, itemsAdministered, lastSkillPicked, state=READY_FOR_NEXT)')
    d.set('checkStoppingCriterion(theta, SE, itemCount)',
          'checkStoppingCriterion(theta, SE, itemCount, seHistory, expiresAt)')
    d.after('checkStoppingCriterion(theta, SE, itemCount, seHistory, expiresAt)', [
        (CAT, CAT, 'Dung khi: SE < 0.45 (DC-46) | du 25 cau | Outlier Early Stop: >= 8 cau, theta > 1.5 hoac < -2.5 '
                   'va dSE < 0.01 trong 3 cau lien tiep | het han expiresAt()'),
    ])
    d.set('computeResult(): anh xa theta sang cap CEFR',
          'computeResult(): anh xa theta sang cap CEFR; cefrConfidence HIGH (SE < 0.45), MEDIUM (< 0.60), LOW (>= 0.60)()')
    d.set('Tra ve ket qua cuoi (theta, SE, cap CEFR)',
          'Tra ve ket qua cuoi {sessionStatus, theta, SE, cefrLevel, cefrConfidence}')
    d.set('Hoan thanh; chuyen /student/results/[sessionId]',
          'COMPLETED: chuyen /student/results/[sessionId] (hoac /review); ABANDONED: ve /student/dashboard '
          'kem thong bao bai bo do (Q-03)()')
    d.save()


def sd03() -> None:
    d = SD('SD_03')
    A, B, CTRL, CHK, ITEM = d.p('TeacherA'), d.p('TeacherB'), d.p('TeacherReviewController'), d.p('ItemCheckService'), d.p('Item')
    d.set('recheckAfterEdit(item)', 'recheckAfterEdit(item): luat cung + T1 (content_hash) + T2 (pg_trgm similarity) tren ban sua (BR-27)')
    d.after('Tra ve ket qua trung (hoac khong)', [
        (CHK, CHK, 'T2 >= 0.85: chan 422 DUPLICATE_AFTER_EDIT()'),
        (CHK, CHK, 'T2 0.65 .. < 0.85: cho luu, gan co SOFT DUPLICATE_NEAR_SUSPECT (suspectedDuplicateId)()'),
        (CHK, CHK, 'T2 < 0.65: xoa co SOFT DUPLICATE_NEAR_SUSPECT cu (khong giu co thua)()'),
    ])
    d.set('Tra ve PASS hoac loi INVALID_AFTER_EDIT',
          'Tra ve PASS / co SOFT hoac loi 422 INVALID_AFTER_EDIT / DUPLICATE_AFTER_EDIT()')
    d.set('save(noi dung da sua, originalSnapshot ghi 1 lan',
          'save(noi dung da sua, originalSnapshot ghi 1 lan, status giu DRAFT); cung tx: xoa co SOFT cu, ghi co SOFT moi neu co')
    d.after('approve(itemId, comment?) - POST /api/v1/teacher/items/:id/approve', [
        (CTRL, CHK, 'recheckBeforeApprove(item): chay lai T1 + T2'),
        (CHK, CTRL, 'Tra ve ket qua: >= 0.85 chan 422 DUPLICATE_AFTER_EDIT; 0.65 .. < 0.85 ghi co SOFT()'),
    ])
    TIMER = d.add_participant('Periodic Timer', 'control')
    MAIL = d.add_participant('MailPort', 'control')
    d.M += [
        (TIMER, TIMER, 'ReviewNotificationsService quet moi 60 giay (setInterval, DG-05 - khong BullMQ); moc nhac 08:00 GMT+7 ngay truoc han()'),
        (TIMER, ITEM, 'Tim cau DRAFT / FIRST_APPROVED sap het han, chua nhac'),
        (ITEM, TIMER, 'Tra ve danh sach cau can nhac (rong: khong gui)()'),
        (TIMER, MAIL, 'Gui email nhac han gom nhom cho GV A / GV B'),
        (MAIL, A, 'Nhan email nhac han duyet()'),
        (MAIL, B, 'Nhan email nhac han xac nhan()'),
    ]
    d.save()


def sd04() -> None:
    d = SD('SD_04')
    TS, EXP, LP = d.p('TestSession'), d.p('Explanation'), d.p('LanguageProfile')
    UI = d.p('Trang Ket qua')
    d.set('Tra ve {cefr_level, skill_profiles, error_patterns}',
          "Tra ve {cefr_level, skill_profiles (cefr_estimate=null, Q-D), error_patterns}; PRE_A1 -> 'Pre-A1'()")
    d.set('getSessionReviewAndExplain(sessionId)', 'getSessionReview(sessionId) - GET /api/v1/sessions/:id/review', a=UI, b=TS)
    d.set('Guard RBAC: STUDENT owner only (403) va session COMPLETED',
          'Guard: 404 neu khong co phien; chi STUDENT chu phien (403); phien phai COMPLETED (400 neu chua xong)()', a=TS, b=TS)
    d.set('findByItemId(item.id) - lay giai thich da luu',
          'Doc Explanation da luu kem tung cau (sinh cung luc sinh cau hoi, DC-31)()', a=TS, b=EXP)
    d.set('Tra ve giai thich da luu (dung chung', 'Tra ve giai thich da luu (dung chung cho moi sinh vien, 1 lan/Item)', a=EXP, b=TS)
    d.set('Tra ve noi dung giai thich()', 'Tra ve dap an va giai thich tung cau()', a=TS, b=UI)
    d.set('(Sinh vien khac xem lai cung cau) findByItemId(item.id)',
          '(Sinh vien khac xem lai cung cau) doc Explanation da luu', a=TS, b=EXP)
    d.set('Tra ve giai thich da co san (khong goi lai Gemini)',
          'Tra ve giai thich da co san (khong goi Gemini; da bo sinh lazy, Q-01 PA-B)', a=EXP, b=TS)
    d.set('Tra ve giai thich (tuc thi, dung chung 1 lan/Item)',
          'Tra ve giai thich (tuc thi); khong con GET /api/v1/explanations/items/:itemId (Q-01)', a=TS, b=UI)
    d.remove_participant('AIExplainerService')
    EDUZ = d.add_participant('EduZ System', 'actor')
    GUARD = d.add_participant('EduzApiKeyGuard', 'control')
    LP = d.p('LanguageProfile')
    d.M += [
        (EDUZ, GUARD, 'GET /api/v1/placement-profiles/:studentCode/eduz-export (header x-eduz-api-key)'),
        (GUARD, GUARD, 'Fail-closed: thieu EDUZ_API_KEY -> 503; sai key -> 401; khong co secret mac dinh (Q-02)()'),
        (GUARD, LP, 'exportForEduZ(studentCode) - JSON Schema v1 (Q-05)'),
        (LP, GUARD, "Tra ve {$schema, ability_estimate, cefr_level, skill_profiles (cefr_estimate=null), test_metadata}; 'Pre-A1'()"),
        (GUARD, EDUZ, 'Tra ve 200 Language Profile JSON v1()'),
    ]
    d.save()


def sd05() -> None:
    d = SD('SD_05')
    T, UI, CR, LP = d.p('Teacher'), d.p('ReportPage'), d.p('ClassReport'), d.p('LanguageProfile')
    d.set('findByExamRound(examRoundId) - examRoundId trong = toan he thong',
          "findLatestPerStudent(examRoundId?) - orderBy completedAt desc, distinct: ['studentId'] (Q-06: 1 ho so moi nhat moi SV)")
    d.set('Tra ve danh sach ho so nang luc sinh vien', 'Tra ve ho so moi nhat cua moi sinh vien (loc theo ky neu co)()')
    d.set('Tinh phan bo CEFR, diem trung binh, ty le hoan thanh',
          "Tinh phan bo 6 muc CEFR; nhan PRE_A1 -> 'Pre-A1', C1_PLUS -> 'C1+'()")
    d.after('Tra ve bao cao tong hop()', [
        (UI, CR, 'getErrorPatterns(examRoundId?) - GET /api/v1/reports/error-patterns?examRoundId=...'),
        (CR, LP, "findLatestPerStudent(examRoundId?) - distinct: ['studentId'] (khong dem trung SV thi nhieu ky)"),
        (LP, CR, 'Tra ve error_patterns cua ho so moi nhat moi SV()'),
        (CR, UI, 'Tra ve thong ke diem yeu()'),
    ])
    d.set('Dinh dang du lieu thanh CSV', "Lay ho so moi nhat moi SV (distinct studentId); formatCefrLabel ('Pre-A1', 'C1+')()")
    d.after("Lay ho so moi nhat moi SV (distinct studentId)", [
        (CR, CR, 'sanitizeCsv: chong CSV injection (o bat dau bang = + - @ duoc vo hieu)()'),
    ])
    d.save()


def sd07() -> None:
    d = SD('SD_07')
    AD, UI, SVC, ER, RD, PG = d.p('Admin'), d.p('Trang Import danh sach thi'), d.p('RosterImportService'), d.p('ExamRound'), d.p('Redis'), d.p('PostgreSQL')
    d.set('Tra ve {grid, rejected[{row, mssv, reason}], added, ignoredDuplicates}',
          'Tra ve {grid, operationId, rejected[{row, mssv, reason}], added, ignoredDuplicates}()')
    d.set('save(examRoundId) - POST .../import/save', 'save(examRoundId, operationId) - POST .../import/save')
    d.after('save(examRoundId, operationId) - POST .../import/save', [
        (SVC, PG, 'findRosterImportEvent(operationId) - neu da luu: tra ve added cu (idempotent)'),
        (PG, SVC, 'Tra ve RosterImportEvent (hoac null)()'),
    ])
    d.set('Tao ExamRoundParticipant (roundId, studentId, note) trong 1 transaction',
          '1 transaction: khoa exam_rounds FOR UPDATE, ky chua CLOSED; tao ExamRoundParticipant + RosterImportEvent(operationId, addedCount) (Migration #19)')
    d.set('Tra ve {added}()', 'Tra ve {operationId, added}()')
    ADM = d.add_participant('AdminExamRoundsUseCase', 'control')
    d.M += [
        (AD, UI, 'Click Them thi sinh, nhap MSSV (+ ghi chu tuy chon)()'),
        (UI, ADM, 'addParticipant(roundId, studentCode, note?) - POST /api/v1/exam-rounds/:id/participants (DEF-028)'),
        (ADM, ADM, 'Guard RBAC: chi ADMIN()'),
        (ADM, PG, '1 transaction: khoa ky FOR UPDATE; ky chua CLOSED (409); tim StudentProfile theo studentCode, role STUDENT (404); chong trung (409); tao ExamRoundParticipant'),
        (PG, ADM, 'Tra ve thi sinh da them()'),
        (ADM, UI, 'Tra ve 201 participant()'),
        (UI, AD, 'Cap nhat danh sach thi sinh cua ky()'),
    ]
    d.save()


def sd08() -> None:
    d = SD('SD_08')
    SVC, MAIL = d.p('PasswordResetService'), d.p('MailPort')
    d.set('Neu User ton tai: sinh OTP 6 chu so', 'Neu User ton tai va isActive: sinh OTP 6 chu so (crypto.randomInt)()')
    d.set('sendMail(OTP) - synchronous request path; no queue broker',
          'sendPasswordResetOtp(email, OTP) - gui SMTP truc tiep trong request (khong qua hang doi; loi chi ghi log)', a=SVC, b=MAIL)
    d.drop('Worker xu ly job: send(OTP email)')
    d.remove_participant('InProcessMailQueue')
    d.save()


def sd09() -> None:
    d = SD('SD_09')
    d.P[d.p('ItemBatchJob PostgreSQL')] = ('ItemBatchJob (PG queue)', 'entity')
    d.set('INSERT ItemBatchJob(kind=GENERATE)', 'enqueue: INSERT item_batch_jobs(kind=GENERATE) - hang doi PostgreSQL co lease (DG-05, khong BullMQ)')
    d.set('Worker claims ItemBatchJob lease', 'Worker (setInterval) claim lease item_batch_jobs va xu ly generateBatch(batchId)')
    d.set("G2 generate(prompt, N' = ceil(N * (1 + overRate))",
          'G2 generate(prompt, N) - chia dot AI_GENERATION_CHUNK_SIZE=10 (sinh du overRate 25% la [KL], Q-06 B4)')
    d.set('G6 neu con thieu so voi N',
          'G6 sinh bu toi da 2 vong va trang thai PARTIAL: [KL] (Q-06 B4), TL chua lam; khong con cau hop le: FAILED()')
    d.save()


if __name__ == '__main__':
    for fn in (sd02, sd03, sd04, sd05, sd07, sd08, sd09):
        fn()
