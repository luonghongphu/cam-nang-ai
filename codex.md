# Codex

Cập nhật lần cuối: 02/12/2026. Tab này nói về Codex — bộ công cụ lập trình bằng AI của OpenAI. Giá, tên phiên bản mô hình và giới hạn dùng đổi rất nhanh; các con số lấy ngày 02/12/2026, hãy kiểm tra lại trang chính thức, hoặc gửi lệnh cập nhật để làm mới tab này.

### Codex là gì, của ai

Codex là bộ công cụ lập trình bằng AI của OpenAI (công ty làm ra ChatGPT). Hiểu đơn giản: đây là một "trợ lý lập trình" biết tự đọc mã nguồn của một dự án phần mềm, tự sửa, tự viết thêm, tự chạy thử và tự kiểm tra lỗi — thay vì chỉ gợi ý vài dòng như trước đây. Nó là đối thủ trực tiếp của Claude Code (công cụ tương tự của Anthropic).

Điểm cần nhớ: Codex không phải một phần mềm duy nhất, mà là một "họ" công cụ dùng chung tài khoản ChatGPT. Bạn có thể dùng nó ngay trong cửa sổ gõ lệnh trên máy, trong phần mềm viết code, trên web, hay ngay trong ChatGPT. Bên dưới, Codex chạy bằng các mô hình AI mới nhất của OpenAI; tính đến cuối tháng 11/2026, mặc định là dòng GPT-6.2 (bản tên "Sol"), theo nhật ký cập nhật chính thức. Các mô hình này đổi tên và đổi phiên bản rất nhanh, nên con số cụ thể cần xem lại trang chính thức mỗi khi dùng.

Nguồn chính thức: kho mã GitHub github.com/openai/codex và tài liệu developers.openai.com/codex (hiện chuyển hướng về learn.chatgpt.com/docs).

### Các cách dùng Codex — và cần gì để bắt đầu

Có bốn cách dùng chính, dùng chung một tài khoản ChatGPT:

1. **Codex CLI** — chạy trong "cửa sổ gõ lệnh" (CLI, hiểu đơn giản: màn hình đen gõ lệnh trên máy tính, không có nút bấm). Đây là bản chạy ngay trên máy của bạn. Cài bằng một dòng lệnh (`npm install -g @openai/codex` hoặc `brew install --cask codex` trên máy Mac), rồi gõ `codex` và chọn "Sign in with ChatGPT" (đăng nhập bằng tài khoản ChatGPT). Chạy được trên macOS, Linux, Windows.
2. **Tiện ích trong phần mềm viết code (IDE extension)** — IDE (hiểu đơn giản: phần mềm chuyên để lập trình viên viết code). Codex gắn thẳng vào các phần mềm phổ biến như VS Code, Cursor, Windsurf. Giao việc, theo dõi và duyệt kết quả mà không cần rời khỏi phần mềm đang dùng.
3. **Codex Cloud / web** — chạy "trên mây" (cloud, hiểu đơn giản: máy chủ của OpenAI làm hộ, máy bạn tắt đi vẫn chạy tiếp). Mỗi việc chạy trong một máy ảo riêng. Từ bản cập nhật cuối tháng 9/2026, OpenAI cho dùng "môi trường mây tái sử dụng" truy cập được từ máy tính, web và điện thoại. Vào tại chatgpt.com/codex. Dành cho các gói Plus, Pro, Business, Edu, Enterprise.
4. **Codex trong ChatGPT** (gồm app máy tính, app điện thoại/iOS và bản web) — giao việc ngay trong giao diện ChatGPT quen thuộc, hợp với người không rành dòng lệnh.

Ngoài ra Codex có tính năng **tự soát lại code (code review)**: khi nối với GitHub (nơi lưu trữ mã nguồn của lập trình viên), Codex tự rà và nhận xét các thay đổi trước khi người thật duyệt. Bản CLI cuối 2026 còn thêm điều khiển bằng giọng nói và giao diện cửa sổ gọn hơn.

Cần gì để bắt đầu: một tài khoản ChatGPT (gói nào cũng có Codex ở mức nào đó), và với bản CLI thì cài thêm một công cụ nhỏ trên máy.

### Giá và cách tính

Lưu ý trước: cách tính tiền của Codex khá rối và thay đổi liên tục. Dưới đây là mức theo trang giá chính thức (learn.chatgpt.com/docs/pricing) đọc ngày 02/12/2026; luôn kiểm tra lại trước khi quyết định.

Codex được gộp sẵn vào các gói ChatGPT, khác nhau chủ yếu ở **được dùng nhiều hay ít**:

