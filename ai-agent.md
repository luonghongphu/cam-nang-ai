# AI, Agent & Tin tức

Cập nhật lần cuối: 02/12/2026. Tab này nói về bức tranh AI nói chung (không riêng Claude): các hãng lớn, khái niệm agent, công cụ, và tin tức mới. Phần giá và phiên bản model thay đổi rất nhanh, nên luôn kiểm tra trang chính thức ở cuối, hoặc gửi lệnh cập nhật để làm mới tab này.

## AI, LLM, Agent — nhắc nhanh ba khái niệm

- **AI** là khái niệm rộng: máy làm được việc cần "trí thông minh".
- **LLM (mô hình ngôn ngữ lớn)** là loại AI học từ biển văn bản để hiểu và viết ngôn ngữ. ChatGPT, Gemini, Claude, Grok… đều là LLM. Điểm cốt lõi: nó *dự đoán* câu chữ hợp lý tiếp theo chứ không tra cứu, nên đôi khi "bịa" (xem tab Claude, phần Hallucination).
- **Agent (tác tử)** là khi AI không chỉ trả lời, mà tự lên kế hoạch và tự làm nhiều bước: gọi công cụ, đọc file, tìm web, kiểm tra lại, rồi trả kết quả. Chi tiết ba cấp độ dưới đây.

::diagram:levels::

## Bản đồ các "ông lớn" AI

Mỗi hãng có một "trợ lý chat" để dùng ngay và một hoặc nhiều "dòng model" (bộ não). Tên phiên bản đổi liên tục, nên bảng này ghi ở mức *dòng* và trang chính thức để bạn tự xem bản mới nhất.

| Hãng | Trợ lý chat | Dòng model chính | Thường mạnh về | Trang chính thức |
| --- | --- | --- | --- | --- |
| Anthropic | Claude | Opus, Sonnet, Haiku, Fable | Viết, phân tích, lập trình, agent an toàn | claude.com |
| OpenAI | ChatGPT | GPT (và dòng suy luận) | Đa năng, tạo ảnh, hệ sinh thái rộng | openai.com |
| Google | Gemini | Gemini (Pro, Flash) | Đa phương thức, gắn với Google Workspace/Search | gemini.google.com |
| xAI | Grok | Grok | Bám tin thời gian thực qua mạng X | x.ai |
| Meta | Meta AI | Llama (mã nguồn mở) và dòng mới | Model mở, tự chạy trên máy/máy chủ riêng | ai.meta.com |
| DeepSeek | DeepSeek | DeepSeek (mở) | Hiệu quả chi phí, model mở | deepseek.com |
| Mistral | Le Chat | Mistral (nhiều model mở) | Gọn nhẹ, model mở, hãng châu Âu | mistral.ai |

Cách chọn đơn giản cho người đi làm: chọn một trợ lý làm *chính* để quen tay (nhiều người dùng Claude cho viết, phân tích, lập trình), và một công cụ *phụ* cho việc nó mạnh hơn (ví dụ Gemini khi cần bám chặt Google Search, hoặc một công cụ tạo ảnh/video riêng).

## Agent là gì và vì sao 2026 là "năm của agent"

Một agent có năm phần: bộ não (model), mục tiêu bạn giao, bộ nhớ, công cụ (đôi tay), và một vòng lặp tự chạy.

::diagram:agentloop::

Hai mô hình hay gặp:

- **Workflow (quy trình cố định):** bạn vạch sẵn các bước, AI chỉ làm theo. Ổn định, dễ đoán, hợp việc lặp lại.
- **Agent (tự quyết):** bạn giao mục tiêu, AI tự chọn bước. Linh hoạt, hợp việc mới lạ, nhưng khó đoán hơn và tốn token hơn.

Vài xu hướng đang định hình năm 2026 (theo báo cáo xu hướng của Anthropic và giới công nghệ):

- **Từ một trợ lý sang một "đội" agent:** một agent điều phối chia việc cho nhiều agent con chạy song song, mỗi con một cửa sổ ngữ cảnh riêng.
- **MCP thành chuẩn chung để agent chạm vào công cụ:** gần như hãng nào cũng hỗ trợ. MCP (hiểu đơn giản: ổ cắm chung để AI dùng Gmail, Drive, cơ sở dữ liệu…). Xem chi tiết ở tab Claude, Phần 7.
- **A2A (Agent-to-Agent):** chuẩn để các agent của những nền tảng khác nhau "nói chuyện" và phối hợp với nhau.
- **Agent chạy dài hơi:** chạy tự động hàng giờ, có khi hàng ngày, cho một nhiệm vụ lớn.
- **Giám sát và bảo mật đi kèm:** càng tự động, càng cần lớp kiểm duyệt và phân quyền chặt (xem tab Claude, Phần 14).

