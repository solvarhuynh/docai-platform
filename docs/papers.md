# Papers và hướng giải pháp

Tài liệu này gom paper, repository và hướng tái hiện cho bài toán duy nhất của
DocAI: rà soát, phân loại và trích xuất điều khoản từ hợp đồng nhiều trang.
Các nghiên cứu dưới đây là căn cứ để tự dựng baseline rồi cải tiến theo lỗi
đã đo; chưa có model nào được chọn hoặc tái hiện trong DocAI.

## Bài toán và dữ liệu

**CUAD** là điểm khởi đầu cho contract clause extraction: 41 loại clause trên
các hợp đồng thương mại, với annotation span. Đọc paper
[CUAD: An Expert-Annotated NLP Dataset for Legal Contract Review](https://arxiv.org/abs/2103.06268)
và [repository chính thức](https://github.com/The-Atticus-Project/cuad).
Trước khi dùng, xác minh điều khoản dữ liệu, release, split và cách annotation
được ánh xạ; nhãn không tự chứng minh chất lượng sản phẩm.

## Track A — OCR/layout rồi trích xuất clause

1. Dựng luồng tài liệu nhiều trang: render từng trang, lưu số trang và transform
   tọa độ, sau đó nối OCR text với geometry và thứ tự đọc.
2. Bắt đầu từ baseline OCR/layout riêng; đo character/word recognition, page
   coverage và khả năng giữ đúng đoạn dài. CUAD có text/PDF annotation nhưng
   không mặc nhiên cung cấp ground truth OCR cho ảnh render.
3. Dùng CUAD clause span để dựng bước tìm đoạn và gán category khi licensing,
   split và mapping đã được review. So sánh từng stage để biết lỗi bắt nguồn từ
   OCR, layout hay KIE.

Tham khảo [LayoutLMv3](https://arxiv.org/abs/2204.08387) cùng
[code Microsoft UniLM](https://github.com/microsoft/unilm/tree/master/layoutlmv3)
cho cách kết hợp text, box và hình ảnh; dùng như hướng thử nghiệm, không phải
model đã chọn. Với văn bản pháp lý dài, xem
[Longformer](https://arxiv.org/abs/2004.05150) và
[implementation](https://github.com/allenai/longformer) để hiểu attention trên
context dài.

## Track B — VLM/native document understanding

Đánh giá VLM trên cùng input, clause taxonomy, validation split và tiêu chí
evidence như Track A. Prompt phải yêu cầu clause text nguyên văn, category,
trang nguồn, và cách biểu diễn trường hợp không tìm thấy. Parser chỉ nhận output
có cấu trúc hợp lệ; prompt/model confidence không được coi là bằng chứng.

[ContractNLI](https://arxiv.org/abs/2110.01783) là nguồn tham khảo cho việc
đánh giá câu hỏi pháp lý có evidence trên hợp đồng. Task của paper khác với
CUAD clause extraction nên chỉ tái sử dụng các ý tưởng về evidence và protocol
sau khi làm rõ mapping. Model/VLM candidate cần được shortlist và đo trên
validation; chưa chọn Qwen hay bất kỳ checkpoint/provider nào.

## Thứ tự tái hiện và cải tiến

1. Xác minh CUAD source, terms, annotation, split và integrity.
2. Đặc tả output clause gồm category, text/span, page/source và trạng thái thiếu.
3. Dựng baseline nhỏ cho từng stage trong Track A và Track B bằng input đã
   kiểm duyệt; chưa gọi model/GPU/API trả phí mặc định.
4. Đánh giá trên validation và phân loại lỗi theo stage, category, độ dài và
   page evidence.
5. Chỉ sau baseline mới quyết định model selection, ensemble, fine-tuning hay
   cải tiến khác. Giữ test split độc lập và báo cáo giới hạn rõ ràng.
