# Nhật ký DocAI và bàn giao phiên sau

Tài liệu này ghi lại **những gì đã kiểm chứng trong repo** và việc còn phải làm.
Mốc kiểm tra: **02/12/2026 (Asia/Bangkok)**. Trước khi tiếp tục, đọc
[AGENTS.md](AGENTS.md), [README.md](README.md),
[kiến trúc](docs/architecture.md) và các task plan; kiểm tra lại Git và source vì
trạng thái dưới đây chỉ là ảnh chụp tại thời điểm ghi.

## 02/12/2026 — product framing và README

- Viết lại `README.md` theo mục đích kiểm tra hóa đơn trước thanh toán và hợp
  đồng trước ký. Bỏ status badge, cây repo dài, API/test và mục bàn giao; đặt
  mục lục sau phần giới thiệu; giữ phạm vi, hai hướng xử lý, danh sách dataset
  và lệnh chạy local.
- Sửa `frontend/banner.svg`: bỏ dòng tagline bên dưới logo, căn lại logo và
  chuyển chữ DocAI sang màu trắng xanh. Đồng bộ mô tả trong `pyproject.toml` và
  metadata của `frontend/index.html`.
- Theo yêu cầu tiếp theo, rút chiều cao banner từ 360 xuống 220, rồi xuống 150
  để đưa tagline
  sát logo hơn; bỏ link Paper/Frontend khỏi đầu README cho tới khi người dùng
  sẵn sàng thêm lại; đổi dòng công nghệ thành badge theo nhóm giống mẫu ảnh.
- Thêm `/references/` vào `.gitignore`; sửa exception dữ liệu thô thành đúng
  tên `data/raw/README.md`. Thư mục `references/` còn trên máy và không được
  đưa vào Git.
- Tên remote hiện là `docai-pipeline-benchmark`; khuyến nghị đổi sang
  `docai-document-review` để khớp định vị sản phẩm. Chưa đổi tên repository
  trên GitHub hay remote URL.
- **Việc tiếp theo:** dọn dẹp và kiểm kê `data/raw/` theo yêu cầu người dùng.
  Chưa xóa, di chuyển hay giải nén dữ liệu trong task này.

## Việc đã có trong lịch sử Git

- `ca6bb85` (21/11/2026): tổ chức lại thành một package `src/docai/` với hai
  workspace Track A và Track B. Đây là thay đổi cấu trúc, chưa phải inference.
- `62f0a23` (21/11/2026): hợp nhất tài liệu kiến trúc và task plan. Plan mô tả
  các gate và việc dự kiến, không chứng minh tính năng đã chạy.
- `a36f58f` (23/11/2026): chỉnh banner frontend. Đây là `HEAD` của nhánh
  `refactor/flatten-structure` tại mốc kiểm tra; ref cục bộ `origin/main` cũng
  trỏ tới commit này. Nhánh `main` cục bộ ở `93f888c`, sau ref đó bốn commit.
  Cần kiểm tra lại remote trước khi kết luận trạng thái push hiện tại.

## 02/12/2026 — việc đang ở working tree, chưa commit

- Ở bản cấu hình ban đầu, `download_datasets.py` (untracked) tải **CORD v2** và
  thư mục **CUAD v1** từ Hugging Face vào `data/raw/`; CORD v1 đã bỏ khỏi danh
  sách. DOCILE được bổ sung sau trong mục cập nhật bên dưới. Script chưa tạo
  manifest/checksum và chưa được chạy.
- `docs/papers.md` (untracked)
  ghi paper, repo và hướng tái hiện rồi cải tiến cho hai bài toán Invoice/Receipt
  và Contract trên cả Track A/B. Danh mục dữ liệu và cách xin quyền DOCILE nằm
  ở `data/raw/README.md`. Các hướng này chưa phải model được chọn hay kết quả
  benchmark của DocAI.
- `README.md` (modified) liệt kê các dataset và liên kết tới tài liệu paper.
  `references/` (untracked) chứa mã DOCILE tham khảo;
  sự hiện diện của mã tải không đồng nghĩa đã có dataset.
- `data/raw/` có các thư mục `invoice/`, `contract/` và bốn ZIP mang tên
  `MC-OCR 2021.zip`, `SROIE_test_gt_task_3.zip`,
  `SROIE_test_images_task_3.zip`,
  `SROIE2019-20261202T013313Z-1-001.zip`. Đã xem tên file ở gốc và danh sách
  entry/đuôi file trong ZIP, **chưa đọc annotation**; chưa xác minh nguồn,
  quyền dùng, checksum, release hoặc split.
  CORD v2, CUAD v1 và DOCILE chưa được xác nhận có trong `data/raw/`.
