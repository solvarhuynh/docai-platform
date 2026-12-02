# Dữ liệu thô

## Hợp đồng

| Dataset | Nội dung và cấu trúc | Mục đích |
| --- | --- | --- |
| [CUAD v1](https://huggingface.co/datasets/theatticusproject/cuad/tree/main/CUAD_v1) | 510 hợp đồng thương mại, nhãn hơn 13.000 đoạn thuộc 41 loại điều khoản. Gồm PDF gốc, text, CUAD_v1.json dạng SQuAD, master_clauses.csv/xlsx và bảng nhãn. | Trích xuất clause theo nhóm điều khoản; giữ nội dung và annotation gốc để đối chiếu với hợp đồng. |

Trong máy hiện tại, CUAD v1 nằm ở CUAD_v1/. Dataset thô bị Git bỏ qua.
Raw files, processed data, ground truth đã xác minh và fixture là các loại dữ
liệu khác nhau; không dùng lẫn nhau.

Xem docs/papers.md để biết hướng nghiên cứu và docs/tasks/shared.md để biết
các bước xác minh license, manifest, split và ground truth.
