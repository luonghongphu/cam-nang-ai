# Repo: cam-nang-ai

Web app tĩnh 4 tab cho người non-tech (Claude, AI/Agent/Tin tức, Codex, Antigravity).

- `index.html`: khung, tự fetch các file nội dung .md và render bằng marked (CDN).
- Nội dung mỗi tab: `tab-claude.md`, `ai-agent.md`, `codex.md`, `antigravity.md`.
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