- Tạo `CHANGELOG.md` này để bàn giao. File này cũng chưa commit ở mốc viết.
- Thêm `data/raw/README.md` để tóm tắt hai nhóm dataset, cấu trúc và mục đích;
  mở ngoại lệ `.gitignore` cho đúng file hướng dẫn, giữ raw payload bị ignore.
  Danh sách file trong các ZIP SROIE/MC-OCR đã được xem ở mức metadata; chưa
  giải nén, đọc annotation hay xác minh checksum/license/split.

## 02/12/2026 — điều chỉnh thứ tự nghiên cứu Track B, chưa commit

- Người dùng **chưa chọn model/checkpoint/kích thước**. Bỏ yêu cầu bắt đầu với
  Qwen2.5-VL-3B-Instruct trong [plan Track B](docs/tasks/track-b.md); checkpoint
  này chỉ còn là ví dụ kỹ thuật có điều kiện, không phải default. Đã đối chiếu
  model card chính thức: có các thế hệ nhận ảnh mới hơn như Qwen3-VL, Qwen3.5
  và Qwen3.8; tên mới hơn không chứng minh phù hợp DocAI hơn.
- **B4:** nghiên cứu/shortlist → đánh giá từng pretrained model với verified
  validation GT → chọn baseline theo domain. Có thể thử voting ensemble sau
  baseline và so với best single model; agreement không thay ground truth.
  Invoice fields và Contract clauses/evidence có protocol riêng; test giữ kín
  khi chọn model/prompt/weights/thresholds.
- **B11:** giữ kế hoạch QLoRA và audit MC-OCR để dùng khi cần; chỉ mở sau B4
  baseline decision, error analysis và các data/license/resource gates.
  Không bắt buộc fine-tune hoặc ensemble. Model vẫn `NOT SELECTED`; mọi run
  inference/voting/training/evaluation vẫn `NOT RUN`, runtime vẫn `SCAFFOLD`.
- **Việc tiếp theo:** primary owner B hỗ trợ nghiên cứu/ghi nguồn và shortlist
  để người dùng cân nhắc; A review protocol/decision. Tiếp tục D1–D7 và RE1–RE3
  theo plan trước real comparison. Chưa dùng model, đọc thêm raw dataset,
  tải weights/data, gọi paid API/GPU, commit hoặc push trong lần cập nhật này.
- **Validation:** thay đổi tài liệu; kiểm tra UTF-8, local links/anchor B11 và
  whitespace diff. Không có runtime test hoặc benchmark từ lần cập nhật này.

## 02/12/2026 — cấu hình tải DocILE, chưa commit

- Người dùng đã nhận access token từ trang xác nhận form. Token được lưu trong
  `.env` cục bộ đã bị Git ignore; không ghi giá trị token vào source, docs,
  terminal output hay nhật ký. Token không nằm trong Git index.
- Downloader chỉ được cấu hình; token hiện đọc thành công từ `.env` cục bộ,
  file này bị Git ignore và không được track. Giá trị token không được ghi vào
  log.
- README upstream ghi tên gói train/validation là `annotated-trainval`, còn
  phần help của `references/docile-main/download_dataset.sh` lại ghi
  `labeled-trainval`. Lần tải thử bằng tên từ help trả HTTP 404. Đã sửa mặc
  định thành `annotated-trainval` theo README upstream. Lệnh
  `python .\download_datasets.py --docile-only` tải riêng
  `annotated-trainval.zip` vào `data/raw/docile/`. `synthetic` có thể chọn tường
  minh; test và nhiều chunk unlabeled không được bật mặc định.
- ZIP được giữ nguyên và file đích có sẵn được giữ lại. Downloader không in
  URL/token. Lần thử tải nhận HTTP 404; downloader xóa file `.part` dở dang.
  Chưa có archive DOCILE tải thành công.

## Hiện trạng sản phẩm và nghiên cứu

- `/health` có implementation. Hai route `/parse/classic` và `/parse/vlm` trả
  `501`; Track A/B inference vẫn `SCAFFOLD`, model/checkpoint `NOT SELECTED`.
- Shared schema/config là `BASELINE`; frontend có khung giao diện, chưa có
  extraction thật. Risk mới có type/output envelope, chưa có rule runtime;
  Contract span/evidence semantics chưa chốt.
- Chưa có ground truth/split được xác minh, real model output hoặc benchmark.
  A0, B0, D0 là **audit snapshot `PASS`** trong plan, không phải pipeline hay
  data acquisition `PASS`. Xem trạng thái task cụ thể trong
  [kế hoạch chung](docs/tasks/shared.md), [Track A](docs/tasks/track-a.md),
  [Track B](docs/tasks/track-b.md).

