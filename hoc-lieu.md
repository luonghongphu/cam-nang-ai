# Học liệu của Phú

Cập nhật lần cuối: 15/12/2026

Đây là thư viện học liệu cá nhân. Mỗi thẻ là một mục:

- **Buổi học đã dự:** tóm tắt những buổi training mình đã tham gia, viết lại thành bài học có phần "Thử ngay" và câu hỏi tự kiểm tra. Mỗi ý quan trọng đều được đối chiếu với nguồn chính thống.
- **Bookmark, video, tài liệu hay:** mỗi mục có tóm tắt 3–5 ý, nhãn chủ đề và link gốc.

Có hai cách thêm học liệu:

- **Lưu nhanh ngay trên trang:** bấm "+ Thêm học liệu", dán link. Mục lưu nhanh chỉ nằm trong trình duyệt đang dùng.
- **Đưa lên trang chính thức:** bấm "Chép để gửi Claude" rồi dán vào Claude Code (hoặc gõ `/them-bookmark <link> <vì sao hay>`). Claude đọc bài, tóm tắt, gắn nhãn, cho xem trước rồi mới đưa lên. Tên, mô tả, thư mục bạn sửa trên thẻ cũng được đưa lên theo cách này.

> Thông tin nội bộ của công ty (tên công cụ nội bộ, số liệu khảo sát, dữ liệu khách hàng) **không đưa lên đây**. Trang này chỉ giữ phần kiến thức chung.

