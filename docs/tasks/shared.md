# Kế hoạch chung DocAI

## Mục tiêu và ranh giới

DocAI tập trung vào rà soát hợp đồng dài trước khi ký. Đầu ra cần giúp người
dùng tìm điều khoản, đọc lại nội dung gốc và lần về trang nguồn. Sản phẩm không
đưa ra tư vấn pháp lý hoặc tự quyết định hợp đồng có an toàn hay không.

Track A là pipeline nhiều stage; Track B là hướng VLM-native. Track không phải
model. Cả hai chỉ tích hợp qua runner boundary và shared output đã được review.
Fixture kiểm tra hành vi deterministic, không phải ground truth hay benchmark.

## Hiện trạng đã kiểm tra

| Khu vực | Hiện trạng |
| --- | --- |
| API | Health route có implementation; hai parse route trả 501. |
| Track A | Layout/OCR/extraction là scaffold; chưa chọn model. |
| Track B | Prompt/parser là scaffold; chưa có model adapter hoặc inference. |
| Frontend | Có khung Home, Contract và Research; chưa nối extraction thật. |
| Shared output | Có schema Pydantic và TypeScript mirror; chưa có clause span riêng. Enum cũ còn giá trị Invoice/Receipt. |
| Data | CUAD v1 có trong data/raw; nguồn, terms, manifest, split và ground truth chưa được xác minh. |
| Research | Chưa có real output hoặc benchmark. |
| Risk | Có type RiskFlag nhưng chưa có runtime rule. |

Việc xóa enum Invoice/Receipt khỏi Python, API semantics và TypeScript mirror
cần cross-owner review, compatibility decision và cập nhật đồng bộ trước khi
đổi implementation phụ thuộc vào contract mới.

## Ownership

| Workstream | Primary owner | Reviewer | Ranh giới |
| --- | --- | --- | --- |
| Track A Classic | Thành viên A | Thành viên B | Layout, OCR, clause extraction và runner Track A |
| Track B VLM | Thành viên B | Thành viên A | Page preparation, prompt, adapter, parser và runner Track B |
| Data Foundation | Thành viên B | Thành viên A | CUAD source, integrity, annotation, split và processed-data contract |
| Shared API/Product | Thành viên B | Thành viên A | Shared API, upload, orchestration và evidence contract |
| Frontend | Chưa phân công | Nhóm cần chỉ định | Contract workspace và Research UI |
| Shared schema | Người thực hiện được chỉ định theo task | Thành viên còn lại bắt buộc review | Một người thực hiện; A/B thống nhất semantics |
| Research | Thành viên B điều phối protocol/data; owner Track phân tích model | Thành viên còn lại review | Một protocol contract-only, kết quả theo track/model |

Track A và Track B chỉ import docai.shared; không import internals của nhau.
API gọi runner boundary, không chứa model/prompt internals.

## Các gate

| Gate | Điều kiện vào | Kết quả cần có |
| --- | --- | --- |
| G0 — Audit | Đọc tree, status, source, tests và local data | Baseline hiện trạng và blockers được ghi; không claim inference |
| G1 — Shared contract | PE1 và evidence proposal của A1/B1 được A/B review | Input/output/error, clause span, page source, missing semantics và compatibility được chốt |
| G2 — Runner | G1 đạt; A8/B9 dùng injected fixture | Typed output/error của từng Track kiểm tra được mà không gọi model |
| G3 — Product integration | G2 đạt; API orchestration và UI owner được chỉ định | Upload → API → runner → output → review UI chạy bằng fixture |
| G4 — Data/model readiness | D1–D7 và model/resource gates đã qua | Input, annotation, split, model và protocol có provenance |
| G5 — Real evaluation | G4 đạt và real run được duyệt | Báo cáo tái lập; không dùng fixture làm benchmark |

Không bỏ gate để ép PASS. Thiếu prerequisite thì ghi BLOCKED hoặc NOT RUN.

## Data Foundation — CUAD v1

CUAD v1 là dataset contract trong phạm vi sản phẩm và đang có trong raw data.
CUAD có tài liệu PDF, text, JSON dạng SQuAD và bảng annotation. Sự hiện diện
trên máy không chứng minh terms, split hay annotation đã được duyệt.

