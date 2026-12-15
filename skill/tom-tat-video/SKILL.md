---
name: tom-tat-video
description: >-
  Tóm tắt một video (link YouTube, link Google Drive hoặc file video/ghi âm trên máy) thành bài học
  trong tab "Học liệu" của cẩm nang https://luonghongphu.github.io/cam-nang-ai/#hoc-lieu: có ý nhớ 30 giây,
  tóm tắt kèm mốc phút, hình minh hoạ (ảnh cắt từ video / bảng / sơ đồ), bài tập Thử ngay, trắc nghiệm,
  thẻ ôn và bảng kiểm chứng. Máy làm phần nặng bằng script (lấy lời thoại, cắt ảnh, soát lỗi) để đỡ
  tốn token; cho Phú xem trước, chỉ đẩy lên khi Phú đồng ý. Dùng khi Phú gõ /tom-tat-video, "tóm tắt video
  này", "recap video", "tóm tắt buổi học trong file ghi hình", "đưa video này vào học liệu".
---

# Tóm tắt video → tab Học liệu

Script nằm ở `<skill>/scripts/` (`<skill>` = thư mục chứa file này). Repo cẩm nang: `CAMNANG_DIR` =
`~/Claude Code/cam-nang-ai` nếu có, không thì `~/.cam-nang-ai`. Thư mục tạm cho mỗi video: `TMP` =
một thư mục mới trong scratchpad của phiên (không để trong repo).

**Nguyên tắc tiết kiệm token:** việc máy làm được (tải, bóc lời, chia đoạn, cắt ảnh, soát khuôn, soát chép
nguyên văn) thì chạy script và chỉ đọc dòng kết quả ngắn của script. Claude chỉ làm phần cần hiểu: đọc lời thoại
một lần, viết nội dung, chọn mốc ảnh, kiểm chứng ý quan trọng.

## Đầu vào

`/tom-tat-video <link hoặc đường dẫn file> [vì sao xem] [ngắn | buổi học]`. Thiếu "vì sao xem" thì tự viết 1 câu
theo góc người làm SEO / marketing. Không rõ loại thì: dưới 20 phút và một chủ đề → **ngắn**; còn lại → **buổi học**.

## Quy trình

1. **Đồng bộ repo:** `CAMNANG_DIR=… bash ~/.claude/skills/them-bookmark/scripts/sync.sh`.
   Tìm link trong `hoc-lieu.md` (`grep`). Đã có thì báo Phú, dừng.
2. **Lấy lời thoại (máy làm):**
   - Link **Drive**: tải file về `TMP` bằng kết nối Google Drive (`download_file_content`), rồi coi như file trên máy.
     Không có quyền thì báo Phú bật quyền xem, dừng.
   - Chạy `python3 <skill>/scripts/lay_loi_thoai.py "<link|file>" --out "$TMP"`.
   - Mã thoát 4 (thiếu công cụ): **hỏi Phú** rồi chạy `bash <skill>/scripts/cai-dat.sh` (thêm `--whisper` cho file
     trên máy/Drive — nói rõ lần đầu tải model khoảng 1.6GB). Mã 5 (không có lời thoại): báo Phú, **không đoán nội dung**.
   - Đọc `thong-tin.json` + `loi-thoai.txt` **một lần, trực tiếp** — kể cả video dài 1–2 giờ. (Đã đo 15/12/2026:
     mỗi trợ lý phụ tốn ~70.000 token chỉ để khởi động, nên chia 3 trợ lý cho video 50 phút tốn gấp ~13 lần đọc thẳng.)
     Chỉ khi script tạo `phan-XX.txt` (lời thoại > ~45.000 token) mới giao mỗi phần cho một trợ lý phụ `model: "haiku"`
     lập dàn ý có mốc phút, rồi **dùng `grep` đối chiếu mọi con số, tên công cụ trong dàn ý với `loi-thoai.txt`**
     trước khi viết (trợ lý phụ hay đọc nhầm tên riêng).
   - Có `chuong` trong thông tin video thì dùng làm khung chia bài.
