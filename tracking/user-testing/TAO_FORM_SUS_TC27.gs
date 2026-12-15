/**
 * GOOGLE APPS SCRIPT — TẠO 2 BIỂU MẪU THỰC NGHIỆM NGƯỜI DÙNG TC2.7 (VÒNG 1 & VÒNG 2)
 * Dự án: Adaptive Placement Test System (CAT–Rasch 1PL)
 * Chiến lược: PA-1 (cùng nhóm SV thực hiện Vòng 1 -> PR cải tiến -> đo lại Vòng 2)
 *
 * CÁCH DÙNG:
 *  1. Mở https://script.google.com -> Dự án mới -> dán toàn bộ tệp này vào Code.gs.
 *  2. Chọn hàm `createAllTC27Forms` trên thanh công cụ và bấm Run (cấp quyền Google Forms).
 *  3. Mở Execution log để lấy:
 *     - Link chỉnh sửa & Link gửi sinh viên của Form Vòng 1
 *     - Link chỉnh sửa & Link gửi sinh viên của Form Vòng 2
 *  4. Sau khi thu xong phản hồi, vào tab Responses -> Download responses (.csv)
 *     rồi chạy script `tinh_ket_qua_tc27.py` để tự động tính SUS và xuất bảng báo cáo.
 *
 * LƯU Ý: Không bật thu thập email để giữ ẩn danh tuyệt đối (dùng mã ẩn danh SV-01..SV-16).
 */

const SUS_QUESTIONS = [
  '[SUS-01] Tôi nghĩ rằng tôi sẽ muốn sử dụng hệ thống này thường xuyên khi cần kiểm tra trình độ tiếng Anh.',
  '[SUS-02] Tôi thấy hệ thống này phức tạp một cách không cần thiết.',
  '[SUS-03] Tôi nghĩ hệ thống này dễ sử dụng.',
  '[SUS-04] Tôi nghĩ rằng tôi cần sự hỗ trợ của người có chuyên môn kỹ thuật để có thể sử dụng hệ thống này.',
  '[SUS-05] Tôi thấy các chức năng khác nhau trong hệ thống này được tích hợp khá tốt với nhau.',
  '[SUS-06] Tôi thấy hệ thống này có quá nhiều điểm thiếu nhất quán.',
  '[SUS-07] Tôi hình dung rằng hầu hết mọi người sẽ học cách sử dụng hệ thống này rất nhanh.',
  '[SUS-08] Tôi thấy hệ thống này rất rườm rà / cồng kềnh khi sử dụng.',
  '[SUS-09] Tôi cảm thấy rất tự tin khi sử dụng hệ thống này.',
  '[SUS-10] Tôi cần phải học rất nhiều thứ trước khi có thể bắt đầu sử dụng hệ thống này.',
];

const TASK_STATUS_COLUMNS = [
  'Hoàn thành dễ dàng',
  'Hoàn thành nhưng hơi lúng túng',
  'Không hoàn thành',
];

const ROUND1_TASKS = [
  '[T1] Đăng nhập lần đầu bằng mật khẩu tạm và đổi sang mật khẩu mới',
  '[T2] Tìm kỳ thi đang mở trên trang chủ và bắt đầu làm bài',
  '[T3] Hoàn thành trọn vẹn bài thi thích ứng (8–25 câu)',
  '[T4] Đọc kết quả xếp loại CEFR và kiểm tra lại trong mục Lịch sử',
  '[T5] Mở trang xem lại bài làm, lọc "Chỉ câu sai" và đọc lời giải AI',
];

const ROUND2_TASKS = [
  '[T2] Đăng nhập lại, tìm "Kỳ thi thực nghiệm Vòng 2" và bắt đầu làm bài',
  '[T3] Hoàn thành trọn vẹn bài thi thích ứng (8–25 câu)',
  '[T4] Đọc kết quả xếp loại CEFR và kiểm tra lại trong mục Lịch sử',
  '[T5] Mở trang xem lại bài làm, lọc "Chỉ câu sai" và đọc lời giải AI',
];

function addSusSection_(form) {
  form
    .addPageBreakItem()
    .setTitle('Phần 3. Đánh giá khả năng sử dụng hệ thống (Thang đo SUS)')
    .setHelpText(
      'Thang đo chuẩn hóa System Usability Scale (Brooke, 1996) gồm 10 nhận định. ' +
        'Hãy chọn mức độ đồng ý phản ánh cảm nhận ngay sau khi dùng thử (1 = Hoàn toàn không đồng ý, 5 = Hoàn toàn đồng ý).'
    );

  SUS_QUESTIONS.forEach(function (title) {
    form
      .addScaleItem()
      .setTitle(title)
      .setBounds(1, 5)
      .setLabels('Hoàn toàn không đồng ý', 'Hoàn toàn đồng ý')
      .setRequired(true);
  });
}