- **Free (0đ):** làm được việc nhỏ.
- **Go (8 USD/tháng):** việc lập trình nhẹ.
- **Plus (20 USD/tháng):** gói trả phí phổ thông, dùng được Codex trên web, CLI, IDE và iOS.
- **Pro:** có nhiều bậc — 100, 200 và 500 USD/tháng. Bậc 100 USD (ra mắt 09/04/2026) cho dùng Codex nhiều gấp khoảng 5 lần gói Plus; bậc 200 USD gấp khoảng 20 lần Plus. Gói Pro hiện "không có giới hạn 5 giờ".
- **Business:** 20 USD/người/tháng (từ 2 người, trả theo năm) hoặc 25 USD/người/tháng (trả theo tháng).
- **Enterprise & Edu:** không công bố giá, phải liên hệ bán hàng.
- **Dùng bằng API key:** tính tiền theo lượng dùng thực tế (giá API), nhưng không có các tính năng mây như soát code qua GitHub.

Cách tính lượng dùng: với gói Plus và Business thường, mức dùng tính theo **cửa sổ 5 tiếng** — ví dụ với mô hình GPT-6.2 Sol, trang giá ước tính khoảng 17–180 tin nhắn mỗi 5 tiếng (ước tính, không phải con số cứng). Từ tháng 4/2026, các gói Plus/Pro/Business chuyển sang tính theo "tín dụng" dựa trên lượng chữ xử lý (token). Khi hết mức, gói Plus và Pro có thể mua thêm tín dụng mà không cần nâng gói. Việc chạy trên mây tiêu hao nhanh hơn chạy tại máy.

Vì các con số này (mức dùng, tên mô hình, ngày khuyến mãi) đổi rất nhanh, phần giá chi tiết cần xem trực tiếp trang chính thức.

### Codex làm tốt gì / hạn chế gì

**Làm tốt:**

- Tự chạy việc lớn không cần ngồi canh từng bước — nhiều người đánh giá đây là một trong những trợ lý dòng lệnh "tự lái" tốt nhất, hợp việc làm hàng loạt.
- Chạy nhiều việc song song, mỗi việc một máy riêng; máy bạn tắt vẫn chạy tiếp trên mây.
- Soát code tự động trên GitHub, chỉ rõ lỗi ở đúng dòng, đúng file.
- Có nhiều mô hình "suy luận sâu" để chọn, điều khiển được bằng giọng nói.

**Hạn chế:**

- Chỉ chạy được bằng mô hình của OpenAI, không dùng được mô hình của hãng khác (Claude, Gemini).
- "Trí nhớ" trong một phiên làm việc có giới hạn — làm việc dài dễ bị quên ngữ cảnh, nhiều người coi đây là điểm vướng nhất.
- Làm giao diện/trang web (frontend) bị đánh giá là điểm yếu, và đôi khi chạy lâu thì kết quả thất thường.
- Dùng mô hình cao cấp mà không để ý thì tốn tiền nhanh. Công cụ sửa file rất nhanh nên cần kỷ luật duyệt lại trước khi chấp nhận.

(Các nhận định này tổng hợp từ đánh giá thực tế của người dùng và một số bài blog, không phải cam kết chính thức của OpenAI.)

### So sánh nhanh với Claude Code

**Giống nhau:** cả hai đều là "trợ lý lập trình tự lái" chạy trong cửa sổ gõ lệnh, biết tự đọc – sửa – chạy thử code, đều có bản cho phần mềm viết code và bản chạy trên mây, và đều bán kèm theo gói thuê bao tháng.

**Khác nhau:** Codex chạy bằng mô hình của OpenAI, Claude Code chạy bằng mô hình của Anthropic. Đó là khác biệt gốc, kéo theo việc mỗi bên mạnh ở kiểu việc khác nhau.

**Nên dùng cái nào:** Không có cái nào thắng mọi mặt — hầu hết các bài so sánh 2026 đều kết luận vậy. Theo cảm nhận cộng đồng được tổng hợp lại (lưu ý: số liệu là gián tiếp, chưa kiểm chứng kỹ): nhiều người thấy Codex gói 20 USD "chạy cả ngày" đỡ bị chặn hơn, hợp việc chạy nền hàng loạt; còn Claude Code được khen về độ rộng tính năng và một số bài test mù cho kết quả nhỉnh hơn ở mảng sửa lỗi phần mềm. Thực tế: nếu đang xài hệ sinh thái OpenAI/ChatGPT và cần chạy nhiều việc nền thì thử Codex; nếu quen Anthropic thì Claude Code. Lý tưởng là dùng thử cả hai ở gói rẻ nhất rồi chọn theo việc của mình.

### Hướng dẫn bắt đầu cho người non-tech (từng bước)