3. **Viết nội dung** vào cuối `hoc-lieu.md`, đúng cú pháp trong `CLAUDE.md` của repo và skill `them-bookmark`:
   - **Video (một chủ đề, kể cả dài):** `## <Tiêu đề (nguồn, video)>` → `hoc-lieu-muc` (`loai: video`,
     `id: vd-…`, `thu-muc: Video bài giảng`, `nguon: <Kênh> · <tên video> (YouTube, tháng/năm)` → hiện thành dòng
     "Nguồn tóm tắt" có link ở đầu bài, `anh: anh/bia-…jpg`) → `bookmark` (3–5 ý, `nguon: <kênh> (<nơi đăng, tháng/năm quay, độ dài>) ·
     video · <chính thống nếu kênh chính chủ, không thì cộng đồng>`) → đoạn mở đầu (+ bảng tổng quan nếu hợp) → các bài
     `### Vn.k.` + `bai-hoc` (`id: hl-…`, `cap: hl`, `nhan: Video <tên ngắn>`). `n` = số thứ tự video trong file
     (đếm các `### V…` đã có, video đầu là V1). Video dưới 10 phút: 1 bài là đủ.
   - **Buổi học đã dự (nhiều chủ đề, ghi hình buổi training):** `## Buổi …` → `hoc-lieu-muc` (`loai: buoi-hoc`,
     `thu-muc: Buổi học đã dự`, `nguon: <buổi gì, ngày, thời lượng>`) → đoạn mở đầu → mỗi chủ đề một `### X.n.` + `bai-hoc` (`nhan: Buổi học dd/mm`).
     Chữ cái X = chữ kế tiếp sau buổi cuối trong file (A đã dùng → B…).
   - Mục cuối luôn là `### … Kiểm chứng các ý trong video` (không cần `bai-hoc`). Không thêm `##` nào khác trong mục.
   - **Phần thân mỗi bài:**
     1. `nho:` 1–2 câu, chữ khoá in **đậm**.
     2. Tóm tắt bằng lời mình, tiếng Việt đời thường, thuật ngữ giải thích ngay trong ngoặc; ghi mốc `(phút mm:ss)`
        ở ý quan trọng; có ví dụ áp vào SEO / marketing (ghi rõ là ví dụ của mình, không gán cho người nói).
        Video cũ hơn 6 tháng: chủ động tìm mẹo nào đã cũ (model, tính năng, giá) và nói rõ ngay trong bài.
     3. **Mỗi bài ít nhất 1 sơ đồ tự vẽ** bằng khối `so-do` (Phú chốt 15/12/2026: ảnh chụp màn hình KHÔNG thay được
        sơ đồ — khó đọc, không "dễ hiểu"). Trang tự vẽ từ vài dòng chữ, tự đổi màu sáng/tối, tự xếp dọc trên điện thoại:
        ````
        ```so-do
        kieu: luong            (luong = các bước nối tiếp, 2–9 bước | vong = vòng lặp, 3–6 bước | hai-ben = so sánh)
        tieu-de: <chú thích dưới hình, 1 câu nói hình này cho thấy gì>
        giua: <chữ ở giữa vòng / trên mũi tên hai-ben, tuỳ chọn>
        - *Bước nổi bật | dòng phụ ngắn      (dấu * = tô màu tím: chỗ người phải duyệt / ý chính)
        - Bước thường | dòng phụ
        ```
        ```so-do
        kieu: hai-ben
        tieu-de: …
        trai: Cách cũ / phương án A
        - ý 1
        phai: *Cách nên dùng / phương án B
        - ý 1
        ```
        ````
        Mỗi ô dưới ~40 ký tự, dòng phụ dưới ~30 ký tự. Không vẽ sơ đồ trùng y nội dung một bảng ngay cạnh — chọn một.
        Sơ đồ có sẵn của trang (`::diagram:agentloop::`, `context`, `token`…) dùng được nếu đúng ý. Bảng và ảnh cắt từ
        video (bước 4) là phần **bổ sung**.
     4. `thu-ngay`: việc làm trong 5 phút + câu lệnh mẫu (dòng `---` ngăn hai phần).
     5. `trac-nghiem` 2–3 câu tình huống, mỗi câu đúng 1 đáp án `+`, có `>` giải thích.
     6. `the-on` 3–6 dòng `Thuật ngữ | giải thích 1 câu` — **một khối cho cả mục**, đặt cuối bài cuối (trang hiện
        dạng thẻ lật từng thẻ, nên trên trang chỉ thấy thuật ngữ đầu tiên là bình thường).
   - **Cuối mục:** bảng kiểm chứng các ý có số liệu / giá / tính năng / lời khuyên mạnh, đối chiếu trang chính thức:
     `Đúng / Đã cũ / Sai / Chưa kiểm chứng được` + link nguồn. Chỉ tra web cho các ý này, không tra tràn lan.
   - Nhãn `chu-de` không trùng tên loại (`Video`, `Bài viết`…) vì thẻ đã hiện loại sẵn.
   - Đủ mỗi bài 1 `thu-ngay` + 1 `trac-nghiem` (máy soát sẽ cảnh báo nếu thiếu).
   - Không chép nguyên văn lời nói; trích tối đa 1 câu dưới 15 chữ. Video tiếng Anh thì viết tiếng Việt.
   - Cập nhật dòng `Cập nhật lần cuối: <hôm nay>` ở đầu file.