## Bàn giao: thứ tự việc tiếp theo

1. **Bảo toàn working tree:** chạy `git branch --show-current` và
   `git status --short --branch`; review diff và các file untracked trước khi
   stage/commit. Không suy ra file đã lên remote từ nhật ký này. Primary owner
   của thay đổi dataset/docs cần rà lại script, đường dẫn và nguồn trước khi
   phát hành. Theo [AGENTS.md](AGENTS.md), không commit trực tiếp vào `main`.
2. **D1 — acquisition/license plan** (`NOT STARTED`; owner B, reviewer A):
   xác minh nguồn, release, license, access, annotation/split và cách tải của
   từng candidate; ghi quyết định `ELIGIBLE`/`INELIGIBLE`/`NEEDS REVIEW` và
    ngày kiểm tra. DOCILE access token đã được cấp qua form; điều khoản sử dụng
   vẫn cần xác minh. Không đưa token vào Git/log. Danh sách paper hoặc script
   tải không làm D1 `PASS`.
3. **D2 — raw manifest/integrity** (`BLOCKED` cho tới D1 `PASS` và quyền tải
   từng dataset được duyệt; owner B, reviewer A): kiểm kê cả ZIP đang có, giữ
   raw data ngoài Git, ghi source/version/relative path/size/checksum và kiểm
   tra lại checksum. Sau đó D3 kiểm kê chất lượng, D4 mapping annotation, D5
   khóa split, D6 processed-data contract, D7 quality report theo dependency
   trong plan. Không dùng test split để chọn model/prompt/threshold.
4. **G1 — proposal shared contract**: A1 (owner A, B review), B1 (owner B,
   A review), PE1 và PE10 (B điều phối, A review) cần chốt input/output/error,
   evidence và risk semantics cho cả Invoice/Receipt lẫn Contract. D1 có thể
   chạy song song. Chỉ sửa shared schema/API sau cross-owner review; đồng bộ
   `src/docai/shared/schema.py` với `frontend/src/types/document.ts`.
5. **Sau G1:** A8/B9 runner contract dùng fixture để qua G2; PE3/PE4 và phần
   API của PE8 cho G3; UI/E2E G4 cần chỉ định React primary owner và reviewer
   trước PE2/PE5–PE7. Fixture chỉ kiểm tra hành vi deterministic, không chứng
   minh inference. Research RE1 cần D3–D5 và PE1; RE2/RE3 và G5/G6 chờ
   ground truth, quyền dùng dữ liệu/model và real runs theo plan.

## Kiểm tra và giới hạn của lần ghi nhật ký

- Đã đối chiếu `git log`, `git branch -vv`, `git status`, README, plan,
  `download_datasets.py`, `src/docai/api.py` và source Track A/B.
- **NOT RUN:** test/inference/benchmark và script tải dữ liệu; đây là thay đổi
  tài liệu. Không dùng model, dataset payload, paid API hoặc GPU trong lần ghi.
- File ZIP có mặt cục bộ không được xem là dataset hợp lệ. Không đưa raw data,
  checkpoint, token hay response nhạy cảm vào Git hoặc nhật ký.

## 02/12/2026 — phạm vi hợp đồng và kết quả kiểm kê dữ liệu

Người dùng xác định hợp đồng dài trước khi ký là phạm vi sản phẩm. Các mô tả
hoạt động, hướng nghiên cứu và giao diện hiện tại đã được chỉnh theo một domain
này. Các ghi chép Invoice/Receipt trước mục này là lịch sử tại thời điểm đó,
không còn là roadmap hoạt động.

- Sửa README, AGENTS, architecture, task plans, papers, package metadata và
  metadata HTML để chỉ mô tả bài toán rà soát hợp đồng.
- Frontend bỏ route và trang Invoice; Home, Contract, Research và banner chỉ
  mô tả tìm clause cùng trang nguồn. Track B prompt/CLI giới hạn ở hợp đồng.
  Fixture/schema example hiện dùng contract clause.
- Xóa `notebooks/01-eda.ipynb` vì notebook còn import `docai.core` và
  `docai.data`, không khớp package hiện tại; không còn liên kết tới notebook.
- Kế hoạch OCR voting chỉ còn là candidate có điều kiện cho hợp đồng và đang
  BLOCKED vì CUAD không cung cấp OCR ground truth cho ảnh render. Kế hoạch
  QLoRA Invoice đã bị bỏ khỏi roadmap hoạt động.
- Chưa đổi shared schema, API semantics hoặc TypeScript mirror: schema vẫn có
  enum Invoice/Receipt và route parse vẫn mặc định Invoice nhưng trả 501.
  Theo AGENTS.md, xóa enum và đồng bộ ba bề mặt cần cross-owner review cùng
  compatibility decision. Đây là gate còn lại để gỡ support cũ.

