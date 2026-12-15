# Repo: cam-nang-ai

Web app tĩnh 5 tab cho người non-tech (Claude, AI/Agent/Tin tức, Codex, Antigravity, Học liệu).

- `index.html`: khung, tự fetch các file nội dung .md và render bằng marked (CDN).
- Nội dung mỗi tab: `tab-claude.md`, `ai-agent.md`, `codex.md`, `antigravity.md`, `hoc-lieu.md`.
  KHÔNG đặt tên file là `claude.md` vì trên macOS trùng với `CLAUDE.md`.
- Sơ đồ: marker `::diagram:TÊN::` trong file .md, index.html thay bằng SVG.
- Deploy: GitHub Pages (main/root) -> https://luonghongphu.github.io/cam-nang-ai/
- Cập nhật nội dung: `skill/capnhat-cam-nang` (lệnh /capnhat-cam-nang).

Khi sửa nội dung: giữ nguyên marker `::diagram:...::` và dòng "Cập nhật lần cuối".

## Khối bài học (tab Claude, từ 12/2026)
Viết trong .md bằng khối code có tên; index.html tự biến thành giao diện:
- ```bai-hoc``` ngay dưới tiêu đề ###: `id:` (duy nhất, KHÔNG đổi vì tiến độ người học lưu theo id),
  `cap:` (1/2/3), `thoi-gian:`, `nho:` (tóm tắt 30 giây, 1 dòng, cho phép **đậm**). Số "Bài n/N" tự đánh.
- ```thu-ngay```: mô tả, dòng `---`, rồi câu lệnh mẫu (có nút sao chép).
- ```trac-nghiem```: `? câu hỏi`, `- đáp án sai`, `+ đáp án đúng`, `> giải thích`; cách câu bằng dòng trống.
- ```soan-prompt``` (khung soạn prompt 6 phần), ```thuc-hanh``` (`id:`, `cap:`, `tieu-de:`, `mo-ta:`,
  `do-thoi-gian: co`, các bước `- ...`), ```lo-trinh``` (mỗi dòng `cấp | tên | ghi chú`).
- ```the-on```: mỗi dòng `Thuật ngữ | giải thích` (thẻ ôn lặp lại ngắt quãng 1-2-4-7-15 ngày).
- `cap: on` = nhóm Ôn tập; ```thuc-hanh``` có thể thêm `nhan:` để đổi nhãn (vd "Thử thách 7 ngày").
- Sơ đồ mới: `token` (kéo thả), `context`, `modelpick`, `limit`, `pms`, `mcpflow`, `deploy`, `scriptai`, `folders`.
Khi cập nhật nội dung: giữ nguyên các khối này; nếu sửa thông tin trong bài thì sửa luôn tóm tắt/câu hỏi cho khớp.

## Tab Học liệu (`hoc-lieu.md`, dạng thư viện thẻ từ 13/12/2026)
Thư viện học liệu cá nhân. Thêm/sửa bằng skill `skill/them-bookmark` (lệnh /them-bookmark), KHÔNG dùng /capnhat-cam-nang.
- **Mỗi mục = một tiêu đề `##` + một khối ```hoc-lieu-muc```** ngay dưới (`id`, `loai` buoi-hoc|video|bookmark|tai-lieu,
  `thu-muc`, `tieu-de`, `mo-ta`, `ngay` dd/mm/yyyy, `chu-de`, `link`, tuỳ chọn `an: co`). Có khối này thì trang hiện dạng
  thư viện: thanh thư mục, tìm kiếm, sắp xếp, lọc chủ đề, thẻ; bấm thẻ mở trang chi tiết (`#hoc-lieu::m-<id>`).
  Mọi thứ trước `##` đầu tiên nằm trong "Về trang này". Không đổi `id:` (tiến độ, ghim, ghi chú lưu theo id).
- Bài học của buổi học: `bai-hoc` với `cap: hl`, `id:` bắt đầu `hl-`, có thêm `nhan:` (vd `nhan: Buổi học 10/12`).
  Trong một mục chỉ dùng `###` trở xuống.
- Video bài giảng (`loai: video`, `thu-muc: Video bài giảng`): bài `### Vn.k.` với `bai-hoc` `cap: hl`, `nhan: Video <tên>`.
  Ảnh minh hoạ lưu trong `anh/` (jpg, rộng 960px, dưới 200KB), chèn `![mô tả](anh/ten.jpg)`; CSS đã co ảnh vừa khung.
  Thêm/tóm tắt video bằng skill `/tom-tat-video` (có script tự soát `kiem_tra.py`).
- ```so-do``` (sơ đồ tự vẽ, hàm `mkSoDo` trong index.html): `kieu: luong|vong|hai-ben`, `tieu-de:`, `giua:`, các dòng
  `- Tiêu đề | dòng phụ` (`*` đầu dòng = tô nổi bật); `hai-ben` dùng `trai:` / `phai:` + các dòng `- ý`. Tự xếp dọc khi khung < 480px.
- `anh: anh/<bia>.jpg` trong `hoc-lieu-muc` = ảnh bìa trên thẻ thư viện (16:9, rộng 640px). Không có thì trang tự vẽ bìa theo loại.
- `nguon: <tên nguồn>` trong `hoc-lieu-muc` (cùng `link:`) = dòng "Nguồn tóm tắt" có link ở đầu trang chi tiết (hàm `mkSrc`).
- Mỗi bài học (`bai-hoc`) nên có ít nhất 1 khối `so-do`. Soát bằng `python3 ~/.claude/skills/tom-tat-video/scripts/kiem_tra.py <repo> --muc <id>`.
- ```bookmark``` trong mục: `link:`, `nguon:`, `ngay-luu:`, `chu-de:`, `vi-sao:`, rồi các ý `- ...`.
- ```bookmark-nhanh``` (khối rỗng, đặt trước `##` đầu tiên): form "+ Thêm học liệu" lưu vào localStorage (`camnang-bookmark-nhanh`).
- Sửa trên trang (tên, mô tả, thư mục, chủ đề, ẩn, ghim, đã đọc, ghi chú) lưu ở localStorage `camnang-hoclieu-sua`;
  nút "Chép để gửi Claude" xuất `/them-bookmark` gồm dòng `- id: … | tieu-de: …` và bookmark lưu nhanh `- link | tiêu đề | chủ đề | vì sao | thư mục`.
- Trang công khai: không đưa thông tin nội bộ công ty, tên khách, số liệu nội bộ, link Drive riêng.