4. **Ảnh bìa thẻ + ảnh minh hoạ (máy cắt, Claude chỉ nhìn 1 ảnh):**
   - Bìa thẻ thư viện (bắt buộc với video): `python3 <skill>/scripts/cat_anh.py "<link|file>" --bia bia-<ten> --repo "$CAMNANG_DIR"`
     rồi thêm dòng `anh: anh/bia-<ten>.jpg` vào khối `hoc-lieu-muc`.
   - Chọn 6–9 mốc ứng viên từ lời thoại (chỗ người nói chỉ vào slide, màn hình, sơ đồ, ví dụ trước/sau).
   - `python3 <skill>/scripts/cat_anh.py "<link|file>" --xem-nhanh <mốc…> --out "$TMP/khung"` → xem **một** ảnh
     `xem-nhanh.jpg` (lưới đánh số trái→phải) để chọn 1–2 khung đáng giá cho mỗi bài. Bỏ khung mặt người, khung mờ,
     khung có thông tin riêng tư. Ưu tiên slide, sơ đồ, màn hình thao tác.
   - `python3 <skill>/scripts/cat_anh.py "<link|file>" --cat <mốc>=<ten-khong-dau> … --repo "$CAMNANG_DIR"`
     → ảnh vào `anh/`, chèn `![mô tả rõ ảnh nói gì](anh/<ten>.jpg)` kèm 1 câu chú thích bên dưới (nguồn + mốc phút).
5. **Máy tự soát (bắt buộc, lặp đến khi sạch lỗi):**
   `python3 <skill>/scripts/kiem_tra.py "$CAMNANG_DIR" --muc <id> --loi-thoai "$TMP/loi-thoai.txt" --thong-tin "$TMP/thong-tin.json"`.
   Sửa hết **LỖI**; xem từng **CẢNH BÁO**, sửa nếu đúng.
6. **Claude tự soát phần máy không soát được** (đọc lại mục một lượt): ý nào không có trong lời thoại thì bỏ (chống bịa);
   đáp án trắc nghiệm đúng theo video; ví dụ SEO hợp lý; câu khó hiểu với người không rành kỹ thuật thì viết lại.
7. **Xem trước:** `CAMNANG_DIR=… bash <skill>/scripts/xem_truoc.sh`, mở `http://localhost:8765/#hoc-lieu` bằng
   trình duyệt trong app tại `http://localhost:8765/?v=<số bất kỳ>#hoc-lieu::m-<id>` (thêm `?v=` để khỏi dính bản cũ),
   kiểm: thẻ ngoài thư viện có ảnh bìa, sơ đồ vẽ ra (không còn khối ``` thô), ảnh tải được và **không tràn ngang** (`document.documentElement.scrollWidth <= innerWidth`), không còn khối
   ``` thô, trắc nghiệm và thẻ ôn hiện ra; thử thêm cỡ điện thoại (preset mobile) rồi trả về desktop. Gửi Phú link xem thử và hỏi
   **"Đẩy lên trang chứ?"**. Chỉ đẩy khi Phú đồng ý.
8. **Đẩy:** `CAMNANG_DIR=… bash ~/.claude/skills/them-bookmark/scripts/publish.sh "hoc-lieu: tom tat video <tên ngắn>"`.
9. **Dọn + báo cáo:** xoá `TMP` (video, âm thanh tạm). Báo: tên mục, số bài / ảnh / câu hỏi / thẻ ôn, ý nào chưa kiểm
   chứng được, cách lấy lời thoại (phụ đề người làm / tự động / Whisper — phụ đề tự động có thể sai tên riêng),
   link https://luonghongphu.github.io/cam-nang-ai/#hoc-lieu.

## Lọc (trang công khai)

Không đưa: tên khách hàng, số liệu nội bộ, công cụ / tài liệu nội bộ công ty, link Drive / Docs riêng, ảnh có thông tin
nội bộ, tên người dạy hay tên công ty khi Phú chưa đồng ý (video công khai trên YouTube thì ghi tên kênh bình thường).
Video kênh cộng đồng có quảng cáo khoá học / bộ kit: nhắc trung lập một câu, không chép link có đuôi utm.
Video từ Drive / file trên máy thường là tài liệu nội bộ: hỏi Phú trước khi ghi tên người, tên công ty.

## Không đổi

`id:` đã đăng không bao giờ đổi (tiến độ học, ghim, ghi chú lưu theo id).
