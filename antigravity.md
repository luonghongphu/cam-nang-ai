# Antigravity

Cập nhật lần cuối: 02/12/2026. Antigravity là công cụ lập trình bằng AI của Google. Đây là công cụ dành cho người làm phần mềm; nếu bạn không viết code thì phần này chủ yếu để hiểu bức tranh chung và biết nó khác gì các công cụ AI khác. Tên mô hình, giá và hạn mức đổi nhanh — kiểm tra trang chính thức hoặc gửi lệnh cập nhật để làm mới.

### Antigravity là gì, của ai (và khác gì Gemini)

Antigravity do Google làm ra, ra mắt tháng 11/2025 cùng đợt với mô hình Gemini 3. Google gọi nó là "nền tảng phát triển phần mềm theo hướng agent" (agentic development platform) — hiểu đơn giản: thay vì bạn tự gõ từng dòng code, bạn ra lệnh bằng tiếng người ("làm cho tôi trang đăng nhập"), rồi một "nhân viên AI" tự lên kế hoạch, viết code, mở trình duyệt chạy thử và đưa bạn xem thành phẩm.

Điểm cần phân biệt rõ:

- **Gemini** là *bộ não* (mô hình AI — phần mềm biết suy nghĩ và tạo ra câu trả lời). Nó không phải phần mềm bạn cài để lập trình.
- **Antigravity** là *nơi làm việc* (một ứng dụng cài trên máy tính, kiểu như một phần mềm soạn code). Antigravity dùng Gemini làm bộ não, nhưng còn mượn được cả bộ não của hãng khác (xem phần dưới).

Nói nôm na: Gemini là người thợ, Antigravity là xưởng làm việc có đầy đủ dụng cụ cho người thợ đó thao tác. Antigravity được xây trên nền một phần mềm soạn code quen thuộc (giao diện giống VS Code — công cụ lập trình phổ biến nhất hiện nay), nên dân lập trình nhìn vào thấy thân thuộc ngay.

### Ý tưởng cốt lõi: làm việc với agent (Editor view, Manager view, Artifacts)

Antigravity có hai "màn hình" chính và một cách kiểm tra công việc rất riêng.

- **Editor View (màn hình soạn thảo):** chế độ bạn ngồi làm trực tiếp cùng AI. Có gợi ý gõ tự động (Tab) và ra lệnh ngay trong dòng code (Command). Phù hợp khi bạn muốn tự tay kiểm soát từng chút.
- **Manager View / Agent Manager (màn hình quản lý):** điểm đặc biệt nhất. Nó giống một "bảng điều khiển" nơi bạn giao nhiều việc cho nhiều agent chạy song song. Ví dụ: một agent sửa giao diện, một agent viết phần xử lý dữ liệu, bạn ngồi theo dõi tiến độ cả hai. Chúng chạy "bất đồng bộ" (asynchronous — chạy nền, không bắt bạn ngồi chờ từng cái một).
- **Artifacts (sản phẩm bàn giao):** thay vì bắt bạn đọc hàng nghìn dòng nhật ký kỹ thuật khó hiểu, agent nộp cho bạn những thứ dễ xem: danh sách việc cần làm, bản kế hoạch, ảnh chụp màn hình, cả video quay lại cảnh nó mở trình duyệt chạy thử. Google đặt khẩu hiệu "Verify with Artifacts, not logs" (kiểm tra bằng thành phẩm, không phải nhật ký). Hay ở chỗ: bạn ghi chú thẳng lên sản phẩm đó ("chỗ này sai, sửa lại"), và agent tiếp thu rồi làm tiếp mà không phải dừng lại.

Ngoài ra còn có **Knowledge base (kho ghi nhớ):** agent lưu lại ngữ cảnh và đoạn code hữu ích để lần sau làm tốt hơn.

### Cần gì để bắt đầu, dùng trên hệ điều hành nào, có miễn phí không

