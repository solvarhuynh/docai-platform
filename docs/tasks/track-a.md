# Track A Classic — kế hoạch công việc

## Mục tiêu

Track A xử lý hợp đồng qua các stage có thể kiểm tra riêng: chuẩn bị trang,
layout, OCR và trích xuất điều khoản. Mỗi clause cần giữ category, text/span,
trang và nguồn khi stage cung cấp được. Track A không tự đưa ra tư vấn pháp lý.

## Hiện trạng

- src/docai/track_a/pipeline.py có scaffold pipeline và utility đổi polygon
  thành bounding box.
- Layout detection, OCR inference, clause extraction, runner và evaluation
  thật chưa triển khai.
- CUAD có text/PDF cùng clause annotation; chưa xác minh terms, split hay
  ground truth. CUAD không tự cung cấp OCR ground truth cho ảnh render.
- Model, OCR provider và checkpoint chưa được chọn.

## A0 — Audit code và data boundary

Xác nhận source, API/shared contract, test, raw files và ownership trước khi
thêm stage. Ghi rõ scaffold với implementation thật. Re-run audit khi tree đổi.

**Trạng thái:** audit snapshot có; không chứng minh model/data readiness.

## A1 — Stage record và evidence contract

Đề xuất stage record nội bộ cho page, geometry, OCR token/text, reading order,
source coordinates, confidence/status do engine cung cấp và typed failure.
Phân biệt raw engine output với normalized result. A/B review trước khi giao
thông tin qua shared boundary.

**Phụ thuộc:** G1/PE1. Không tự thêm field vào shared schema.

## A2 — Chuẩn bị trang và layout

Thiết kế input nhiều trang: render, orientation, kích thước, page index và
mapping tọa độ từ render về trang gốc. Đánh giá vùng text/table/header/signature
chỉ khi layout labels phù hợp. Giữ transform để evidence quay lại source.

**Điều kiện dừng:** chưa xác minh format/license hoặc thiếu page mapping.

## A3 — OCR text và geometry

So sánh OCR candidates trên cùng tài liệu/quality conditions sau khi quyền dùng
được duyệt. Lưu token/text, box/polygon, confidence có nguồn, engine/version và
failure status. Không biến confidence thành factual evidence.

**Validation:** cần OCR ground truth phù hợp; CUAD clause labels không thay thế
ground truth nhận dạng chữ.

## A4 — Layout và reading order

Gắn token với page region khi có hỗ trợ; giữ thứ tự đọc và table/column context.
Kiểm tra vùng bỏ sót, sai thứ tự và page boundary. Không tuyên bố layout tốt
chỉ từ bounding-box schema.

## A5 — Chuẩn bị clause extraction

Định nghĩa taxonomy contract-only và mapping từ CUAD annotation sau D3/D4.
Giữ nguyên span offsets, text gốc, overlapping labels và no-answer cases.
Không ép clause nhiều câu hoặc nhiều trang thành field ngắn.

## A6 — Baseline/model selection

Chọn baseline OCR/layout/KIE theo validation đã khóa, license, ngôn ngữ, PDF
coverage và chi phí. So sánh từng stage. Fine-tuning chỉ xem xét sau error
analysis và data/resource approval.

**Trạng thái:** BLOCKED bởi D1–D5; model NOT SELECTED.

## A7 — Gom clause và source mapping

Ghép token/span thành clause text; ánh xạ về source page/coordinates và giữ
trạng thái missing/partial. Không bịa page, evidence hoặc confidence. Dữ liệu
đầu ra chỉ qua shared schema đã review.

## A8 — Runner Track A

Cung cấp runner interface, typed failures, per-page records và injection points
cho OCR/layout/KIE. Unit-level fixtures có thể kiểm tra mapping; không gọi model
thật cho contract test.

**Phụ thuộc:** A1/PE1 được review.

## A9 — Validation và research handoff

Kiểm tra page coverage, clause category/text/span, source alignment, latency và
failure cases. Gửi manifest/config/version cho RE protocol. Tách fixture pass
khỏi real evaluation.

## A10 — OCR ensemble và voting cho hợp đồng

Thử ensemble OCR chỉ sau khi single-engine baselines có verified validation
ground truth cho cùng trang/hợp đồng. So sánh token alignment, span coverage,
page evidence và runtime cost với model đơn tốt nhất. Mọi engine phải có license,
version và failure logging đã kiểm tra.

Dataset CUAD hiện có không tự cung cấp OCR label cho rendered pages. Vì vậy
A10 đang **BLOCKED** cho tới khi có nguồn OCR ground truth phù hợp. Voting là
candidate experiment, không phải tính năng đã triển khai hay kết quả benchmark.

## Thứ tự và giới hạn

A0 → A1/PE1 → A2/A3/A4 → A5 → A6/A7 → A8 → G2/G3 → A9/G5. A10 chỉ mở khi
OCR ground truth đã qua D1–D5. Không tải data/weights, gọi paid API/GPU hoặc
chạy fine-tuning khi chưa được cho phép.
