# Track B VLM — kế hoạch công việc

## Mục tiêu

Track B xử lý hợp đồng nhiều trang theo hướng VLM-native. Model nhận trang và
chỉ dẫn; adapter, prompt, parser và validator vẫn là các thành phần riêng.
Kết quả cần clause text/category và source page khi engine thật cung cấp được.
Không suy đoán nội dung thiếu và không tự gán risk.

## Hiện trạng

- src/docai/track_b/parser.py có prompt và JSON-to-Pydantic mapping scaffold.
- Chưa có model adapter, multi-page inference, timeout/retry runtime hoặc real
  output.
- Model/checkpoint/provider chưa được chọn.
- CUAD source, terms, split và ground truth chưa được xác minh.

## B0 — Audit

Kiểm tra source/test, shared contract, API boundary, data presence và resource
constraints. Tách trạng thái code khỏi ý định trong plan.

## B1 — Model-agnostic adapter contract

Định nghĩa adapter request/response, capability, typed failure, timeout và
metadata cần cho run provenance. Không để provider-specific types vượt qua
Track boundary.

**Phụ thuộc:** PE1/A1 review cho shared output và evidence semantics.

## B2 — Multi-page input strategy

Thiết kế thứ tự trang, resize/render policy, page grouping/context window,
document length limit và liên kết trang-response. Ghi lại trang bị bỏ/không xử
lý; không coi output một trang là output hợp đồng đầy đủ.

## B3 — Contract prompt và task definition

Tạo prompt versioned theo clause taxonomy đã review. Yêu cầu trích nguyên văn,
category, page source và trạng thái không tìm thấy; chỉ nhận evidence có trong
tài liệu. Không yêu cầu model đưa kết luận pháp lý.

## B4 — Candidate research và baseline

Nghiên cứu model/VLM candidates theo khả năng nhận PDF/ảnh, context, license,
deployment, chi phí và điều kiện riêng tư. So sánh từng candidate trên cùng
validation protocol khi nguồn/model được duyệt. Chọn baseline từ evidence, không
từ tên hoặc đời model.

Voting giữa nhiều VLM là nhánh tùy chọn sau single-model baseline. Agreement
không thay ground truth; ensemble chỉ giữ lại nếu cải thiện validation theo
protocol và có chi phí/latency chấp nhận được.

**Trạng thái:** model NOT SELECTED; inference/evaluation NOT RUN.

## B5 — Parse response và typed failures

Xử lý JSON lỗi, code fence, thiếu key, output bị cắt, category lạ và empty/no
answer. Không im lặng sửa nội dung clause. Ghi failure type, không ghi raw
contract text vào log.

## B6 — Validate và normalize

Validate document type, category taxonomy, clause text/span/page, required
fields và provenance. Schema-valid không chứng minh clause đúng; giữ nguyên
source/model response status theo policy đã review.

## B7 — Map clause evidence

Map output chỉ khi model/adapter thật cung cấp page/source và mapping hợp lệ.
Giữ riêng quote, category, page, confidence nếu engine có, và status. Không
suy diễn evidence từ confidence hoặc prompt.

## B8 — Runtime reliability

Định nghĩa timeout, retry budget, concurrency, cancellation, partial document
behavior và safe logging. Chỉ ghi model/config/version, timing và typed failure
cần cho reproducibility; không ghi nội dung hợp đồng nhạy cảm.

## B9 — Track B runner

Implement runner qua adapter interface và shared output đã được review. Dùng
injected fake adapter cho deterministic contract tests. Không đặt provider
credentials trong source hoặc request logs.

## B10 — Research handoff

Ghi candidate, prompt version, preprocessing, model settings, input manifest,
failures, output manifest và runtime boundary. Handoff cho RE1–RE6 để so sánh
với Track A trên cùng verified split.

## Điều kiện fine-tuning hoặc ensemble

Fine-tuning không thuộc baseline mặc định. Chỉ đề xuất sau model baseline,
error analysis, verified training/validation data, license/privacy review và
resource approval. Thí nghiệm QLoRA trước đây nhắm Invoice KIE đã được bỏ khỏi
phạm vi hoạt động; không huấn luyện theo kế hoạch cũ.

B0 → B1/PE1 → B2/B3 → B4 → B5/B6/B7 → B9/G2 → B10/G5. Không tải weights,
dữ liệu, gọi API trả phí/GPU hay train trước khi được phép.