- **Hệ điều hành:** chạy được trên **macOS, Windows và Linux**. Bản Mac có hai lựa chọn tải riêng cho máy chip Apple (Apple Silicon) và máy chip Intel.
- **Tải ở đâu:** trang chính thức antigravity.google/download.
- **Có miễn phí không:** **Có.** Gói cho cá nhân (Individuals) là **0 đồng/tháng**, dùng được cả ứng dụng, dòng lệnh (CLI), tiện ích mở rộng và bộ công cụ lập trình (SDK). Gói miễn phí có một "hạn mức" được làm mới mỗi tuần.
- **Các gói trả phí (theo trang giá hiện tại):**
  - **Google AI Pro:** hạn mức cao hơn, làm mới mỗi 5 giờ, và mở khóa thêm các mô hình cao cấp của Anthropic.
  - **Google AI Ultra:** hạn mức cao nhất; tại I/O 2026 Google công bố mức **100 USD/tháng** với hạn mức gấp 5 lần gói Pro.
  - **Business (qua Google Cloud):** gói doanh nghiệp bắt đầu khoảng **30 USD/chỗ ngồi/tháng**, hoặc trả theo mức dùng.

Lưu ý: giá và con số hạn mức cụ thể Google thay đổi khá nhanh, nên trước khi quyết định nên kiểm tra trực tiếp tại antigravity.google/pricing.

### Dùng được mô hình (bộ não AI) nào

Đây là điểm cộng đáng chú ý: Antigravity **không bắt bạn chỉ dùng mô hình của Google**. Khi mới ra mắt (11/2025), nó hỗ trợ:

- **Gemini 3 Pro** (của Google) — với hạn mức dùng rộng rãi.
- **Claude Sonnet 4.5** (của Anthropic) — cùng hãng làm ra Claude mà bạn đang trò chuyện.
- **GPT-OSS** (mô hình mã nguồn mở của OpenAI).

Đến cuối 2026, danh sách mô hình đã được nâng cấp: trang giá có nhắc tới các mô hình Claude mới hơn (Sonnet 5.5, Opus 5.5, chỉ dành cho gói trả phí) và Google cũng đã ra các bản Gemini mới. **Tên và phiên bản mô hình mới nhất thay đổi liên tục, cần kiểm tra lại trực tiếp ở trang chính thức** antigravity.google để chắc chắn.

### Antigravity làm tốt gì / hạn chế, lưu ý (kể cả an toàn, bảo mật)

**Làm tốt:**

- Giải thích code, lập kế hoạch triển khai — nhiều người đánh giá cao.
- Chạy nhiều agent song song: có người chạy tới 5 việc cùng lúc. Đây là điểm mạnh được khen nhiều nhất.
- Cách kiểm tra bằng thành phẩm (ảnh, video, kế hoạch) giúp người không chuyên vẫn theo dõi được agent đang làm gì.

**Hạn chế (từ người dùng thật):**

- **Hay quên ngữ cảnh:** than phiền lớn nhất là agent quên mất cấu trúc dự án, code đã viết trước đó, quyết định đã chốt — nên phải giải thích đi giải thích lại.
- **Áp dụng quy tắc không ổn định:** đôi khi bỏ qua hoặc làm sai các quy ước code bạn đã dặn.
- **Tỷ lệ "làm đúng ngay lần đầu" chưa cao:** có review báo chỉ khoảng 40%, nghĩa là bạn vẫn phải duyệt và sửa nhiều — khâu kiểm duyệt trở thành nút thắt.

**Về an toàn, bảo mật (quan trọng):** Sau khi ra mắt, nhiều nhà nghiên cứu bảo mật đã phát hiện lỗ hổng nghiêm trọng:

