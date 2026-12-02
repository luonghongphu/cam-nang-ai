# Repo: cam-nang-ai

Web app tĩnh 4 tab cho người non-tech (Claude, AI/Agent/Tin tức, Codex, Antigravity).

- `index.html`: khung, tự fetch các file nội dung .md và render bằng marked (CDN).
- Nội dung mỗi tab: `tab-claude.md`, `ai-agent.md`, `codex.md`, `antigravity.md`.
  KHÔNG đặt tên file là `claude.md` vì trên macOS trùng với `CLAUDE.md`.
- Sơ đồ: marker `::diagram:TÊN::` trong file .md, index.html thay bằng SVG.
- Deploy: GitHub Pages (main/root) -> https://luonghongphu.github.io/cam-nang-ai/
- Cập nhật nội dung: `skill/capnhat-cam-nang` (lệnh /capnhat-cam-nang).

Khi sửa nội dung: giữ nguyên marker `::diagram:...::` và dòng "Cập nhật lần cuối".