- **D0 — Inventory:** xác nhận path, cấu trúc cấp cao, số lượng và kích thước;
  làm lại khi dữ liệu thay đổi.
- **D1 — Source and terms:** xác minh source/release, quyền dùng, license và
  cách phân phối; không tải thêm dữ liệu trước khi gate này đạt.
- **D2 — Integrity manifest:** ghi relative path, file size, checksum và source;
  giữ raw data ngoài Git.
- **D3 — Annotation audit:** kiểm tra schema, category, span offsets, null/
  missing và khả năng đối chiếu PDF/text.
- **D4 — Mapping:** giữ nguyên annotation gốc, định nghĩa riêng mapping sang
  clause category/text/span/page.
- **D5 — Split:** xác minh train/validation/test theo source contract và ngăn
  leakage; không dùng test để chọn model/prompt/threshold.
- **D6 — Processed-data contract:** tách raw, processed, verified ground truth,
  fixture và model output.
- **D7 — Quality report:** báo file lỗi, coverage, missing annotation và các
  giới hạn đã biết.

Hiện D1–D7 chưa PASS; không có split hoặc ground truth đã xác minh.

## Product Engineering

- **PE1 — Shared output/API contract:** đề xuất clause span, page/source,
  missing/error semantics, versioning và backward compatibility. A/B review
  bắt buộc trước code phụ thuộc vào đổi schema.
- **PE2 — Upload flow:** định dạng, kích thước, nhiều trang và trạng thái xử lý
  phải được quyết định; owner UI cần chỉ định.
- **PE3 — FastAPI upload:** validate file, trả lỗi có cấu trúc và không giữ
  request payload ngoài policy.
- **PE4 — Runner orchestration:** API gọi Track qua interface chung; không gọi
  model/provider trực tiếp.
- **PE5 — Contract workspace:** hiển thị clause text, category, trang nguồn,
  trạng thái thiếu và đường dẫn đối chiếu khi có nguồn thật.
- **PE6 — Evidence and review:** tách trích xuất khỏi finding; không bịa
  evidence/confidence/risk; người dùng là người quyết định.
- **PE7 — Request lifecycle:** loading, timeout, retry có giới hạn, lỗi và
  correlation ID; không ghi raw contract text vào log.
- **PE8 — Mock E2E:** upload fixture → API → runner test double → UI; gọi rõ là
  mock, không phải inference thật.

Shared contract hiện chưa được review cho scope contract-only; API parse còn
trả 501. React owner cũng chưa được chỉ định.

## Research and Evaluation

- **RE1 — Protocol:** khóa input version, category taxonomy, split, preprocessing,
  missing semantics, metric, confidence/evidence handling và run manifest.
- **RE2 — Clause extraction metrics:** đo category, span/text, coverage,
  missing/extra clause và page evidence; mô tả matching rule và denominator.
- **RE3 — Track comparison:** so sánh A/B trên cùng tài liệu, split và protocol;
  tách failure mode, không coi agreement là tính đúng.
- **RE4 — Robustness and cost:** nhóm theo độ dài, số trang, chất lượng scan và
  kiểu PDF; latency/cost chỉ báo cáo khi có nguồn đo.
- **RE5 — Evidence review:** kiểm tra clause có trong source, page alignment và
  tình huống thiếu/không hỗ trợ.
- **RE6 — Reproducible report:** ghi data/model/prompt/code versions,
  exclusions, failures và giới hạn; test split giữ kín khi chọn cấu hình.

Research thật đang NOT RUN; đợi data, shared contract, model và protocol gates.

## Bắt đầu tiếp theo

1. Chỉ định reviewer cho shared contract/API và owner cho React.
2. Thành viên A/B cùng chốt PE1, A1 và B1; quyết định compatibility cho enum cũ.
3. Hoàn tất D1 trước khi xử lý tiếp dataset CUAD.
4. Dựng runner contracts bằng fixture sau G1; không gọi model/GPU mặc định.
5. Chỉ lên real evaluation khi data, model và protocol đều được duyệt.