### Kiểm kê raw data trước khi xóa

Đã xác nhận các target đều nằm dưới D:\\2-pp\\data\\raw và không có reparse
point. Tổng Invoice/Receipt raw là 7,091,738,436 bytes (~6.60 GiB):

- MC-OCR 2021.zip — 2,271,709,772 bytes.
- SROIE2019-20261202T013313Z-1-001.zip — 1,207,712,478 bytes.
- SROIE_test_images_task_3.zip — 164,689,414 bytes.
- SROIE_test_gt_task_3.zip — 88,569 bytes.
- cord-v2/ — 2,307,290,773 bytes.
- docile/ — 1,140,247,430 bytes.
- invoice/ — rỗng.

CUAD_v1/ (159,145,956 bytes) được giữ. data/raw/.cache (237,462 bytes) chỉ
chứa metadata Hugging Face của CUAD và cũng được giữ. data/processed/ chỉ có
.gitkeep. Tại thời điểm kiểm kê, dữ liệu Invoice/Receipt **chưa bị xóa**: lệnh
PowerShell đệ quy bị automatic approval review chặn với thông báo “blocked by
policy”. Không thử đường xóa thay thế sau khi bị chặn. Các file raw này vẫn còn
tại máy ở mốc đó;
chưa có dung lượng nào được giải phóng. Downloader tạm download_datasets.py đã
bỏ khỏi repo sau khi tải dataset.

### Handoff tại thời điểm kiểm kê

- Product scope: contract-only. CUAD v1 là dataset trong phạm vi; source terms,
  manifest, split và ground truth vẫn chưa được xác minh.
- Còn cần cross-owner review để đổi Python shared enum/API default và đồng bộ
  frontend TypeScript; không tự bỏ compatibility khi chưa có quyết định.
- Cần chỉ định React owner. Track A/B inference, model selection và evaluation
  vẫn SCAFFOLD / NOT SELECTED / NOT RUN.
- Chưa chạy test suite, inference, benchmark hoặc tải thêm data/weights; không
  gọi paid API/GPU, không commit hoặc push trong lần cập nhật này.

## 02/12/2026 — rà soát file dư và badge README

- Đổi bốn badge công nghệ trong `README.md` sang kiểu Shields mặc định để có
  chiều cao và chữ nhỏ như mẫu người dùng cung cấp.
- Bỏ `CODEOWNERS` vì các handle `@GITHUB_USER_A` và `@GITHUB_USER_B` chỉ là
  placeholder, không gán được reviewer GitHub thực tế. Quy tắc review chéo
  trong `AGENTS.md` vẫn cần được tuân thủ.
- Bỏ `requirements.txt` vì chỉ lặp dependency API đã định nghĩa trong
  `pyproject.toml`; bỏ `docker-compose.yml` vì README không còn dùng và lệnh
  build `COPY . .` có thể đưa `.env` cùng raw data vào image.
- Kiểm kê thêm: `GUIDE.md` (26.187 bytes) chứa hướng dẫn hai domain và link đã
  hỏng; `references/docile-main/` (1.564.185 bytes) là mã tham khảo DOCILE;
  `__pycache__/` ở gốc (1.996 bytes) chỉ chứa bytecode downloader cũ;
  `frontend/dist/` rỗng. Các mục này không có consumer trong source hiện tại.
- Automatic approval review chặn lệnh PowerShell xóa bốn mục local trên với
  lý do `blocked by policy`. Chúng vẫn còn trên máy; không thử cách xóa khác.
- Lần kiểm tra cuối cho thấy toàn bộ ZIP MC-OCR/SROIE và hai thư mục `cord-v2/`,
  `docile/` đã không còn ở `data/raw/`; hai thư mục rỗng `invoice/` và
  `contract/` cùng cache Hugging Face cũng không còn. `CUAD_v1/` vẫn có
  743 file, 159.145.956 bytes. Lệnh xóa của agent đều bị chặn nên sự thay đổi
  raw data xảy ra ngoài các lệnh đó; không kết luận dung lượng ổ đĩa đã được
  giải phóng nếu file được chuyển vào Recycle Bin.
- Giữ `.env` cục bộ chứa token đã được người dùng yêu cầu lưu, không ghi giá trị
  vào Git hoặc log. `.venv` và `frontend/node_modules/` là môi trường phụ thuộc
  đang dùng, không được phân loại là file dư.
- Validation: `git diff --check`; chưa chạy test suite, model, API trả phí/GPU,
  chưa commit hoặc push.
