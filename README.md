<p align="center">
  <img src="frontend/banner.svg" alt="DocAI" width="100%">
</p>

<p align="center"><strong>Trợ lý rà soát hợp đồng trước khi ký</strong></p>

<p align="center">
  <img alt="Frontend: React" src="https://img.shields.io/badge/Frontend-React-149eca?logo=react&amp;logoColor=white">
  <img alt="Language: TypeScript" src="https://img.shields.io/badge/Language-TypeScript-3178c6?logo=typescript&amp;logoColor=white">
  <img alt="Backend: Python 3.10+" src="https://img.shields.io/badge/Backend-Python%203.10%2B-3776ab?logo=python&amp;logoColor=white">
  <img alt="API: FastAPI" src="https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&amp;logoColor=white">
</p>

---

## Tổng quan

DocAI tập trung vào việc giúp người dùng rà soát hợp đồng dài trước khi ký.
Hệ thống hướng tới trích xuất các bên, mốc thời gian và điều khoản quan trọng,
kèm nội dung gốc cùng trang nguồn để người dùng đối chiếu. DocAI hỗ trợ việc
đọc và tìm thông tin; không thay thế tư vấn pháp lý hay quyết định của người ký.

## Mục lục

- [Phạm vi sản phẩm](#phạm-vi-sản-phẩm)
- [Hai hướng xử lý](#hai-hướng-xử-lý)
- [Datasets](#datasets)
- [Chạy cục bộ](#chạy-cục-bộ)
- [Tài liệu nghiên cứu](#tài-liệu-nghiên-cứu)

## Phạm vi sản phẩm

Đầu vào là hợp đồng nhiều trang. Kết quả hướng tới danh sách điều khoản có tên,
nội dung trích dẫn và trang nguồn. Người dùng kiểm tra nội dung trên hợp đồng
gốc trước khi đưa ra quyết định.

| Hạng mục | Nội dung |
| --- | --- |
| Trích xuất | Các bên, ngày hiệu lực, thời hạn, gia hạn, chấm dứt, thanh toán và các nhóm điều khoản được chọn |
| Bằng chứng | Nội dung gốc và số trang khi pipeline cung cấp được nguồn tương ứng |
| Rà soát | Hiển thị kết quả để người dùng đối chiếu; không tự kết luận hợp đồng an toàn hay rủi ro |

## Hai hướng xử lý

Track A tách xử lý thành layout, OCR và trích xuất điều khoản. Track B đưa tài
liệu cùng chỉ dẫn vào mô hình thị giác-ngôn ngữ rồi chuẩn hóa kết quả. Cả hai
hướng dùng chung ranh giới đầu ra và phải giữ liên kết tới nội dung nguồn.

| Hướng | Luồng xử lý |
| --- | --- |
| **Track A · Classic** | Layout → OCR → trích xuất clause |
| **Track B · VLM** | Tài liệu + chỉ dẫn → mô hình thị giác-ngôn ngữ → kết quả có cấu trúc |

## Datasets

| STT | Dataset | Phân loại | Nội dung |
| --- | --- | --- | --- |
| 1 | [CUAD v1](https://huggingface.co/datasets/theatticusproject/cuad/tree/main/CUAD_v1) | Hợp đồng | Hợp đồng thương mại với nhãn đoạn văn bản thuộc 41 nhóm điều khoản. |

Dữ liệu thô không được lưu trong Git. Xem [data/raw/README.md](data/raw/README.md)
để biết cấu trúc dataset hiện có.

## Chạy cục bộ

### Backend

Yêu cầu Python 3.10 trở lên. Từ thư mục gốc:

~~~powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e ".[api]"
uvicorn docai.api:app --reload --host 127.0.0.1 --port 8000
~~~

### Frontend

Yêu cầu Node.js 18 trở lên. Trong terminal khác:

~~~powershell
cd frontend
npm install
npm run dev
~~~

\n