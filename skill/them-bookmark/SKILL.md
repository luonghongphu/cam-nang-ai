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

Phú có thể đưa vào theo 4 dạng:

1. `/them-bookmark <link> <vì sao hay>`: một link.
2. Một khối chép từ nút "Chép để gửi Claude" trên trang. Khối này có thể gồm 2 phần:
   - `Bookmark lưu nhanh cần đưa lên`: mỗi dòng `- link | tiêu đề | chủ đề | vì sao hay | thư mục`. Ô có thể để trống. Thư mục "Lưu nhanh" nghĩa là Phú chưa chọn, nên tự xếp vào thư mục hợp nhất.
   - `Sửa mục đã có (theo id)`: mỗi dòng `- id: <id> | tieu-de: … | mo-ta: … | thu-muc: … | chu-de: … | an: co`. Xem mục "Sửa mục đã có" bên dưới.
3. "Thêm buổi học …" hoặc "thêm video …" kèm tài liệu hoặc recap: viết thành một mục buổi học (xem mục cuối).
4. "Đổi tên / chuyển thư mục / sửa mô tả mục X": sửa khối `hoc-lieu-muc` của mục đó.

## Quy trình

1. **Đồng bộ repo.** Đặt `CAMNANG_DIR` vào bản sao làm việc trên máy (xem đường dẫn ở trên) rồi chạy `bash <skill>/scripts/sync.sh`.
2. **Đọc từng link thật** bằng công cụ đọc web. Không đọc được (trang cần đăng nhập, lỗi) thì nói rõ, và chỉ lưu link kèm câu "vì sao hay" của Phú, ghi `nguon: … · chưa đọc được nội dung`. **Không đoán nội dung.**
3. **Viết một mục mới** và thêm vào **cuối file**. Thứ tự trong file không quan trọng, vì trang tự sắp theo ngày. Mỗi mục là **một tiêu đề `##` + một khối `hoc-lieu-muc`** (thẻ hiện trong thư viện), rồi đến khối `bookmark`:

   ````
   ## <Tiêu đề bài (tên nguồn)>

   ```hoc-lieu-muc
   id: bm-<vài-chữ-không-dấu>   (duy nhất, KHÔNG đổi về sau)
   loai: bookmark               (bookmark | video | tai-lieu | buoi-hoc)
   thu-muc: <thư mục, dùng lại thư mục đã có nếu hợp: Bookmark hay, Buổi học đã dự…>
   tieu-de: <tên hiện trên thẻ>
   mo-ta: <1–2 câu, hiện 3 dòng trên thẻ>
   ngay: <dd/mm/yyyy hôm nay>
   chu-de: <2–3 nhãn, dùng lại nhãn đã có nếu hợp>
   link: <url gốc>
   nguon: <Tên trang/kênh> · <tên bài>   (hiện thành dòng "Nguồn tóm tắt" có link ở đầu bài)
   anh: anh/<bia>.jpg            (tuỳ chọn: ảnh bìa thẻ; không có thì trang tự vẽ bìa)
   ```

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

   - Bài viết dài có quy trình, vòng lặp hay so sánh thì thêm 1 sơ đồ `so-do` ngay sau khối `bookmark` (cú pháp ở
     mục "Sơ đồ minh hoạ" bên dưới). Bookmark ngắn 3–5 ý thì không bắt buộc.
   - **Video (YouTube, Drive, file trên máy) thì dùng skill `/tom-tat-video`** — có lời thoại, ảnh bìa, sơ đồ, bài tập.
   - Video YouTube thì đặt `loai: video`. Tài liệu PDF hay slide thì đặt `loai: tai-lieu`.
   - Tóm tắt phải ngắn hơn hẳn bài gốc và viết bằng lời của mình. Không chép nguyên đoạn, chỉ trích tối đa 1 câu dưới 15 chữ (để tôn trọng bản quyền).
   - Nguồn cộng đồng (blog cá nhân, video, mạng xã hội) thì ghi rõ "cộng đồng". Nếu bài nêu giá, giới hạn hay tính năng thì đối chiếu với trang chính thức và ghi lại kết quả đối chiếu.
   - Link đã có trong file thì không thêm lần nữa, chỉ báo cho Phú biết.
4. **Lọc thông tin nội bộ** trước khi lưu. Trang này **công khai** nên không đưa lên: tên khách hàng, số liệu nội bộ, công cụ hay tài liệu nội bộ của công ty, link Google Drive/Docs riêng, ảnh chụp màn hình nội bộ. Nếu link là tài liệu nội bộ thì không thêm, và báo cho Phú.
5. **Cập nhật dòng** `Cập nhật lần cuối: <ngày hôm nay>` ở đầu `hoc-lieu.md`.
5b. **Máy tự soát (bắt buộc, không tốn token):** `python3 ~/.claude/skills/tom-tat-video/scripts/kiem_tra.py "$CAMNANG_DIR" --muc <id>`.
   Sửa hết LỖI, xem từng CẢNH BÁO. Script soát khuôn khối, id trùng, sơ đồ, ảnh, dòng nguồn, thông tin nội bộ.