1. Có sẵn một tài khoản ChatGPT đang trả phí (Plus trở lên dùng được thoải mái hơn).
2. Cách dễ nhất, không cần cài gì: vào thẳng **chatgpt.com/codex** trên trình duyệt, đăng nhập bằng tài khoản ChatGPT.
3. Mở một dự án (hoặc nối với kho mã trên GitHub nếu có).
4. Giao việc bằng tiếng người, càng rõ càng tốt: nói rõ **mục tiêu**, **chỉ ra file liên quan**, **ràng buộc** (được/không được làm gì), và **thế nào là xong**.
5. Để Codex tự làm, rồi **đọc lại kết quả (phần diff — các dòng đã thay đổi)** trước khi bấm chấp nhận. Đừng duyệt vội.
6. Nếu quen hơn và muốn chạy trên máy: cài Codex CLI theo hướng dẫn ở mục trên, đăng nhập bằng ChatGPT.

Nguyên tắc an toàn cho người mới: để Codex ở chế độ "hỏi trước khi làm", chỉ nới lỏng khi đã tin tưởng; và luôn tự đọc lại thay đổi trước khi đồng ý.

### Mẹo & khai thác từ cộng đồng

(Phần này là kinh nghiệm cộng đồng và hướng dẫn thực hành, không phải cam kết tính năng chính thức — có dẫn nguồn.)

- **Dùng file AGENTS.md làm "bản dặn dò".** Đây là một file ghi chú đặt trong dự án, Codex tự đọc mỗi lần làm việc. Ghi vào đó: dự án có cấu trúc thế nào, lệnh chạy/kiểm tra là gì, quy tắc được/không được làm, thế nào là xong. Mẹo quan trọng: **viết ngắn, chỉ thêm quy tắc khi thấy AI mắc lại cùng một lỗi**; khi nó sai hai lần cùng kiểu, bảo nó tự rút kinh nghiệm và cập nhật file. Có thể để một file chung ở thư mục `~/.codex` và một file riêng cho từng dự án.
- **Giao việc theo công thức 4 phần:** mục tiêu + file liên quan + ràng buộc + "xong khi nào". Việc khó hoặc còn mơ hồ thì bật **chế độ Lên kế hoạch** (gõ `/plan`) để Codex vạch bước trước khi viết; thậm chí bảo nó "phỏng vấn ngược" bạn để làm rõ yêu cầu.
- **Quản "trí nhớ" của phiên làm việc:** một việc một cuộc trò chuyện; khi dài quá thì gõ `/compact` để tóm gọn lại ngữ cảnh, `/fork` để tách nhánh, `/resume` để quay lại phiên cũ. Đây là cách né điểm yếu "hay quên khi làm dài".
- **Bật tự soát code trên GitHub** để Codex rà lỗi trước, rồi dùng lệnh `/review` để nó tự xem lại thay đổi của chính nó trước khi bạn duyệt.
- **Chạy song song nhiều việc** bằng "git worktree" (hiểu đơn giản: tạo nhiều bản làm việc tách biệt để các việc không giẫm lên nhau), và giao việc phụ (dò tìm, viết test) cho "trợ lý con".
- **Đánh giá thực tế trái chiều:** điểm tổng hợp trên G2 khoảng 4.7/5 và Product Hunt 5.0/5 nhưng số lượng đánh giá còn ít; nhiều người khen khả năng tự chạy việc lớn nhưng chê làm giao diện và than tốn tiền nếu không để ý mô hình đang dùng.

### Nguồn

**Chính thống (OpenAI / tài liệu chính thức):**

- Kho mã Codex CLI: github.com/openai/codex
- Tài liệu Codex: developers.openai.com/codex (chuyển hướng về learn.chatgpt.com/docs)
- Trang giá Codex: learn.chatgpt.com/docs/pricing
- Best practices (chính thức): learn.chatgpt.com/guides/best-practices
- Nhật ký cập nhật Codex: learn.chatgpt.com/codex/changelog
- Giới thiệu nâng cấp Codex (DevDay 29/09/2026): openai.com/index/codex-for-almost-everything/

**Cộng đồng / báo chí / blog (kinh nghiệm thực tế, cần kiểm chứng):**

- Diễn đàn OpenAI — mẹo dùng Codex: community.openai.com/t/tips-and-tricks-for-using-codex/1373143
- So sánh Codex vs Claude Code: datacamp.com/blog/codex-vs-claude-code · superblocks.com/blog/codex-vs-claude-code · sitepoint.com/claude-code-vs-codex-2026
- Đánh giá thực tế: justinmckelvey.com/blog/openai-codex-review · codemyspec.com/blog/codex-cli-review-2026
- Điểm đánh giá: g2.com/products/codex-cli/reviews · producthunt.com/products/openai-codex-cli/reviews
- TechCrunch (môi trường mây): techcrunch.com/2026/09/29/openai-gives-codex-reusable-cloud-environments-that-work-across-devices