## Công cụ lập trình kiểu agent (điểm danh)

Đây là nhóm công cụ để AI tự viết, sửa, chạy phần mềm. Kể cả người không rành code vẫn dùng được nếu mô tả rõ yêu cầu và để AI lên kế hoạch trước.

- **Claude Code** (Anthropic) — xem tab Claude, Phần 9.
- **Codex** (OpenAI) — xem tab Codex.
- **Antigravity** (Google) — xem tab Antigravity.
- **Cursor** — trình soạn code gắn AI, rất phổ biến; có model "Composer" riêng.
- **GitHub Copilot** — trợ lý của GitHub/Microsoft, gắn sẵn trong nhiều trình soạn code.
- **OpenCode, Cline, Aider…** — các lựa chọn mã nguồn mở.

Cách chạy nhiều agent cùng lúc, và các "phòng điều hành" như Orca/ADE, xem tab Claude, Phần 12A.

## AI tạo ảnh, video, giọng nói (tổng quan)

Các LLM như Claude không tự "vẽ" ảnh kiểu nhiếp ảnh. Việc đó dùng công cụ chuyên:

- **Tạo ảnh:** Midjourney, công cụ ảnh của ChatGPT, Google (Imagen/Nano Banana trong Gemini), Adobe Firefly, các model mở như Flux/Stable Diffusion.
- **Tạo video:** Google Veo, OpenAI Sora, Runway, Kling, Luma.
- **Giọng nói và nhạc:** ElevenLabs (giọng), Suno và Udio (nhạc).

Cách làm hiệu quả: để một LLM (như Claude) viết kịch bản, lời thoại, câu lệnh mô tả (prompt) cho ảnh/video, rồi đưa sang công cụ chuyên để tạo. Lưu ý bản quyền và minh bạch khi dùng (xem tab Claude, Phần 12B và 14).

## Tin tức & xu hướng mới nhất

Mục này được làm mới mỗi khi bạn gửi lệnh cập nhật. Ảnh chụp tại 02/12/2026:

- Cuộc đua model vẫn rất nhanh: các hãng lớn ra bản mới gần như vài tháng một lần, và xu hướng chung là "model mới rẻ hơn, nhanh hơn model cũ cùng hạng". Luôn kiểm tra trang chính thức để biết tên bản mới nhất.
- Agent và MCP là tâm điểm: từ công cụ thử nghiệm năm 2025, agent lập trình đã vào dùng thật trong công việc năm 2026.
- Nhiều hãng bổ sung tính năng kiểu "trợ lý làm việc" gắn vào công cụ văn phòng (họp, tài chính cá nhân, tự động hoá), thay vì chỉ chat.

*Để làm mới mục này với tin chính thống mới nhất, gửi lệnh cập nhật tab "AI · Agent · Tin tức".*

## Mẹo & khai thác từ cộng đồng

Phần này là kinh nghiệm cộng đồng (diễn đàn, blog, YouTube), không phải tài liệu chính thống — hãy tự kiểm chứng trước khi áp dụng.

- **Dùng nhiều AI cho một việc:** nhờ một AI viết, một AI khác phản biện/sửa. Nhiều người để Claude viết rồi hỏi "tìm lỗi sai và chỗ chưa chặt" ở một AI khác.
- **"Hỏi lại trước khi làm":** thêm câu "trước khi làm, hãy hỏi tôi những gì bạn cần biết" giúp giảm kết quả chung chung — mẹo này đúng với mọi trợ lý.
- **So giá theo việc thật:** đừng chỉ nhìn giá niêm yết, hãy thử cùng một việc trên 2 công cụ rồi xem cái nào ra kết quả dùng được với ít lần sửa hơn.
- **Cẩn trọng với tin "model mới nhất":** nhiều bảng so sánh trên mạng cập nhật chậm hoặc sai tên phiên bản. Khi cần con số chắc, vào thẳng trang hãng.
- **Giữ dữ liệu nhạy cảm ngoài AI:** kinh nghiệm chung là không dán mật khẩu, số tài khoản, dữ liệu khách hàng nhận dạng được vào bất kỳ trợ lý nào (xem tab Claude, Phần 14).

## Nguồn

Chính thống:

- Anthropic — 2026 Agentic Coding Trends Report: resources.anthropic.com
- Trang hãng: claude.com · openai.com · gemini.google.com · x.ai · ai.meta.com · deepseek.com · mistral.ai
- MCP (chuẩn mở): modelcontextprotocol.io

Cộng đồng (tham khảo, không chính thống): các chuyên mục công nghệ như The New Stack, DEV Community, Hacker News, và các subreddit về AI. Luôn đối chiếu với nguồn chính thống trước khi tin.