function createRound1Form() {
  const form = FormApp.create(
    '[TC2.7 - Vòng 1] Phiếu đánh giá trải nghiệm Hệ thống kiểm tra tiếng Anh thích ứng (APT)'
  );
  form
    .setDescription(
      'Cảm ơn bạn đã tham gia thực nghiệm Đợt 1 cho Tiểu luận chuyên ngành "Hệ thống chẩn đoán năng lực ngôn ngữ tích hợp AI tự thích ứng (CAT–Rasch)".\n' +
        '• Thời gian điền phiếu: khoảng 3–4 phút.\n' +
        '• Mọi câu trả lời đều ẩn danh theo mã SV-XX và chỉ phục vụ mục đích học thuật, cải tiến sản phẩm.\n' +
        '• Không có câu trả lời đúng hay sai — phản hồi thẳng thắn về điểm khó dùng sẽ giúp nhóm cải tiến ở Đợt 2.'
    )
    .setConfirmationMessage(
      'Cảm ơn bạn đã hoàn thành phiếu đánh giá Đợt 1! Nhóm sẽ tổng hợp góp ý của bạn để cải tiến hệ thống và gửi lại link Đợt 2 ngắn gọn vào ngày 16/12.'
    )
    .setCollectEmail(false)
    .setAllowResponseEdits(false)
    .setProgressBar(true)
    .setShowLinkToRespondAgain(false);

  // Phần 1: Thông tin ngữ cảnh ẩn danh
  form.addSectionHeaderItem().setTitle('Phần 1. Thông tin ngữ cảnh (ẩn danh)');
  form
    .addTextItem()
    .setTitle('[ID] Mã ẩn danh của bạn (nhóm đã gửi, VD: SV-01)')
    .setHelpText('Vui lòng nhập chính xác mã để nhóm ghép cặp ẩn danh giữa Đợt 1 và Đợt 2.')
    .setRequired(true);

  form
    .addMultipleChoiceItem()
    .setTitle('[CTX-YEAR] Bạn đang là sinh viên năm mấy?')
    .setChoiceValues(['Năm 1', 'Năm 2', 'Năm 3', 'Năm 4 trở lên', 'Khác'])
    .setRequired(true);

  form
    .addTextItem()
    .setTitle('[CTX-MAJOR] Ngành / Khoa bạn đang theo học (VD: CNTT, Kinh tế, Cơ khí...)')
    .setRequired(true);

  form
    .addMultipleChoiceItem()
    .setTitle('[CTX-DEVICE] Thiết bị bạn vừa dùng để thử nghiệm')
    .setChoiceValues(['Laptop / Máy tính để bàn', 'Điện thoại', 'Máy tính bảng'])
    .setRequired(true);

  // Phần 2: Mức độ hoàn thành 5 tác vụ
  form
    .addPageBreakItem()
    .setTitle('Phần 2. Kết quả thực hiện 5 tác vụ (T1–T5)')
    .setHelpText('Đánh dấu trung thực mức độ bạn vừa hoàn thành từng tác vụ trên hệ thống.');

  form
    .addGridItem()
    .setTitle('[TASKS] Mức độ hoàn thành từng tác vụ')
    .setRows(ROUND1_TASKS)
    .setColumns(TASK_STATUS_COLUMNS)
    .setRequired(true);

  form
    .addParagraphTextItem()
    .setTitle(
      '[TASK-NOTE] Nếu có tác vụ bị "lúng túng" hoặc "không hoàn thành", bạn bị vướng ở bước nào? (không bắt buộc)'
    );

  // Phần 3: 10 câu SUS chuẩn Brooke (1996)
  addSusSection_(form);

  // Phần 4: Phản hồi mở cho vòng cải tiến
  form
    .addPageBreakItem()
    .setTitle('Phần 4. Góp ý cải tiến sản phẩm')
    .setHelpText('Nhóm sẽ dựa trực tiếp vào các góp ý này để nâng cấp hệ thống trước Đợt 2.');

  form
    .addParagraphTextItem()
    .setTitle(
      '[FB-PAIN] Điểm nào trên giao diện hoặc quy trình làm bài khiến bạn bối rối, khó hiểu hoặc mất thời gian nhất?'
    )
    .setRequired(true);

  form
    .addParagraphTextItem()
    .setTitle(
      '[FB-IMPROVE] Nếu nhóm có thể sửa ngay 1–2 điểm trước Đợt 2, bạn muốn cải tiến điều gì nhất?'
    )
    .setRequired(true);

  form
    .addParagraphTextItem()
    .setTitle('[FB-OTHER] Nhận xét hoặc góp ý khác (không bắt buộc)');

  Logger.log('=== FORM VÒNG 1 ===');
  Logger.log('Edit URL      : ' + form.getEditUrl());
  Logger.log('Published URL : ' + form.getPublishedUrl());
  return form;
}