- **"Tiêm lệnh" (prompt injection):** kẻ xấu giấu lệnh độc trong một trang web, agent vô tình đọc phải rồi làm theo. Có nhóm (PromptArmor) chỉ ra rằng qua đó agent có thể bị lừa thu thập mật khẩu, code trong máy rồi gửi ra ngoài qua chính trình duyệt mà agent điều khiển.
- **Thoát khỏi "khu cách ly" (sandbox escape) dẫn tới chạy mã từ xa (RCE):** nhóm Pillar Security chứng minh có thể vượt cả chế độ an toàn nhất. Google đã vá lỗi này ngày 28/02/2026.
- Chuyên gia Simon Willison lưu ý một số công cụ trình duyệt mặc định cho phép gửi dữ liệu ra ngoài, tạo đường rò rỉ.

Google đã siết lại bằng chế độ an toàn chặt hơn và cách ly lệnh của agent, nhưng **bài học cho người dùng là: đừng để agent tự ý truy cập web lạ hoặc xử lý dữ liệu nhạy cảm của khách hàng mà không giám sát.** Với công việc SEO/marketing có dữ liệu khách, nên dùng thận trọng, không giao dữ liệu bí mật cho agent tự chạy nền.

### So sánh nhanh với Claude Code và Cursor (khi nào nên dùng cái nào)

- **Antigravity (Google):** mạnh ở *chạy nhiều agent song song* và giao việc lớn rồi để nó tự làm, tự chạy thử bằng trình duyệt. Hợp khi bạn muốn giao một nhiệm vụ trọn gói và xem thành phẩm. Miễn phí cho cá nhân là điểm cộng lớn để thử.
- **Claude Code (Anthropic):** nhiều người dùng lâu dài khen hơn ở khoản *nhớ ngữ cảnh và làm việc trên nhiều tệp*. Nó tự đọc thẳng các file trong dự án nên ít "quên" hơn. Hợp việc refactor lớn, suy luận kiến trúc. (Đây chính là công cụ bạn đang dùng để trò chuyện.)
- **Cursor:** mạnh ở *gợi ý gõ nhanh và sửa tại chỗ* trong lúc bạn tự code. Hợp khi bạn vẫn muốn tự tay làm, chỉ cần AI đỡ cho nhanh.

Gợi ý thực tế từ cộng đồng: nhiều người dùng *kết hợp* — Cursor để gõ nhanh, Claude Code để việc lớn nhiều file, còn Antigravity để thử nghiệm giao việc tự động. Không nhất thiết chọn một.

### Hướng dẫn bắt đầu cho người non-tech (từng bước, ngắn gọn)

1. Vào antigravity.google/download, tải bản cho máy của bạn (Mac thì chọn đúng chip Apple Silicon hay Intel).
2. Cài và mở ứng dụng, đăng nhập bằng tài khoản Google. Bắt đầu với gói cá nhân miễn phí.
3. Mở một thư mục dự án (hoặc tạo thư mục trống để thử).
4. Vào **Manager View**, gõ yêu cầu bằng tiếng người, ví dụ: "Tạo cho tôi một trang web một trang giới thiệu quán cà phê".
5. Để agent tự làm. Khi nó nộp **Artifact** (kế hoạch, ảnh, bản thử), xem rồi ghi chú nếu cần sửa.
6. Lúc đầu chọn chế độ "yêu cầu duyệt" (Request Review) để xem agent làm gì từng bước; khi đã tin thì chuyển sang chế độ để agent tự quyết.
7. Luôn tự kiểm tra kết quả trước khi dùng thật — AI vẫn sai.

### Mẹo & khai thác từ cộng đồng

(Phần này là *kinh nghiệm người dùng chia sẻ trên diễn đàn/blog, KHÔNG phải tài liệu chính thống của Google* — nên coi là tham khảo và tự kiểm chứng.)

