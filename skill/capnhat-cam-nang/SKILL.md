---
name: capnhat-cam-nang
description: >-
  Cập nhật nội dung "Cẩm nang Claude & AI" — web app 4 tab tại
  https://luonghongphu.github.io/cam-nang-ai (Claude, AI · Agent · Tin tức, Codex,
  Antigravity) — từ NGUỒN CHÍNH THỐNG cộng thêm mẹo/thủ thuật từ cộng đồng, rồi đẩy
  lên GitHub để trang tự cập nhật. Mỗi tab là một file Markdown riêng nên cập nhật
  được từng tab, rất nhẹ. Chạy được ở máy khác / tài khoản khác (cần git + gh đăng
  nhập tài khoản luonghongphu, và bật tìm kiếm web). Dùng khi người dùng gõ
  /capnhat-cam-nang, "cập nhật cẩm nang", "làm mới tab Codex", "cập nhật tab
  Antigravity", "cập nhật tin tức AI", "cập nhật tab Claude".
---

# Cập nhật Cẩm nang Claude & AI

Mục tiêu: làm mới một (hoặc nhiều) tab của web app cẩm nang bằng thông tin mới nhất
từ nguồn chính thống, có kèm mẹo cộng đồng, rồi đẩy lên GitHub để trang web tự cập nhật.

- Repo: `https://github.com/luonghongphu/cam-nang-ai`
- Trang web: `https://luonghongphu.github.io/cam-nang-ai/`
- Bản sao làm việc trên máy: `~/.cam-nang-ai` (script tự clone nếu chưa có)

## Bản đồ tab → file

| Mã tab | File | Nội dung |
| --- | --- | --- |
| `claude` | `tab-claude.md` | Mọi thứ về Claude: model, sản phẩm, gói, tính năng, prompt, MCP, skills, Claude Code, API |
| `ai` | `ai-agent.md` | AI/Agent nói chung, bản đồ các hãng model, tin tức, xu hướng |
| `codex` | `codex.md` | OpenAI Codex |
| `antigravity` | `antigravity.md` | Google Antigravity |

## Cách dùng

Người dùng gõ một trong các dạng:

- `/capnhat-cam-nang codex` — chỉ cập nhật tab Codex
- `/capnhat-cam-nang antigravity`
- `/capnhat-cam-nang claude`
- `/capnhat-cam-nang ai`
- `/capnhat-cam-nang all` — cập nhật cả 4 tab (tốn nhiều token, hỏi xác nhận trước)

Nếu người dùng không nêu tab, HỎI họ muốn cập nhật tab nào trước khi làm.

## Quy trình (làm đúng thứ tự)

1. **Báo token trước.** Nói ngắn gọn ước tính phần trăm hạn mức 5 giờ cho số tab sẽ
   cập nhật (mỗi tab thường vài phần trăm vì có tìm web), rồi mới làm. Với `all` phải
   hỏi xác nhận.

2. **Đồng bộ repo.** Chạy:
   ```
   bash <skill>/scripts/sync.sh
   ```
   Script này clone repo về `~/.cam-nang-ai` nếu chưa có, hoặc `git pull` nếu đã có.
   Nếu báo lỗi xác thực, nhắc người dùng đăng nhập `gh auth login` bằng tài khoản
   `luonghongphu` rồi chạy lại.

3. **Đọc file tab hiện tại** trong `~/.cam-nang-ai/<file>` để biết nội dung đang có.

4. **Tìm thông tin mới** bằng tìm kiếm web (BẬT web search). Với mỗi tab, ưu tiên các
   nguồn chính thống dưới đây; thêm 1–2 nguồn cộng đồng cho phần "Mẹo & khai thác từ
   cộng đồng". So với nội dung cũ để tìm thay đổi: giá, tên/phiên bản model, tính năng
   mới, thuật ngữ mới, tin tức mới.

   **Nguồn chính thống theo tab:**
   - `claude`: claude.com/pricing · docs.claude.com/en/docs/about-claude/models ·
     support.claude.com/en/articles/12138966-release-notes · anthropic.com/news ·
     platform.claude.com/docs · docs.claude.com/en/docs/claude-code
   - `ai`: anthropic.com/news · openai.com/news · blog.google · x.ai/news ·
     ai.meta.com · deepseek.com · mistral.ai/news · modelcontextprotocol.io
   - `codex`: github.com/openai/codex · learn.chatgpt.com/docs ·
     learn.chatgpt.com/docs/pricing · learn.chatgpt.com/codex/changelog · openai.com/news
   - `antigravity`: antigravity.google · antigravity.google/pricing ·
     developers.googleblog.com · blog.google

5. **Sửa file .md**, theo đúng các nguyên tắc sau:
   - CHỈ sửa chỗ thật sự có thay đổi, có nguồn. KHÔNG bịa. Không chắc thì ghi "cần
     kiểm tra trang chính thức" kèm link, không đoán số.
   - Giữ nguyên cấu trúc, các tiêu đề, và các marker sơ đồ dạng `::diagram:...::`
   - Khi thêm bài hay mục mới có quy trình / vòng lặp / so sánh: thêm 1 sơ đồ bằng khối `so-do` (trang tự vẽ, cú pháp ở
     mục "Sơ đồ minh hoạ" trong `~/.claude/skills/them-bookmark/SKILL.md` và trong `CLAUDE.md` của repo). Phú chốt
     15/12/2026: nội dung học phải có hình minh hoạ dễ hiểu, không chỉ chữ và bảng.
     (đừng xoá). Giữ văn phong đời thường cho người non-tech, không dùng emoji/icon.
   - Tab Claude có các khối bài học (```bai-hoc, ```thu-ngay, ```trac-nghiem,
     ```soan-prompt, ```thuc-hanh, ```lo-trinh, ```the-on): giữ nguyên, KHÔNG đổi `id:`. Nếu sửa thông tin
     trong một bài (giá, model, hạn mức…) thì sửa luôn dòng `nho:` và câu hỏi trắc nghiệm của bài đó
     cho khớp. Cú pháp xem CLAUDE.md trong repo.
   - Phần chính thống ghi rõ nguồn; phần cộng đồng phải ghi rõ "kinh nghiệm cộng đồng,
     không phải tài liệu chính thống".
   - Cập nhật dòng **"Cập nhật lần cuối: <ngày hôm nay>"** ở đầu file.
   - Sửa tối thiểu: thay đúng câu/số đã đổi, không viết lại cả đoạn không cần.

6. **Đẩy lên GitHub:**
   ```
   bash <skill>/scripts/publish.sh "capnhat tab <mã tab>: <tóm tắt thay đổi>"
   ```
   Script tự `git add/commit/push`. GitHub Pages sẽ tự deploy lại sau ~1–2 phút.

7. **Báo cáo** cho người dùng: tab nào đã đổi gì (gạch đầu dòng ngắn), và nhắc link
   `https://luonghongphu.github.io/cam-nang-ai/` (chờ ~1–2 phút để trang hiện bản mới).
   Nếu không tìm thấy thay đổi đáng kể, nói thẳng "không có gì mới đáng cập nhật" và
   chỉ cập nhật dòng ngày.

## Lưu ý

- Tab **Học liệu** (`hoc-lieu.md`) là kho cá nhân, KHÔNG cập nhật bằng skill này; dùng `/them-bookmark`.

- Web app tự đọc các file .md, không cần build. Chỉ cần sửa file .md và push là xong.
- Không đụng tới `index.html` trừ khi người dùng muốn đổi giao diện.
- Đây là bản sống chính; Google Doc gốc chỉ là bản lưu, không cần cập nhật theo.