function createRound2Form() {
  const form = FormApp.create(
    '[TC2.7 - Vòng 2] Phiếu đánh giá sau cải tiến — Hệ thống kiểm tra tiếng Anh thích ứng (APT)'
  );
  form
    .setDescription(
      'Cảm ơn bạn đã quay lại tham gia Đợt 2 sau khi nhóm triển khai các bản cải tiến từ phản hồi Đợt 1.\n' +
        '• Thời gian điền phiếu: khoảng 2–3 phút.\n' +
        '• Vui lòng nhập ĐÚNG mã ẩn danh SV-XX bạn đã sử dụng ở Đợt 1 để nhóm đối chiếu trước – sau.'
    )
    .setConfirmationMessage(
      'Cảm ơn bạn rất nhiều đã đồng hành cùng nhóm hoàn tất cả 2 đợt thực nghiệm!'
    )
    .setCollectEmail(false)
    .setAllowResponseEdits(false)
    .setProgressBar(true)
    .setShowLinkToRespondAgain(false);

  // Phần 1: Mã ẩn danh
  form.addSectionHeaderItem().setTitle('Phần 1. Thông tin đối chiếu (ẩn danh)');
  form
    .addTextItem()
    .setTitle('[ID] Mã ẩn danh của bạn (nhập ĐÚNG mã đã dùng ở Đợt 1, VD: SV-01)')
    .setRequired(true);

  form
    .addMultipleChoiceItem()
    .setTitle('[CTX-DEVICE] Thiết bị bạn dùng ở Đợt 2')
    .setChoiceValues(['Laptop / Máy tính để bàn', 'Điện thoại', 'Máy tính bảng'])
    .setRequired(true);

  // Phần 2: Mức độ hoàn thành 4 tác vụ (T2–T5)
  form
    .addPageBreakItem()
    .setTitle('Phần 2. Kết quả thực hiện 4 tác vụ ở Đợt 2 (T2–T5)')
    .setHelpText('Đợt 2 không lặp lại bước đổi mật khẩu lần đầu (T1).');

  form
    .addGridItem()
    .setTitle('[TASKS] Mức độ hoàn thành từng tác vụ ở Đợt 2')
    .setRows(ROUND2_TASKS)
    .setColumns(TASK_STATUS_COLUMNS)
    .setRequired(true);

  form
    .addParagraphTextItem()
    .setTitle('[TASK-NOTE] Ghi chú nếu vẫn còn bước nào gây lúng túng (không bắt buộc)');

  // Phần 3: 10 câu SUS chuẩn Brooke (1996)
  addSusSection_(form);

  // Phần 4: Đánh giá mức độ cải thiện
  form
    .addPageBreakItem()
    .setTitle('Phần 4. Đánh giá hiệu quả cải tiến so với Đợt 1');

  form
    .addScaleItem()
    .setTitle(
      '[R2-DELTA] So với Đợt 1, bạn đánh giá các chỉnh sửa/cải tiến mới giúp trải nghiệm dễ dùng hơn ở mức nào?'
    )
    .setBounds(1, 5)
    .setLabels('Không cải thiện', 'Cải thiện rất rõ rệt')
    .setRequired(true);

  form
    .addParagraphTextItem()
    .setTitle(
      '[FB-R2] Cảm nhận ngắn của bạn về những điểm nhóm vừa cải tiến hoặc đề xuất thêm cho tương lai (không bắt buộc)'
    );

  Logger.log('=== FORM VÒNG 2 ===');
  Logger.log('Edit URL      : ' + form.getEditUrl());
  Logger.log('Published URL : ' + form.getPublishedUrl());
  return form;
}

function createAllTC27Forms() {
  createRound1Form();
  createRound2Form();
}