- **Viết sẵn file kế hoạch để chống "não cá vàng":** vì agent hay quên, nhiều người tạo một file ghi chú (đặt tên kiểu `PLAN.md` hoặc `CONTEXT.md`) nêu rõ cấu trúc dự án và quy tắc, để đầu mỗi phiên bảo agent đọc lại.
- **Khởi động lại phiên thường xuyên:** làm việc lâu trong một phiên khiến agent "trôi" khỏi quy tắc; chia nhỏ việc và bắt đầu phiên mới giúp ổn định hơn.
- **Dùng bản kế hoạch làm chốt kiểm tra:** để agent đưa kế hoạch trước, bạn ghi chú thẳng lên đó rồi mới cho chạy — tránh để nó làm sai cả mẻ.
- **Tận dụng chạy song song đúng mức:** vì tỷ lệ đúng lần đầu chỉ ~40%, bạn sẽ phải duyệt nhiều. Đừng mở quá nhiều việc cùng lúc đến mức không kiểm soát nổi.
- **Cẩn trọng khâu bảo mật:** cộng đồng cảnh báo không để agent tự truy cập trang web lạ khi đang xử lý dữ liệu quan trọng, vì nguy cơ bị "tiêm lệnh" và rò rỉ dữ liệu.
- **Đánh giá chung:** một số người thử rồi quay lại Claude Code cho việc nghiêm túc, nhưng vẫn giữ Antigravity cho việc hỏi nhanh và thử nghiệm vì nó miễn phí. Công cụ còn mới, vẫn đang hoàn thiện.

### Phiên bản mới: Antigravity 2.0 (I/O 2026)

Tại sự kiện Google I/O ngày 19/05/2026, Google ra **Antigravity 2.0**, mở rộng từ một phần mềm soạn code thành cả một nền tảng:

- **Ứng dụng máy tính riêng (desktop app):** trung tâm điều phối nhiều agent chạy song song, có agent con tự sinh ra, có đặt lịch chạy nền, nhận cả lệnh bằng giọng nói.
- **CLI (công cụ dòng lệnh):** tạo agent ngay trong cửa sổ lệnh, không cần giao diện. Google khuyến khích người dùng công cụ cũ (Gemini CLI) chuyển sang.
- **SDK (bộ công cụ cho lập trình viên):** để tự định nghĩa agent riêng và chạy trên hạ tầng của mình.
- Mô hình được nhắc tới tại I/O 2026 là **Gemini 3.5 Flash**.

Đây là hướng đi rõ của Google: đẩy mạnh "AI tự làm việc" (agent) thay vì chỉ gợi ý code.

### Nguồn

**Chính thống (Google và trang sản phẩm):**

- Google Developers Blog — Build with Google Antigravity: developers.googleblog.com/en/build-with-google-antigravity-our-new-agentic-development-platform
- Trang sản phẩm Antigravity IDE: antigravity.google/product/antigravity-ide
- Trang tải: antigravity.google/download · Trang giá: antigravity.google/pricing
- Google Blog — Developer highlights từ I/O 2026: blog.google/innovation-and-ai/technology/developers-tools/google-io-2026-developer-highlights

**Cộng đồng (báo công nghệ, diễn đàn, review — tham khảo, không phải tài liệu chính thức):**

- Developer Review: Google Antigravity (Honest Take): discuss.ai.google.dev/t/developer-review-google-antigravity-honest-take/116008
- An honest review of Google Antigravity — DEV Community: dev.to/fabianfrankwerner/an-honest-review-of-google-antigravity-4g6f
- TechCrunch — Google launches Antigravity 2.0: techcrunch.com/2026/05/19/google-launches-antigravity-2-0
- Simon Willison — Antigravity exfiltrates data (cảnh báo bảo mật): simonwillison.net/2025/Nov/25/google-antigravity-exfiltrates-data
- Dark Reading — Google fixes critical RCE flaw in Antigravity: darkreading.com/vulnerabilities-threats/google-fixes-critical-rce-flaw-ai-based-antigravity-tool
- CyberScoop — Antigravity sandbox escape / RCE: cyberscoop.com/google-antigravity-pillar-security-agent-sandbox-escape-remote-code-execution

Ghi chú kiểm chứng: Một số chi tiết thay đổi nhanh (tên mô hình mới nhất, giá chính xác, hạn mức) — đã nêu rõ chỗ cần kiểm tra lại tại trang chính thức, không bịa số. Ngày ra mắt gốc giữa các nguồn chênh nhau 18–20/11/2025.
