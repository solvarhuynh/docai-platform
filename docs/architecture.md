# Kiến trúc DocAI

DocAI tập trung vào rà soát hợp đồng nhiều trang trước khi ký. Track A và
Track B là hai hướng xử lý cho cùng một domain. Inference thật hiện chưa được
triển khai.

## Luồng xử lý

    Hợp đồng → React → FastAPI → Track A hoặc Track B
             ← đầu ra có cấu trúc ← runner boundary

- **Track A** chia xử lý thành layout, OCR, đọc thứ tự nội dung và trích xuất
  clause.
- **Track B** đưa trang tài liệu cùng chỉ dẫn vào VLM, parse response và kiểm
  tra schema.
- Hai track dùng shared schema tại src/docai/shared/schema.py; TypeScript mirror
  nằm tại frontend/src/types/document.ts.
- Evidence phải trỏ về nội dung nguồn và trang thật; không tự dựng citation,
  confidence hoặc risk.

## Contract đầu ra

Kết quả hướng tới các trường thông tin và đoạn điều khoản có nội dung đầy đủ,
loại điều khoản, số trang và nguồn đối chiếu. Schema hiện có BoundingBox,
ExtractedField, RiskFlag và UnifiedDocumentOutput, nhưng chưa có mô hình span
riêng cho clause. RiskFlag mới là kiểu dữ liệu, chưa có luật phát hiện runtime.
Schema-valid không chứng minh nội dung trích xuất đúng.

Thay đổi shared contract cần review chéo, kiểm tra backward compatibility
và đồng bộ Python với TypeScript. Schema hiện vẫn giữ enum Invoice/Receipt cũ;
chúng không thuộc phạm vi sản phẩm nhưng việc xóa cần qua gate review đã nêu
trong AGENTS.md.

## Trạng thái hiện tại

- GET /health có implementation.
- POST /parse/classic và POST /parse/vlm giữ route nhưng trả 501.
- Track A layout/OCR/extraction và Track B adapter/inference là scaffold.
- Model/checkpoint chưa được chọn.
- CUAD v1 có mặt trong data/raw; license/use terms, release manifest, split
  và ground truth cần xác minh trước research run.
- Frontend có route Contract và Research; extraction thật chưa nối end-to-end.

## Ranh giới nghiên cứu

Research so sánh Track A/B trên cùng hợp đồng, taxonomy, split và protocol đã
xác minh. Phải tách classification, clause text/span, source page/evidence,
coverage và lỗi parse. Agreement giữa hai model không chứng minh kết quả đúng.
Không dùng test split để chọn model, prompt hay threshold.

Xem cây thư mục và lệnh chạy trong README.md. Phân công, data gates và task
nằm trong docs/tasks/shared.md, docs/tasks/track-a.md và docs/tasks/track-b.md.
