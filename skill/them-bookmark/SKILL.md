---
name: them-bookmark
description: >-
  Thêm bookmark hay từ internet (bài viết, tài liệu, video về AI) hoặc thêm tóm tắt một
  buổi học vào tab "Học liệu" của cẩm nang https://luonghongphu.github.io/cam-nang-ai
  (file hoc-lieu.md). Đọc link, tóm tắt 3–5 ý, gắn nhãn chủ đề, ghi nguồn, lọc bỏ thông tin
  nội bộ, cho Phú xem rồi mới đẩy lên GitHub. Dùng khi Phú gõ /them-bookmark, dán khối
  "/them-bookmark ..." chép từ nút "Chép để gửi Claude" trên trang, nói "lưu bookmark này",
  "thêm link này vào học liệu", "thêm buổi học vào học liệu".
---

# Thêm bookmark / buổi học vào tab Học liệu

- Repo: `https://github.com/luonghongphu/cam-nang-ai` · Trang: `https://luonghongphu.github.io/cam-nang-ai/#hoc-lieu`
- File cần sửa: `hoc-lieu.md`. Cú pháp các khối xem `CLAUDE.md` trong repo.
- Bản sao làm việc trên máy: `~/Claude Code/cam-nang-ai` nếu có, không thì `~/.cam-nang-ai`.

## Đầu vào

Phú có thể đưa vào theo 3 dạng:

1. `/them-bookmark <link> <vì sao hay>`: một link.
2. Một khối chép từ nút "Chép để gửi Claude" trên trang. Mỗi dòng có dạng `- link | tiêu đề | chủ đề | vì sao hay`, và các ô có thể để trống.
3. "Thêm buổi học …" kèm tài liệu hoặc recap: viết thành bài học ở Phần A (xem mục cuối).

## Quy trình

1. **Đồng bộ repo.** Đặt `CAMNANG_DIR` vào bản sao làm việc trên máy (xem đường dẫn ở trên) rồi chạy `bash <skill>/scripts/sync.sh`.
2. **Đọc từng link thật** bằng công cụ đọc web. Không đọc được (trang cần đăng nhập, lỗi) thì nói rõ, và chỉ lưu link kèm câu "vì sao hay" của Phú, ghi `nguon: … · chưa đọc được nội dung`. **Không đoán nội dung.**
3. **Viết khối bookmark**, đặt ngay dưới khối ```` ```bookmark-nhanh ```` trong Phần B (bài mới nằm trên):

   ````
   ### <Tiêu đề bài (tên nguồn)>

   ```bookmark
   link: <url gốc, bỏ đuôi utm_...>
   nguon: <Tên trang> · <chính thống | cộng đồng | video>
   ngay-luu: <dd/mm/yyyy hôm nay>
   chu-de: <2–3 nhãn, phân cách dấu phẩy, dùng lại nhãn đã có nếu hợp>
   vi-sao: <câu của Phú; nếu Phú không ghi thì viết 1 câu vì sao bài hữu ích cho người làm SEO/marketing>
   - <ý 1>
   - <ý 2>
   - <ý 3 (tối đa 5 ý, mỗi ý một câu, tiếng Việt đời thường, thuật ngữ thì giải thích ngay)>
   ```
   ````

   - Tóm tắt phải ngắn hơn hẳn bài gốc và viết bằng lời của mình. Không chép nguyên đoạn, chỉ trích tối đa 1 câu dưới 15 chữ (để tôn trọng bản quyền).
   - Nguồn cộng đồng (blog cá nhân, video, mạng xã hội) thì ghi rõ "cộng đồng". Nếu bài nêu giá, giới hạn hay tính năng thì đối chiếu với trang chính thức và ghi lại kết quả đối chiếu.
   - Link đã có trong file thì không thêm lần nữa, chỉ báo cho Phú biết.
4. **Lọc thông tin nội bộ** trước khi lưu. Trang này **công khai** nên không đưa lên: tên khách hàng, số liệu nội bộ, công cụ hay tài liệu nội bộ của công ty, link Google Drive/Docs riêng, ảnh chụp màn hình nội bộ. Nếu link là tài liệu nội bộ thì không thêm, và báo cho Phú.
5. **Cập nhật dòng** `Cập nhật lần cuối: <ngày hôm nay>` ở đầu `hoc-lieu.md`.
6. **Cho Phú xem trước:** gửi lại các khối đã viết (hoặc mở trang thử trên máy) và hỏi "Đẩy lên trang chứ?". **Chỉ đẩy khi Phú đồng ý.**
7. **Đẩy lên:** chạy `bash <skill>/scripts/publish.sh "hoc-lieu: them bookmark <tên ngắn>"` (vẫn đặt `CAMNANG_DIR` như ở bước 1). Trang tự cập nhật sau khoảng 1–2 phút.
8. **Báo cáo:** đã thêm những bookmark nào, mỗi cái gắn nhãn gì, kèm link `https://luonghongphu.github.io/cam-nang-ai/#hoc-lieu`. Nhắc Phú bấm "Xoá các mục lưu nhanh" trên trang cho những mục đã đưa lên.

## Thêm một buổi học (Phần A)

- Thêm vào cuối Phần A, trước phần `## Phần B`, theo khuôn của buổi học 10/12/2026: một mục `###` giới thiệu buổi học, sau đó mỗi chủ đề là một bài `### A.n.` có khối `bai-hoc`.
  - Khối `bai-hoc` gồm: `id:` duy nhất bắt đầu bằng `hl-`, `cap: hl`, `nhan: Buổi học dd/mm`, `thoi-gian:` và `nho:`.
  - Mỗi bài có thêm `thu-ngay` và `trac-nghiem`. Cuối buổi học có bảng kiểm chứng (Đúng / Đã cũ / Sai / Chưa kiểm chứng được, kèm link nguồn).
- **Bắt buộc lọc nội bộ** như bước 4. Không ghi tên người dạy hay tên công ty nếu Phú chưa đồng ý.
- **Không đổi `id:`** của bài cũ, vì tiến độ học được lưu theo id.