6. **Cho Phú xem trước:** gửi lại các khối đã viết (hoặc mở trang thử trên máy) và hỏi "Đẩy lên trang chứ?". **Chỉ đẩy khi Phú đồng ý.**
7. **Đẩy lên:** chạy `bash <skill>/scripts/publish.sh "hoc-lieu: them bookmark <tên ngắn>"` (vẫn đặt `CAMNANG_DIR` như ở bước 1). Trang tự cập nhật sau khoảng 1–2 phút.
8. **Báo cáo:** đã thêm những bookmark nào, mỗi cái gắn nhãn gì, kèm link `https://luonghongphu.github.io/cam-nang-ai/#hoc-lieu`. Nhắc Phú xoá các mục lưu nhanh đã đưa lên: trên thẻ đó bấm ⋯ → "Xoá khỏi máy này".

## Sửa mục đã có

- Tìm khối `hoc-lieu-muc` có đúng `id:`, rồi thay các trường được gửi (`tieu-de`, `mo-ta`, `thu-muc`, `chu-de`). Nếu đổi tên thì sửa cả tiêu đề `##` ngay trên cho khớp.
- Nếu có `an: co`, thêm dòng `an: co` vào khối `hoc-lieu-muc` (mục bị ẩn khỏi thư viện nhưng vẫn ở trong file). Muốn bỏ ẩn thì xoá dòng đó.
- **Không bao giờ đổi `id:`.** Tiến độ học, ghim và ghi chú trên máy Phú được lưu theo id.
- Báo cáo xong thì nhắc Phú: trên thẻ đã sửa, bấm ⋯ → Sửa… → "Về bản gốc" để xoá bản sửa tạm trong trình duyệt. Trang mới đã có sẵn nội dung đó.

## Thêm một buổi học hoặc video bài giảng

- Thêm vào cuối file, theo khuôn của buổi học 10/12/2026:
  - Một tiêu đề `## Buổi …` cùng khối `hoc-lieu-muc` (`loai: buoi-hoc` hoặc `video`, `thu-muc: Buổi học đã dự`).
  - Sau đó mỗi chủ đề là một bài `###` có khối `bai-hoc`. Đánh số bài theo buổi: buổi thứ 2 dùng B.1, B.2…; buổi thứ 3 dùng C.1…
  - Trong một mục **không dùng tiêu đề `##` nào khác**, vì mỗi `##` mở ra một mục mới.
  - Khối `bai-hoc` gồm: `id:` duy nhất bắt đầu bằng `hl-`, `cap: hl`, `nhan: Buổi học dd/mm`, `thoi-gian:` và `nho:`.
  - Mỗi bài có thêm `thu-ngay` và `trac-nghiem`, và **ít nhất 1 sơ đồ `so-do`** (Phú chốt 15/12/2026: bài học phải có
    hình minh hoạ dễ hiểu; bảng và ảnh chụp chỉ là phần bổ sung). `hoc-lieu-muc` của buổi có `nguon:` (buổi gì, ngày, thời lượng). Cuối buổi học có bảng kiểm chứng (Đúng / Đã cũ / Sai / Chưa kiểm chứng được, kèm link nguồn).
- **Bắt buộc lọc nội bộ** như bước 4. Không ghi tên người dạy hay tên công ty nếu Phú chưa đồng ý.
- **Không đổi `id:`** của bài cũ, vì tiến độ học được lưu theo id.

## Sơ đồ minh hoạ (khối `so-do`, trang tự vẽ)

Viết vài dòng chữ, trang tự vẽ sơ đồ đúng màu trang, tự đổi sáng/tối, tự xếp dọc trên điện thoại:

````
```so-do
kieu: luong            (luong = các bước nối tiếp, 2–9 bước | vong = vòng lặp, 3–6 bước | hai-ben = so sánh)
tieu-de: <chú thích dưới hình: hình này cho thấy gì>
giua: <chữ giữa vòng / trên mũi tên hai-ben, tuỳ chọn>
- *Bước nổi bật | dòng phụ ngắn      (dấu * = tô màu tím: chỗ người phải duyệt / ý chính)
- Bước thường | dòng phụ
```
```so-do
kieu: hai-ben
tieu-de: …
trai: Cách cũ
- ý
phai: *Cách nên dùng
- ý
```
````

- Mỗi ô dưới ~40 ký tự. Không vẽ sơ đồ trùng y một bảng ngay cạnh — chọn một trong hai.
- Khối ``` phải nằm ở **đầu dòng riêng**, có dòng trống trước và sau (``` giữa dòng sẽ làm khối không hiện; máy soát bắt lỗi này).
- Xem thử: `CAMNANG_DIR=… bash ~/.claude/skills/tom-tat-video/scripts/xem_truoc.sh` rồi mở `http://localhost:8765/?v=<số>#hoc-lieu::m-<id>`.