Bài học ở đây dùng chung cách đánh dấu tiến độ với tab Claude, và tiến độ được lưu ngay trên trình duyệt của bạn. Kiến thức nền nằm ở [tab Claude](#claude).

```bookmark-nhanh
```

## Buổi training "Dùng AI giỏi cho việc hằng ngày" (10/12/2026)

```hoc-lieu-muc
id: buoi-2026-12-10
loai: buoi-hoc
thu-muc: Buổi học đã dự
tieu-de: Dùng AI giỏi cho việc hằng ngày
mo-ta: Buổi training 90 phút về cách giao việc cho AI cho ổn định: chỉnh "harness" quanh AI, chặn bịa số liệu, đóng gói thư mục dự án và CLAUDE.md, giao việc đếm được cho script.
ngay: 10/12/2026
chu-de: Harness, Prompt, CLAUDE.md
```

Đây là buổi training nội bộ dài 90 phút, nói về cách giao việc cho AI sao cho ổn định. Ý xuyên suốt buổi học: **AI làm dở thường không phải vì AI kém, mà vì môi trường quanh AI chưa được chỉnh.** Buổi học chia việc giao cho AI thành 3 mức:

| Mức | Làm thế nào | Kết quả |
|---|---|---|
| 1. Hỏi trong chat | Dán brief vào chat, nhận kết quả rồi tự soát. Hôm sau mở chat mới lại phải kể từ đầu | Lần nào cũng làm lại từ đầu, dễ bị AI bịa số |
| 2. Đóng gói dùng mãi | Mỗi dự án một thư mục, có file hướng dẫn (CLAUDE.md) và skill làm theo khuôn cố định | Ai dùng cũng ra cùng một dạng, luật chống bịa có sẵn |
| 3. Agent tự chạy | Agent tự làm, tự soát checklist, có chốt kiểm tự động chặn lỗi | **Bước gửi ra ngoài (gửi khách, đăng web) luôn chờ người duyệt** |

Phần lớn mọi người đang ở mức 1. Năm bài dưới đây đi từ mức 1 lên mức 2.

Ba nỗi đau được nhắc nhiều nhất trong buổi học: đang làm dở thì hết lượt dùng; văn AI viết đọc là biết máy viết; sửa năm sáu lần vẫn chưa đúng ý.

### A.1. Harness: chỉnh phần quanh AI thay vì đổi AI

```bai-hoc
id: hl-harness
cap: hl
nhan: Buổi học 10/12
thoi-gian: 7 phút
nho: Model (Claude, ChatGPT, Gemini) là **bộ não mình không sửa được**. Mọi thứ quanh bộ não, gọi chung là **harness**, thì mình chỉnh được: AI được đọc gì, nhớ gì, dùng đồ nghề gì và bị chặn ở đâu. Phần lớn chuyện "AI làm dở" gỡ được bằng cách chỉnh harness, không cần đổi sang AI khác.
```

**Harness** nghĩa gốc là bộ yên cương của con ngựa. Yên cương không làm ngựa khoẻ hơn, nhưng dắt ngựa đi đúng đường. Chính Anthropic cũng dùng chữ này: họ gọi bộ công cụ Claude Agent SDK là một "agent harness" ([nguồn](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)).

**Ví dụ để thấy harness làm việc:** nhờ Claude Code đo mật độ từ khoá trên một trang dịch vụ. Claude không trả lời ngay mà đi từng bước: nghĩ vài giây → ra lệnh tải trang → đọc kết quả → thấy phần menu và chân trang làm sai số nên bỏ đi rồi đo lại → mở skill để biết chuẩn của công ty → chạy script đo → nghĩ thêm → trả lời "mật độ 0,73%, thấp hơn mức 1%". Trước mỗi lần dùng công cụ, AI đều dừng lại nghĩ (Anthropic gọi là "interleaved thinking", [nguồn](https://platform.claude.com/docs/en/build-with-claude/extended-thinking)).

Buổi học chia harness thành 9 thành phần và so với môi trường giúp một nhân viên mới làm tốt việc. Cách chia 9 phần này là cách người dạy tự hệ thống hoá, không phải danh sách chính thức của Anthropic:

| # | Thành phần | Hiểu đơn giản | Ai chỉnh? |
|---|---|---|---|
| 1 | Agent loop (vòng lặp làm việc) | AI làm từng bước: nghĩ, làm, xem kết quả rồi làm tiếp, xong việc mới dừng | Phần mềm lo |
| 2 | Quản lý context (bối cảnh) | AI chỉ nhìn được một lượng chữ nhất định. Đưa đúng tài liệu thì AI tập trung, đưa thừa thì AI rối và quên | **Bạn** |
| 3 | Tool + Skill (công cụ + sổ tay nghề) | Tool giúp AI làm việc thật (tìm web, đọc file). Skill là sổ tay ghi cách làm đúng của bạn | **Bạn** |
| 4 | Sub-agent (AI phụ) | AI chính chia việc cho các AI phụ làm song song rồi gom kết quả | Phần mềm lo |
| 5 | Skill có sẵn | App có sẵn kỹ năng đọc PDF, Excel, tra web | Phần mềm lo, bạn chọn app |
| 6 | Lưu session (lưu phiên làm việc) | Project và memory (bộ nhớ) lưu bối cảnh, hôm sau AI vẫn biết việc đang dở ở đâu | **Bạn** |
| 7 | System prompt (hướng dẫn nền) | Hướng dẫn AI đọc trước mọi câu hỏi: vai trò, người đọc, giọng văn, điều cấm | **Bạn** |
| 8 | Hook (chốt kiểm tự động) | Bài sai số liệu, thiếu nguồn hay có chữ cấm thì bị chặn trước khi tới tay khách | Công ty / người cài Claude Code |
| 9 | Permission (quyền hạn) | Việc nào AI được tự làm, việc nào phải hỏi người (xoá file, gửi email) | Công ty / người cài |

**Bốn thứ bạn chỉnh được ngay hôm nay trên ChatGPT hay Claude:**

- **System prompt:** phần hướng dẫn của Project trong Claude và ChatGPT. (Lưu ý: Gem của Gemini trên tài khoản cá nhân đã chuyển thành "skills" từ 17/11/2026, [nguồn](https://support.google.com/gemini/answer/18560919).)
- **Quản lý context:** chỉ đưa tài liệu cần cho việc này. Chat dài quá thì mở chat mới, kèm một bản tóm tắt. Anthropic gọi hiện tượng "càng nhiều chữ càng nhớ kém" là *context rot* ([nguồn](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)).
- **Lưu session:** gom việc lặp lại vào một Project ([nguồn](https://support.claude.com/en/articles/9517075-what-are-projects)).
- **Tool + Skill:** bật tìm web khi cần nguồn; lưu prompt hay thành Skill để dùng lại ([nguồn](https://support.claude.com/en/articles/12512180-using-skills-in-claude)).

```thu-ngay
Lấy một việc bạn hay nhờ AI làm mà kết quả lúc được lúc không. Dán câu dưới đây vào chat, điền phần trong ngoặc.
---
Mình hay nhờ AI làm việc này: [mô tả việc]. Kết quả hay bị: [lỗi hay gặp]. Dựa trên 4 thứ mình tự chỉnh được (hướng dẫn nền của Project, tài liệu đưa vào, Project để lưu bối cảnh, Skill/tìm web), cho mình biết lỗi này nên gỡ bằng thứ nào, và viết sẵn đoạn hướng dẫn mình cần dán vào. Đừng khuyên đổi sang AI khác.
```

```trac-nghiem
? AI viết bài cho khách A nhưng lại lấy giá của khách B, vì cả hai file nằm chung một Project. Nên gỡ bằng thành phần nào?
- Đổi sang model mạnh hơn
+ Quản lý context: tách mỗi khách một Project hoặc thư mục, chỉ đưa tài liệu của khách đó
- Viết prompt dài hơn
> AI chỉ dùng được những gì nó nhìn thấy. Khi tài liệu của hai khách nằm cạnh nhau thì AI dễ lẫn, đổi model không gỡ được lỗi này.

? Thứ nào sau đây bạn KHÔNG tự chỉnh được trên chat web?
- Hướng dẫn của Project
- Tài liệu đưa vào chat
+ Hook chặn lỗi tự động trước khi gửi
> Hook là tính năng của Claude Code, thường do công ty hoặc người cài Claude Code thiết lập. Trên chat web không có chỗ cài hook.
```

### A.2. Prompt chỉ nhắc, hook mới chặn chắc

```bai-hoc
id: hl-hook
cap: hl
nhan: Buổi học 10/12
thoi-gian: 5 phút
nho: Dặn trong prompt hay CLAUDE.md thì AI **có lúc vẫn quên**, nhất là với bài dài. Lỗi gặp lần đầu thì **ghi vào sổ lỗi**; ghi rồi mà vẫn lặp thì **chuyển thành hook** (chốt kiểm tự động chạy mỗi lần), máy sửa được thì máy sửa, cần người thì chặn lại.
```

Ví dụ: AI viết bài "Bọc răng sứ giá bao nhiêu", trong bài còn sót link có đuôi `?utm_source=chatgpt.com` và dòng "Nguồn: theo ChatGPT". Dù đã dặn "không để link nguồn ChatGPT", bài dài thì AI vẫn có lúc quên.

Ba nấc xử lý:

1. **Gặp lần đầu:** ghi vào sổ lỗi (một file văn bản), gồm luật, lý do và cách áp dụng.
2. **Đã ghi mà vẫn lặp:** chuyển thành hook.
3. **Hook chạy mỗi lần trước khi đăng:** lỗi máy sửa được thì tự sửa (gỡ đuôi `utm_source`). Lỗi cần người thì chặn lại và báo (nguồn ghi "ChatGPT" phải có người đi tìm nguồn gốc).

Vì sao hook chắc hơn? Tài liệu Claude Code ghi rõ: CLAUDE.md chỉ là bối cảnh để AI tham khảo, không phải lệnh bắt buộc. Còn hook là lệnh **luôn chạy** ở thời điểm cố định và có thể chặn hành động ([nguồn](https://code.claude.com/docs/en/hooks-guide)). Riêng đuôi `utm_source=chatgpt.com`: ChatGPT thường gắn đuôi này vào link nguồn, nhưng không phải link nào cũng có ([nguồn](https://www.seerinteractive.com/insights/are-ai-sites-like-chatgpt-sending-your-website-traffic)).

```thu-ngay
Mở Claude Code trong thư mục dự án của bạn rồi dán câu dưới đây. Claude sẽ giải thích trước khi cài, bạn đọc xong mới đồng ý.
---
Mình muốn có một chốt kiểm tự động (hook) chạy trước khi Claude xuất bài ra Google Docs hoặc đăng WordPress:
1) tự gỡ đuôi ?utm_source=... khỏi mọi link;
2) nếu bài còn chữ "theo ChatGPT", "[cần số liệu]" hoặc "[chưa kiểm]" thì CHẶN và báo mình.
Trước khi cài, giải thích bằng lời đơn giản: hook nằm ở file nào, chạy lúc nào, tắt/bật thế nào.
```

```trac-nghiem
? Bạn đã dặn trong CLAUDE.md "không dùng từ 'tốt nhất'", nhưng bài thứ 3 vẫn có từ này. Bước tiếp theo hợp lý nhất?
- Dặn lại to hơn, viết hoa toàn bộ
+ Đưa việc tìm chữ cấm vào một hook hoặc script soát chạy tự động trước khi xuất bài
- Bỏ qua, tự sửa tay mỗi lần
> Lỗi đã ghi mà vẫn lặp là dấu hiệu nên chuyển từ "nhắc" sang "chặn ở cổng". Tìm một chữ cấm là việc máy làm chắc chắn đúng và không tốn lượt AI.
```

### A.3. Giao việc trong chat: ba lần can thiệp và ba câu chặn bịa

```bai-hoc
id: hl-giao-viec
cap: hl
nhan: Buổi học 10/12
thoi-gian: 7 phút
nho: Kết quả tốt hay dở phụ thuộc vào 3 lần bạn can thiệp: **nói rõ đề bài** trước khi giao, **bắt AI vẽ khung** trước khi làm, **kiểm 4 chỗ hay bịa** (số liệu, tên riêng, nguồn/link, ngày tháng) trước khi dùng. Người giữ mục tiêu và dữ liệu thật, AI giữ cách làm.
```

| Bước | Câu cần tự hỏi | Việc làm |
|---|---|---|
| 1. Trước khi giao: nói rõ đề bài | "AI cần biết gì để làm đúng?" | Brief đủ ý. Một mục tiêu rõ, đừng chồng quy tắc lên nhau |
| 2. Trước khi AI làm: chốt đầu ra | "Kết quả phải trông ra sao?" | Bắt AI đưa dàn ý trước. Việc quan trọng thì bắt so 2–3 phương án |
| 3. Trước khi dùng: kiểm | "AI có bịa chỗ nào không?" | Tra lại 4 chỗ hay bịa |

**Người giữ gì, AI giữ gì:**

- **Người giữ** (việc không giao được): mục tiêu và tiêu chí đạt; dữ liệu thật, file gốc; chọn phương án; chịu trách nhiệm với khách và sếp.
- **AI giữ** (việc giao được): chọn cách làm và chia bước; xử lý bảng số lớn, phân nhóm; rà danh sách dài không sót dòng; trình bày đúng khuôn.
- Số liệu bịa thường xuất hiện khi hai bên **đảo vai**. Ví dụ hay gặp: nhờ AI "tự đưa số liệu thị trường" thay vì đưa số thật cho AI đọc.

**Bốn chỗ AI hay bịa:** số liệu ("72% người dùng…"), tên riêng ("theo chuyên gia Nguyễn Văn X…"), nguồn/link ("theo Hiệp hội…"), ngày tháng ("từ tháng 3/2026…"). Một câu có đủ cả bốn loại trông rất thật, nhưng chỗ nào cũng phải tra lại.

**Ba câu chặn bịa, chép vào brief hoặc phần hướng dẫn của Project:**

1. "Chỉ dùng số liệu trong file tôi đưa; không có thì ghi **[cần số liệu]**."
2. "Ghi nguồn cho từng con số, tên riêng và ngày tháng."
3. "Chỗ nào không chắc thì đánh dấu **[chưa kiểm]** thay vì đoán."

Xem thêm: [tab Claude](#claude), Phần 1.6 "Hallucination" và Phần 6.1 "Công thức 6 thành phần".

```thu-ngay
Brief mẫu cho việc viết bài SEO. Điền phần trong ngoặc, đính kèm tài liệu, rồi gửi.
---
MỤC TIÊU: Viết bài "[từ khoá chính]" cho [khách], để [lên top / tăng chuyển đổi].
NGƯỜI ĐỌC: [ai, bao nhiêu tuổi, đọc trên thiết bị gì, đang lo điều gì].
DỮ LIỆU: chỉ dùng file đính kèm [bảng giá, brief, tài liệu sản phẩm].
TIÊU CHÍ ĐẠT: [độ dài], từ khoá chính xuất hiện [n] lần, có FAQ, giọng [..], không nhắc đối thủ.
CÁCH LÀM: TRƯỚC KHI VIẾT, đưa mình xem dàn ý H2/H3 + 2 phương án mở bài. Mình duyệt rồi mới viết.
CHẶN BỊA: chỉ dùng số trong file, không có thì ghi [cần số liệu]; ghi nguồn cho mỗi con số, tên riêng, ngày tháng; không chắc thì ghi [chưa kiểm].
```

```thu-ngay
Soát bài trước khi gửi khách: dán bài vào cuối câu lệnh dưới đây.
---
Soát bài dưới đây trước khi gửi khách. Liệt kê thành bảng mọi chỗ thuộc 4 loại: số liệu · tên riêng (người, tổ chức, sản phẩm) · nguồn/link · ngày tháng.
Mỗi dòng ghi: câu gốc | loại | có trong tài liệu gốc không (có/không) | đề xuất.
Thêm: tìm mọi link có "utm_source=", "chatgpt.com", "Nguồn: ChatGPT". Không tự sửa bài, chỉ báo.
```

```trac-nghiem
? Việc nào nên để NGƯỜI giữ, không giao cho AI?
- Phân nhóm 2.000 từ khoá theo ý định tìm kiếm
+ Quyết định tiêu chí thế nào là bài "đạt" cho khách này
- Trình bày báo cáo theo khuôn có sẵn
> Tiêu chí đạt gắn với mục tiêu và trách nhiệm với khách, nên người phải giữ. Phân nhóm và trình bày là việc có quy tắc rõ, giao AI được.

? Câu nào trong bài AI viết cần tra lại nhất?
- "Bọc răng sứ giúp nụ cười đều và sáng hơn."
+ "Theo một hiệp hội nha khoa, 6/10 người trưởng thành từng phải bọc răng."
- "Nên hỏi kỹ bác sĩ trước khi làm."
> Câu này có cả tên tổ chức và con số, đúng hai trong bốn chỗ AI hay bịa.
```

### A.4. Đóng gói để dùng mãi: thư mục dự án và CLAUDE.md

```bai-hoc
id: hl-dong-goi
cap: hl
nhan: Buổi học 10/12
thoi-gian: 7 phút
nho: **Mỗi khách một thư mục** (hoặc một Project), trong đó có một **file hướng dẫn ngắn** (CLAUDE.md, dưới 200 dòng) mà AI đọc lại ở mọi phiên. Muốn đổi cách làm thì **sửa trong file, đừng chỉ nói trong chat**, vì sang chat mới AI quên.
```

**Vì sao phải tách thư mục:** nếu file của 3 khách để chung một chỗ, AI có thể lấy bảng giá khách A viết cho khách B, vì hai file nằm cạnh nhau và tên gần giống nhau.

**Vì sao phải ghi vào file:** hôm nay nói trong chat "đổi sang giọng thân mật", ngày mai mở chat mới thì AI lại viết giọng trang trọng cũ. Context file (file ghi bối cảnh) là thứ AI đọc lại mỗi lần. Trên Claude Code đó là CLAUDE.md, trên web là phần hướng dẫn và file của Project. So với memory (bộ nhớ chạy ngầm), context file có ưu điểm là bạn nhìn thấy AI đang biết gì, tự sửa được, đồng nghiệp tiếp quản được ngay, và dán sang AI khác cũng dùng được.

**Khung thư mục mẫu:**

```
Thư mục chung (dùng cho mọi dự án)
├── CLAUDE.md        ← luật chung: giọng văn, dữ liệu cấm đưa ra ngoài
└── skills/          ← kỹ năng dùng chung: chấm bài, biên bản họp…
khach-a/             ← mỗi khách một thư mục
├── CLAUDE.md        ← bối cảnh riêng của khách
├── tai-lieu/        ← bảng giá, thuật ngữ, file từ khoá
├── vi-du/           ← 2–3 bài đã được duyệt
├── kiem-tra/        ← checklist soát trước khi gửi
└── so-loi.md        ← mỗi lần bị sửa: ghi luật + lý do
```

Claude Code đọc file CLAUDE.md chung (`~/.claude/CLAUDE.md`) trước, rồi đọc CLAUDE.md của thư mục đang mở ([nguồn](https://code.claude.com/docs/en/memory)).

**CLAUDE.md chuẩn gồm 7 mục ngắn:** tên dự án · dự án là gì (làm gì, bao lâu một lần) · người đọc · giọng văn · luật bắt buộc (mỗi dòng một luật, kèm lý do) · thế nào là đạt (thước đo kiểm được, ví dụ "leader sửa dưới 10%") · tài liệu trong thư mục (chỉ trỏ tên file, không chép nội dung dài vào).

Bốn nguyên tắc viết (khớp với tài liệu của Anthropic, [nguồn](https://code.claude.com/docs/en/memory)): dưới 200 dòng; viết cụ thể, kiểm được; không để hai luật mâu thuẫn, vì AI có thể chọn bừa một luật; việc nhiều bước thì tách thành skill.

**Dùng trên web, không cần Claude Code:** tạo Project trùng tên khách → dán nội dung CLAUDE.md vào phần hướng dẫn của Project → tải tài liệu, bài mẫu và checklist lên phần file.

Xem thêm: [tab Claude](#claude), Phần 5.1 "Projects", Phần 8.2 "Cấu trúc một Skill", Phần 9.3 "Các khái niệm cần biết".

```thu-ngay
Mở Claude Code trong thư mục của một khách (đã có sẵn tai-lieu/ và vi-du/) rồi dán câu dưới đây.
---
Đọc toàn bộ file trong thư mục này (tai-lieu/, vi-du/). Viết cho mình file CLAUDE.md DƯỚI 200 DÒNG, đúng 7 mục: Tên dự án · Dự án là gì · Người đọc · Giọng văn · Luật bắt buộc (mỗi dòng 1 luật + lý do) · Thế nào là đạt (thước đo kiểm được) · Tài liệu trong thư mục (chỉ trỏ tên file).
Thêm vào Luật bắt buộc 3 câu chặn bịa: chỉ dùng số liệu trong file, không có thì ghi [cần số liệu]; ghi nguồn cho từng con số, tên riêng, ngày tháng; không chắc thì đánh dấu [chưa kiểm].
Chỗ nào không suy ra được từ file thì để [cần điền], đừng tự nghĩ.
```

```trac-nghiem
? Khách góp ý "bài viết giọng cứng quá". Cách sửa bền nhất là gì?
- Nhắc AI trong chat hiện tại "viết mềm hơn"
+ Sửa dòng "Giọng văn" trong CLAUDE.md (hoặc phần hướng dẫn Project), rồi ghi vào sổ lỗi lý do
- Đổi sang model khác
> Lời nhắc trong chat mất khi mở chat mới. Sửa trong file thì mọi phiên sau đều dùng giọng mới.

? Một CLAUDE.md dài 600 dòng có vấn đề gì?
- Không sao, càng chi tiết càng tốt
+ Tốn bối cảnh và AI dễ bỏ qua luật; nên rút dưới 200 dòng, chuyển quy trình nhiều bước sang skill
- Claude Code sẽ báo lỗi không đọc được
> Anthropic khuyên mỗi file CLAUDE.md dưới 200 dòng, vì file dài làm AI ít tuân theo hơn.
```

### A.5. Việc máy đếm được thì giao script; muốn có skill thì tìm đồ có sẵn

```bai-hoc
id: hl-script-skill
cap: hl
nhan: Buổi học 10/12
thoi-gian: 6 phút
nho: Model mạnh chỉ nên làm **phần cần nghĩ** (đọc hiểu, viết, phán đoán). Việc **máy đếm được** (đếm chữ, đo mật độ, nén ảnh, chép lời) thì giao **script**, tức đoạn lệnh chạy trên máy, không tốn lượt AI. Muốn có skill tốt thì **tìm kho có sẵn trên GitHub**, soát 5 điều rồi chạy thử, đừng xây từ đầu.
```

**Chia việc SEO theo 3 loại:**

- **Việc có luật rõ** (lọc từ khoá trùng, bỏ dấu, đếm chữ, đo mật độ, kiểm robots.txt): giao script. Làm một lần, chạy mãi, kết quả lần nào cũng giống nhau.
- **Việc cần hiểu nghĩa** (gán ý định tìm kiếm, gom nhóm, viết bài, chấm bài): giao model, nhưng phải có thước đo để kiểm.
- **Việc bấm trình duyệt** (đăng bài lên CMS, gửi yêu cầu index): giao ít nhất và khoá chặt. Mỗi lần bấm gửi ra ngoài phải qua người duyệt.

Ví dụ script 0 token (không tốn lượt AI): chép lời cuộc họp bằng Whisper chạy ngay trên máy, rồi model chỉ đọc bản chép để rút ra quyết định và việc cần làm ([Whisper](https://github.com/openai/whisper)). Lưu ý từ thực tế: thu bằng micro phòng họp thì chữ sai nhiều, nên dùng micro gần người nói.

**Tìm skill có sẵn.** Tìm thẳng bằng tiếng Việt trên GitHub thì không ra, vì tên và mô tả kho viết bằng tiếng Anh. Hãy dịch nhu cầu thành từ khoá tiếng Anh + chữ "skill", ví dụ `seo audit skill claude`. Có 4 nơi tìm:

1. Hỏi AI có bật tìm web (nhanh nhất, nhưng phải mở link kiểm lại).
2. Chợ skill: [skills.sh](https://skills.sh) và [tessl.io](https://tessl.io/skills) (có chấm điểm chất lượng và độ an toàn).
3. GitHub, sắp xếp theo số sao.
4. Hỏi người đã dùng thật.

**Soát 5 điều trước khi cài:**

1. **Số sao:** nhiều người dùng thì lỗi được báo và sửa nhanh.
2. **Lần cập nhật gần nhất:** kho bỏ lâu dễ lệch với Claude mới. Con số "6 tháng" là kinh nghiệm, không phải quy định chính thức.
3. **Giấy phép:** MIT hay Apache 2.0 cho dùng cả trong công ty ([MIT](https://opensource.org/license/mit)). Không ghi giấy phép thì phải hỏi.
4. **README:** kho làm được gì, cần tài khoản hay API trả phí nào.
5. **Chạy thử riêng:** dùng thư mục trống và dữ liệu mẫu, không đụng dữ liệu khách.

Dùng tốt rồi thì **học cấu trúc** của nó: mở SKILL.md, references/ và scripts/ ra xem → giữ khung, thay luật, mẫu và checklist bằng của mình → thêm sổ lỗi tiếng Việt.

Ba kho được giới thiệu trong buổi học (số sao kiểm ngày 13/12/2026):

| Nhu cầu | Kho | Sao | Giấy phép |
|---|---|---|---|
| Tối ưu UX/UI | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | ~163.000 | MIT |
| Audit site SEO | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | ~35.600 | MIT |
| Viết content SEO | [TheCraigHewitt/seomachine](https://github.com/TheCraigHewitt/seomachine) | ~7.700 | MIT |

Xem thêm: [tab Claude](#claude), Phần 8.7 "An toàn khi dùng Skill" và Phần 12C "Viết script tự động hoá để đỡ tốn token".

```thu-ngay
Nhờ Claude (bật tìm web) tìm và so sánh skill trước khi cài.
---
Mình muốn [nhu cầu, ví dụ: audit kỹ thuật SEO cho website]. Tìm trên GitHub 3 kho skill cho Claude Code phù hợp (dùng từ khoá tiếng Anh + "skill claude"). Lập bảng cho mỗi kho: link · số sao · lần cập nhật gần nhất · giấy phép · cần tài khoản/API trả phí nào · làm được gì. Mở link thật để lấy số, không đoán. Chưa cài gì cả.
```

```trac-nghiem
? Việc nào nên giao cho script thay vì nhờ model mạnh làm mỗi lần?
+ Đếm số lần từ khoá xuất hiện trong 200 bài
- Viết mở bài hấp dẫn cho một bài blog
- Đánh giá bài viết có đúng ý định tìm kiếm không
> Đếm là việc có luật rõ, script làm đúng 100% và không tốn lượt AI. Hai việc còn lại cần hiểu nghĩa.

? Tìm được một kho skill 20.000 sao nhưng không ghi giấy phép. Nên làm gì?
- Cài luôn vì nhiều sao là uy tín
+ Chưa dùng cho việc công ty; hỏi tác giả hoặc chọn kho có giấy phép rõ (MIT, Apache 2.0)
- Chép code về rồi đổi tên
> Không có giấy phép nghĩa là chưa được phép dùng lại. Số sao không thay được giấy phép.
```

### A.6. Kiểm chứng các ý trong buổi học

Ngày kiểm: 13/12/2026. **Đúng** = khớp nguồn chính thống · **Đã cũ** = từng đúng nhưng nay đã đổi · **Sai** = trái với nguồn · **Chưa kiểm chứng được** = không có nguồn chính thống, hoặc là kinh nghiệm riêng. Không có ý nào Sai.

| Khẳng định | Nhãn | Nguồn / ghi chú |
|---|---|---|
| CLAUDE.md nên dưới 200 dòng, viết cụ thể, không để luật mâu thuẫn | Đúng | [code.claude.com/docs/en/memory](https://code.claude.com/docs/en/memory) |
| Claude Code đọc CLAUDE.md chung trước, của dự án sau | Đúng | [Như trên](https://code.claude.com/docs/en/memory) |
| Skill là thư mục có SKILL.md (bắt buộc), references/ và scripts/ (tuỳ chọn) | Đúng | [code.claude.com/docs/en/skills](https://code.claude.com/docs/en/skills) |
| Prompt chỉ nhắc, hook chặn chắc chắn | Đúng | Tài liệu ghi CLAUDE.md chỉ là bối cảnh; hook PreToolUse chặn được hành động. [hooks-guide](https://code.claude.com/docs/en/hooks-guide) |
| Sub-agent làm song song, gửi kết quả về | Đúng | Mỗi sub-agent có bối cảnh riêng, nhưng vẫn tính vào hạn mức của bạn. [sub-agents](https://code.claude.com/docs/en/sub-agents) |
| Research/Deep Research là ví dụ có sẵn sub-agent | Đúng với Claude; Chưa kiểm chứng được với ChatGPT/Gemini | [anthropic.com/engineering/multi-agent-research-system](https://www.anthropic.com/engineering/multi-agent-research-system) |
| Đưa thừa tài liệu thì AI rối và quên | Đúng | Gọi là "context rot". [Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) |
| Đang làm dở thì hết lượt | Đúng | Giới hạn theo phiên 5 tiếng và theo tuần, dùng chung cho claude.ai và Claude Code. [support.claude.com](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work) |
| Trước mỗi lần gọi tool, AI dừng lại nghĩ | Đúng | Gọi là "interleaved thinking". [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/extended-thinking) |
| Chữ "harness" chỉ lớp bao quanh model | Đúng | [Anthropic](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents). Cách chia 9 thành phần là của người dạy. |
| Project và memory có trên ChatGPT và Claude | Đúng | [Claude Projects](https://support.claude.com/en/articles/9517075-what-are-projects) · [ChatGPT Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) |
| Dùng Gem của Gemini làm hướng dẫn nền | **Đã cũ** (tài khoản cá nhân) | Gem chuyển thành skills từ 17/11/2026; Workspace doanh nghiệp chuyển vào 03/2027. [support.google.com](https://support.google.com/gemini/answer/18560919) |
| Lưu prompt hay thành Skill để cả team dùng | Đúng | Có trên mọi gói claude.ai, cần bật tính năng chạy code. [support.claude.com](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Link do ChatGPT đưa ra hay có đuôi utm_source=chatgpt.com | Đúng, nhưng không phải lúc nào cũng có | OpenAI không ghi trong tài liệu chính thức. [Seer Interactive](https://www.seerinteractive.com/insights/are-ai-sites-like-chatgpt-sending-your-website-traffic) |
| skills.sh và tessl.io là chợ skill | Đúng | [Vercel](https://vercel.com/changelog/introducing-skills-the-open-agent-skills-ecosystem) · [tessl.io](https://tessl.io/skills) |
| Giấy phép MIT cho dùng trong công ty | Đúng | [opensource.org/license/mit](https://opensource.org/license/mit) |
| Kho bỏ quá 6 tháng dễ lệch với Claude mới | Chưa kiểm chứng được | Kinh nghiệm thực tế, không có nguồn chính thức |
| Whisper chép lời được ngay trên máy | Đúng | [github.com/openai/whisper](https://github.com/openai/whisper). Trên máy M1 Pro, bản "medium" chạy chậm hơn thời lượng audio |

```the-on
Harness | Mọi thứ bao quanh model mà bạn chỉnh được: AI đọc gì, nhớ gì, dùng công cụ gì, bị chặn ở đâu
Agent loop | Vòng làm việc của agent: nghĩ, làm, xem kết quả, làm tiếp, xong việc mới dừng
Context rot | Càng nhồi nhiều chữ vào bối cảnh thì AI càng nhớ kém
Hook | Chốt kiểm tự động trong Claude Code, luôn chạy ở thời điểm cố định và có thể chặn hành động
Sổ lỗi | File ghi lỗi đã gặp: luật, lý do, cách áp dụng. Lỗi lặp lại thì chuyển thành hook
Ba câu chặn bịa | Chỉ dùng số trong file, không có thì ghi [cần số liệu]; ghi nguồn từng con số; không chắc thì ghi [chưa kiểm]
Bốn chỗ AI hay bịa | Số liệu, tên riêng, nguồn/link, ngày tháng
CLAUDE.md 7 mục | Tên dự án, dự án là gì, người đọc, giọng văn, luật bắt buộc, thế nào là đạt, tài liệu trong thư mục
Script 0 token | Đoạn lệnh chạy trên máy làm việc có luật rõ (đếm, đo, nén ảnh), không tốn lượt dùng AI
Soát 5 điều trước khi cài skill | Số sao, lần cập nhật, giấy phép, README, chạy thử trong thư mục trống
```

```thuc-hanh
id: hl-tuan-seo
cap: hl
nhan: Áp dụng trong tuần
tieu-de: Đưa một khách SEO từ "hỏi trong chat" lên "đóng gói dùng mãi"
mo-ta: Chọn khách đang chạy nhiều bài nhất. Mỗi ngày làm một bước, tổng khoảng 2–3 tiếng trong tuần. Che tên khách và số liệu nhạy cảm khi dùng AI ngoài công cụ công ty cho phép.
- Thứ 2: dựng thư mục khách (tai-lieu/, vi-du/, kiem-tra/, so-loi.md), nhờ Claude viết CLAUDE.md theo bài A.4 rồi tự điền chỗ [cần điền].
- Thứ 3: dán 3 câu chặn bịa vào CLAUDE.md hoặc phần hướng dẫn Project của mọi khách đang chạy.
- Thứ 4: viết 2 bài thật bằng brief ở bài A.3, bắt AI đưa dàn ý trước; đếm số lần phải sửa so với cách cũ.
- Thứ 5: chạy câu lệnh soát 4 chỗ hay bịa trên 3 bài sắp gửi khách; lỗi nào lặp thì ghi vào so-loi.md.
- Thứ 6: chạy câu lệnh tìm skill ở bài A.5 cho mảng audit SEO, đọc bảng so sánh, chưa cài vội.
- Cuối tuần: lỗi nào đã ghi 2 lần trở lên thì nhờ Claude Code biến thành hook (bài A.2).
```

## Effective context engineering for AI agents (Anthropic)

```hoc-lieu-muc
id: bm-context-engineering
loai: bookmark
thu-muc: Bookmark hay
tieu-de: Effective context engineering for AI agents (Anthropic)
mo-ta: Bối cảnh là tài nguyên có hạn: càng nhồi nhiều chữ AI càng nhớ kém. Bài gốc của Anthropic về cách đưa ít mà đúng.
ngay: 13/12/2026
chu-de: Context, Agent
link: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
```

```bookmark
link: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
nguon: Anthropic · chính thống
ngay-luu: 13/12/2026
chu-de: Context, Agent
vi-sao: Giải thích gốc rễ của chuyện "đưa thừa tài liệu thì AI rối", nền cho bài A.1.
- Bối cảnh là tài nguyên có hạn: thêm chữ thì lợi ích giảm dần.
- "Context rot": càng nhiều chữ trong bối cảnh, AI càng nhớ kém thông tin bên trong.
- Nên đưa ít mà đúng: tài liệu vừa đủ, hướng dẫn rõ, công cụ không chồng chéo nhau.
```

## Effective harnesses for long-running agents (Anthropic)

```hoc-lieu-muc
id: bm-harness-agents
loai: bookmark
thu-muc: Bookmark hay
tieu-de: Effective harnesses for long-running agents (Anthropic)
mo-ta: Nguồn chính thống của chữ "harness": cách Anthropic dựng khung cho agent chạy dài qua nhiều phiên.
ngay: 13/12/2026
chu-de: Agent, Harness
link: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
```

```bookmark
link: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
nguon: Anthropic · chính thống
ngay-luu: 13/12/2026
chu-de: Agent, Harness
vi-sao: Nguồn chính thống của chữ "harness" dùng trong buổi học.
- Anthropic gọi Claude Agent SDK là một "agent harness" đa năng.
- Việc dài được chia cho một agent khởi tạo và một agent làm từng phần qua nhiều phiên.
- Agent ghi tiến độ ra file để phiên sau đọc lại, giống ý "ghi vào context file" ở bài A.4.
```

## Quản lý CLAUDE.md (tài liệu Claude Code)

```hoc-lieu-muc
id: bm-claude-md
loai: bookmark
thu-muc: Bookmark hay
tieu-de: Quản lý CLAUDE.md (tài liệu Claude Code)
mo-ta: Trang gốc về cách viết CLAUDE.md: dưới 200 dòng, luật cụ thể, việc bắt buộc thì dùng hook.
ngay: 13/12/2026
chu-de: Claude Code, CLAUDE.md
link: https://code.claude.com/docs/en/memory
```

```bookmark
link: https://code.claude.com/docs/en/memory
nguon: Anthropic · chính thống
ngay-luu: 13/12/2026
chu-de: Claude Code, CLAUDE.md
vi-sao: Trang gốc cho các luật viết CLAUDE.md ở bài A.4.
- Mỗi file CLAUDE.md nên dưới 200 dòng, vì file dài làm AI ít tuân theo hơn.
- CLAUDE.md chung (~/.claude/CLAUDE.md) được đọc trước, CLAUDE.md của dự án đọc sau.
- Viết luật cụ thể, kiểm được, và rà để không có luật mâu thuẫn nhau.
- CLAUDE.md chỉ là bối cảnh; việc bắt buộc phải xảy ra thì dùng hook.
```

## Prompting 101 (Anthropic, video)

```hoc-lieu-muc
id: vd-prompting-101
loai: video
thu-muc: Video bài giảng
tieu-de: Prompting 101: dựng một prompt tốt từ con số 0
mo-ta: Hai kỹ sư Anthropic sửa dần một prompt đọc biên bản tai nạn xe, từ bản AI đoán sai thành tai nạn trượt tuyết tới bản trả lời chắc chắn, đúng khuôn. Học khung prompt 5 phần, thẻ XML, cách chống bịa và chốt định dạng đầu ra.
ngay: 15/12/2026
chu-de: Prompt, Chống bịa, XML
link: https://www.youtube.com/watch?v=ysPbXH0LpIE
```

```bookmark
link: https://www.youtube.com/watch?v=ysPbXH0LpIE
nguon: Anthropic (YouTube, Code w/ Claude 05/2025, 25 phút) · video · chính thống
ngay-luu: 15/12/2026
chu-de: Prompt, Chống bịa, XML
vi-sao: Xem cách người của Anthropic sửa prompt qua từng bản, áp được ngay cho prompt viết bài, phân tích số liệu SEO.
- Prompt tốt có 5 phần theo thứ tự: vai trò và nhiệm vụ → nội dung cần xử lý → hướng dẫn từng bước → ví dụ → nhắc lại điều quan trọng.
- Thông tin không đổi giữa các lần (mẫu biểu, quy chuẩn) nên đưa sẵn vào hướng dẫn nền để AI khỏi đoán.
- Dùng thẻ kiểu XML để tách các phần, giúp AI biết đâu là dữ liệu, đâu là yêu cầu.
- Chống bịa: cho phép AI nói "không chắc", bắt AI dẫn chứng từ dữ liệu, và chỉ định thứ tự đọc dữ liệu.
- Chốt định dạng đầu ra (bọc kết quả trong một thẻ) để máy hoặc người lấy đúng phần cần dùng.
```

Video là một buổi hướng dẫn trên sân khấu: hai kỹ sư của Anthropic nhận bài toán **đọc biên bản tai nạn xe bằng tiếng Thuỵ Điển và một hình vẽ tay, rồi kết luận xe nào có lỗi**. Họ sửa prompt qua 5 bản, mỗi bản thêm một phần, và chạy thử ngay để xem AI trả lời khác đi thế nào.

![Bài toán trong video: biên bản tai nạn có 17 ô đánh dấu và hình vẽ tay hiện trường](anh/p101-bai-toan-tai-nan.jpg)

*Ảnh cắt từ video (phút 01:50): bên trái là biên bản 17 ô đánh dấu, bên phải là hình vẽ tay vụ va chạm.*

| Bản | Thêm gì vào prompt | AI trả lời ra sao |
|---|---|---|
| 1 | Chỉ một câu: "xem biên bản, cho biết chuyện gì xảy ra" | Đoán nhầm thành **tai nạn trượt tuyết** (phút 02:40) |
| 2 | Vai trò, bối cảnh (xe hơi, biên bản tiếng Thuỵ Điển), giọng chắc chắn, không chắc thì đừng kết luận | Hiểu đúng là tai nạn xe, nhưng chưa dám kết luận ai có lỗi |
| 3 | Mô tả sẵn mẫu biểu: 2 cột cho 2 xe, ý nghĩa 17 dòng, người điền có thể khoanh hay gạch thay vì đánh dấu X | Đọc nhanh hơn, **kết luận xe B có lỗi** |
| 4 | Hướng dẫn từng bước: đọc biên bản trước, rồi mới xem hình vẽ | Lập luận chặt hơn, liệt kê từng ô |
| 5 | Nhắc lại điều quan trọng + bọc kết luận trong một thẻ riêng | Gọn, đúng khuôn, máy lấy kết quả được ngay |

### V1.1. Khung prompt 5 phần và "đưa sẵn điều không đổi"

```bai-hoc
id: hl-p101-khung-prompt
cap: hl
nhan: Video Prompting 101
thoi-gian: 7 phút
nho: Prompt giao việc nên đi theo thứ tự **vai trò & nhiệm vụ → nội dung → hướng dẫn từng bước → ví dụ → nhắc lại điều quan trọng**. Thứ gì **không đổi giữa các lần** (mẫu biểu, quy chuẩn) thì đưa sẵn vào hướng dẫn nền, AI sẽ đọc đúng và bớt đoán.
```

**Vì sao bản đầu sai?** Prompt chỉ có một câu, AI không biết mình đang ở bối cảnh nào nên phải đoán. Hai kỹ sư nhấn mạnh viết prompt là việc **thử, xem kết quả, sửa** (phút 03:10): mỗi lần AI sai là một gợi ý để thêm thông tin vào prompt.

Khung họ khuyên dùng khi muốn AI làm trúng ngay trong một lần gửi (phút 04:24):

![Slide khung prompt 5 phần trong video](anh/p101-khung-prompt.jpg)

*Ảnh cắt từ video (phút 05:05): năm phần của một prompt.*

| # | Phần | Ví dụ khi nhờ AI viết bài chuẩn SEO |
|---|---|---|
| 1 | Vai trò và nhiệm vụ, 1–2 câu | "Bạn là biên tập viên SEO, viết bài cho trang dịch vụ X" |
| 2 | Nội dung cần xử lý (thay đổi mỗi lần) | Outline, từ khoá chính, bài đối thủ |
| 3 | Hướng dẫn chi tiết, từng bước | Đọc outline → viết H2 → chèn từ khoá → soát độ dài |
| 4 | Ví dụ (không bắt buộc) | Một đoạn mở bài mẫu đã được khách duyệt |
| 5 | Nhắc lại điều quan trọng nhất | "Không bịa số liệu, giữ đúng giọng văn của thương hiệu" |

*Cột ví dụ là của người tóm tắt, không có trong video.*

**Đưa sẵn điều không đổi.** Mẫu biểu tai nạn lần nào cũng giống nhau, chỉ cách điền là khác. Nên họ viết sẵn mô tả mẫu biểu vào **system prompt** (hướng dẫn nền AI đọc trước mọi câu hỏi). Kết quả: AI bớt tốn công đoán mẫu biểu là gì và đọc chuẩn hơn (phút 08:47). Họ cũng gợi ý phần cố định này hợp để dùng **prompt caching** (lưu đệm phần prompt lặp lại, gửi lại đỡ tốn chi phí).

Áp vào việc SEO: quy chuẩn viết bài của công ty, bộ tiêu chí chấm điểm, cấu trúc file báo cáo… là "thứ không đổi", nên để trong hướng dẫn của Project hoặc skill, không dán lại mỗi lần.

```thu-ngay
Lấy một prompt bạn đang dùng (viết bài, viết meta, phân tích số liệu) và cho AI sắp lại theo khung 5 phần.
---
Đây là prompt mình đang dùng: [dán prompt]. Hãy sắp lại theo 5 phần: (1) vai trò và nhiệm vụ, (2) nội dung cần xử lý, (3) hướng dẫn từng bước, (4) ví dụ, (5) nhắc lại điều quan trọng nhất. Phần nào mình còn thiếu thì ghi [CẦN BỔ SUNG: …] chứ đừng tự bịa. Cuối cùng chỉ ra phần nào không đổi giữa các lần dùng để mình đưa vào hướng dẫn nền của Project.
```

```trac-nghiem
? Bạn nhờ AI phân tích báo cáo Search Console mỗi tuần, lần nào cũng dán lại giải thích các cột Clicks, Impressions, CTR, Position. Nên làm gì?
- Viết prompt dài hơn mỗi lần
+ Đưa phần giải thích các cột vào hướng dẫn nền của Project, mỗi tuần chỉ dán số liệu mới
- Đổi sang model mạnh hơn
> Giải thích các cột không đổi giữa các tuần, giống mẫu biểu tai nạn trong video. Để sẵn trong hướng dẫn nền giúp AI đọc đúng và bạn khỏi dán lại.

? Trong video, bản prompt đầu tiên làm AI đoán nhầm thành tai nạn trượt tuyết. Nguyên nhân chính là gì?
+ Prompt không cho AI biết bối cảnh (tai nạn xe, biên bản bảo hiểm)
- Model chưa đủ mạnh để đọc tiếng Thuỵ Điển
- Ảnh tải lên bị mờ
> AI chỉ dựa vào những gì được đưa. Thêm vai trò và bối cảnh ở bản 2 là AI hiểu đúng ngay.
```

### V1.2. Thẻ XML, ví dụ mẫu và ba cách chặn AI bịa

```bai-hoc
id: hl-p101-xml-chong-bia
cap: hl
nhan: Video Prompting 101
thoi-gian: 8 phút
nho: Dùng **thẻ kiểu XML** (vd `<du_lieu>…</du_lieu>`) để tách các phần trong prompt. Chặn bịa bằng 3 cách: **cho phép nói "không chắc"**, **bắt dẫn chứng từ dữ liệu**, và **chỉ định thứ tự đọc** (đọc phần rõ ràng trước, phần mơ hồ sau).
```

**Thẻ XML là gì?** Là cặp nhãn mở/đóng bọc quanh một phần nội dung, ví dụ `<outline>…</outline>`. Giống tiêu đề mục giúp người đọc dễ theo dõi, thẻ giúp AI biết đâu là dữ liệu, đâu là yêu cầu, và nhắc lại được phần đó ở chỗ khác trong prompt (phút 09:41). Markdown cũng dùng được, nhưng thẻ XML có ưu điểm là ghi rõ bên trong chứa gì.

![Slide cách sắp xếp thông tin trong prompt bằng thẻ XML](anh/p101-the-xml.jpg)

*Ảnh cắt từ video (phút 09:50): dùng thẻ XML để tách các phần của prompt.*

**Ví dụ mẫu (few-shot).** Với ca khó mà người có kinh nghiệm xử lý đúng còn AI hay sai, hãy đưa ca đó kèm cách giải thích vào prompt làm ví dụ (phút 13:11). Mỗi lần AI sai một kiểu mới, thêm một ví dụ cho kiểu đó. Trong thực tế có thể cần hàng chục ví dụ.

**Ba cách chặn AI bịa** được đưa vào phần nhắc cuối prompt (phút 16:06):

| Cách | Trong video | Áp vào việc SEO |
|---|---|---|
| Cho phép nói "không chắc" | Hình vẽ khó hiểu thì nói là không đọc được, đừng đoán | "Không có số liệu thì ghi 'chưa có số liệu', đừng ước lượng" |
| Bắt dẫn chứng | Kết luận gì cũng phải chỉ ra ô nào trong biên bản đã được đánh dấu | "Mỗi nhận định phải ghi rõ lấy từ cột nào, dòng nào của báo cáo" |
| Chỉ định thứ tự đọc | Đọc biên bản (rõ ràng) trước, rồi mới xem hình vẽ (mơ hồ) | Đọc số liệu GSC trước, rồi mới đọc ghi chú của khách để giải thích |

Thứ tự đọc là phát hiện quan trọng nhất của nhóm làm demo (phút 17:20): người thật cũng không nhìn hình vẽ trước, vì hình vẽ chỉ có nghĩa khi đã biết đây là vụ tai nạn xe nào. Một tác dụng phụ: khi được dặn "soát kỹ từng ô", AI liệt kê đủ cả 17 ô. Nếu không cần dài vậy thì phải sửa lại lời dặn.

```thu-ngay
Thêm phần chống bịa vào một prompt phân tích số liệu bạn đang dùng.
---
Mình sẽ dán dữ liệu trong thẻ <du_lieu></du_lieu>. Hãy làm theo thứ tự: (1) đọc bảng số liệu trước, liệt kê các con số chính; (2) sau đó mới đọc ghi chú trong thẻ <ghi_chu></ghi_chu> để giải thích. Mỗi nhận định phải ghi rõ lấy từ dòng/cột nào. Chỗ nào dữ liệu không đủ thì ghi "chưa đủ dữ liệu để kết luận", không ước lượng.
<du_lieu>[dán số liệu]</du_lieu>
<ghi_chu>[dán ghi chú]</ghi_chu>
```

```trac-nghiem
? AI viết báo cáo traffic và tự thêm câu "traffic giảm do Google cập nhật thuật toán" dù dữ liệu không nói vậy. Dòng nào nên thêm vào prompt?
- "Hãy viết báo cáo thật chuyên nghiệp"
+ "Mỗi nguyên nhân phải chỉ ra số liệu chứng minh; không có thì ghi 'chưa rõ nguyên nhân'"
- "Hãy suy nghĩ thật kỹ"
> Bắt dẫn chứng và cho phép nói "chưa rõ" là hai cách chặn bịa được dùng trong video.

? Trong video, vì sao họ dặn AI đọc biên bản trước rồi mới xem hình vẽ?
- Vì biên bản ngắn hơn
+ Vì hình vẽ mơ hồ, chỉ hiểu đúng khi đã biết bối cảnh từ biên bản
- Vì AI không đọc được hình vẽ
> Đọc phần rõ ràng trước tạo bối cảnh để hiểu phần mơ hồ, giống cách một người thẩm định sẽ làm.
```

### V1.3. Chốt định dạng đầu ra (và 2 mẹo đã cũ)

```bai-hoc
id: hl-p101-dinh-dang
cap: hl
nhan: Video Prompting 101
thoi-gian: 6 phút
nho: Muốn dùng kết quả cho bước sau (đưa vào bảng, vào phần mềm), hãy **bọc phần kết luận trong một thẻ riêng**, ví dụ `<ket_luan>…</ket_luan>`. Mẹo "viết sẵn chữ đầu câu trả lời" (prefill) trong video **không còn dùng được trên các model Claude mới**.
```

**Định dạng đầu ra.** Người làm dữ liệu chỉ cần phần kết luận để lưu vào cơ sở dữ liệu, không cần phần lập luận. Bản cuối của prompt dặn AI bọc kết luận trong một thẻ riêng; phần lập luận vẫn giữ để AI suy nghĩ đủ bước, nhưng phần mềm chỉ lấy phần trong thẻ (phút 20:11).

![Phần hướng dẫn quan trọng ở cuối prompt, có dòng dặn bọc kết luận trong thẻ final_verdict](anh/p101-dinh-dang-ket-qua.jpg)

*Ảnh cắt từ video (phút 21:20): phần "Important guidelines" ở cuối prompt, dòng cuối dặn bọc kết luận trong thẻ riêng.*

Áp vào việc SEO: khi nhờ AI viết meta description cho 50 URL, dặn "mỗi URL trả về đúng một dòng trong thẻ `<meta>`" để dán thẳng vào Google Sheet, khỏi phải lọc lời dẫn.

**Hai mẹo trong video đã cũ** (video quay tháng 5/2025, xem bảng kiểm chứng):

- **Prefill** (viết sẵn chữ mở đầu câu trả lời cho AI, phút 22:15): các model Claude từ đời 4.6 trở đi báo lỗi khi gửi kiểu này qua API. Thay bằng *structured outputs* (tính năng ép kết quả đúng khuôn) hoặc dặn rõ trong prompt.
- **Extended thinking** (cho AI thời gian suy nghĩ trước khi trả lời, phút 23:23): ý chính vẫn đúng — đọc phần suy nghĩ của AI để biết nó hiểu sai ở đâu rồi sửa prompt. Nhưng từ đời 4.6, Claude chuyển sang *adaptive thinking*: AI tự quyết nghĩ nhiều hay ít, mình chỉnh bằng mức *effort* (độ chịu khó) thay vì đặt số token.

```thu-ngay
Thử chốt định dạng đầu ra cho việc viết meta description hàng loạt.
---
Viết meta description cho các URL dưới đây, mỗi cái 145–160 ký tự, có từ khoá chính. Được phép suy nghĩ trước, nhưng với mỗi URL hãy trả kết quả cuối cùng trong thẻ <meta url="…">…</meta>, mỗi thẻ một dòng, để mình chép thẳng vào Google Sheet.
[dán danh sách URL + từ khoá chính]
```

```trac-nghiem
? Bạn cần AI chấm 100 bài viết và chỉ muốn lấy điểm số để dán vào Sheet. Cách nào ổn nhất theo video?
- Dặn AI "trả lời ngắn thôi"
+ Cho AI lập luận thoải mái nhưng bọc điểm số cuối cùng trong một thẻ riêng như <diem>…</diem>
- Cấm AI giải thích để đỡ tốn chữ
> Phần lập luận giúp AI chấm chuẩn hơn; thẻ riêng giúp bạn lấy đúng con số. Video dùng đúng cách này với thẻ kết luận.

? Mẹo nào trong video không nên áp dụng nguyên xi với các model Claude mới?
- Bọc dữ liệu bằng thẻ XML
+ Prefill: viết sẵn chữ mở đầu câu trả lời của AI
- Cho phép AI nói "không chắc"
> Theo tài liệu Anthropic, gửi prefill tới các model từ đời 4.6 trở đi sẽ bị báo lỗi; nên dùng structured outputs hoặc dặn trong prompt.
```

```the-on
Prompt engineering | Cách viết và sắp xếp yêu cầu để AI làm đúng việc mình muốn, làm qua nhiều vòng thử và sửa
System prompt | Hướng dẫn nền AI đọc trước mọi câu hỏi; hợp để chứa thứ không đổi như quy chuẩn, mẫu biểu
Thẻ XML | Cặp nhãn mở/đóng như <du_lieu>…</du_lieu> để tách các phần trong prompt
Few-shot | Đưa vài ví dụ mẫu (đầu vào + cách xử lý đúng) để AI học theo
Prefill | Viết sẵn chữ mở đầu câu trả lời cho AI; không còn dùng được trên model Claude mới
Prompt caching | Lưu đệm phần prompt lặp lại để gửi lại nhanh hơn, rẻ hơn
```

### V1.4. Kiểm chứng các ý trong video

Ngày kiểm: 15/12/2026. **Đúng** = khớp nguồn chính thống · **Đã cũ** = từng đúng nhưng nay đã đổi · **Chưa kiểm chứng được** = kinh nghiệm riêng, chưa có nguồn chính thống. Không có ý nào Sai.

| Ý trong video | Kết quả | Nguồn |
|---|---|---|
| Thẻ XML giúp Claude hiểu cấu trúc prompt | Đúng | [Tài liệu Anthropic: dùng thẻ XML](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/use-xml-tags) |
| Đưa ví dụ mẫu, cho AI nói "không biết" để giảm bịa | Đúng | [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) |
| Prefill để ép định dạng đầu ra | Đã cũ: model từ đời 4.6 báo lỗi khi prefill, nên dùng structured outputs | [Migration guide](https://platform.claude.com/docs/en/about-claude/models/migration-guide), [Increase output consistency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/increase-consistency) |
| Extended thinking trên Claude 3.7 và Claude 4 | Đã cũ: từ đời 4.6 chuyển sang *adaptive thinking* (AI tự quyết nghĩ bao nhiêu, chỉnh bằng mức *effort*); từ đời 4.7 không còn đặt số token cho phần suy nghĩ | [Adaptive thinking](https://platform.claude.com/docs/en/build-with-claude/adaptive-thinking), [What's new in Claude 4.6](https://platform.claude.com/docs/en/about-claude/models/whats-new-claude-4-6) |
| Phần prompt cố định hợp với prompt caching | Đúng | [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) |
| Đọc dữ liệu rõ ràng trước, phần mơ hồ sau thì kết luận chuẩn hơn | Chưa kiểm chứng được: kinh nghiệm từ một demo, chưa thấy tài liệu chính thức nói riêng | — |
