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
nguon: Buổi training nội bộ ngày 10/12/2026, 90 phút (không có bản ghi công khai)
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

```so-do
kieu: hai-ben
tieu-de: Bộ não thì không sửa được, nhưng phần bao quanh nó (harness) thì bạn tự chỉnh được
giua: bao quanh
trai: Model, "bộ não"
- Claude, ChatGPT, Gemini
- Bạn không sửa được
- Đổi model không gỡ được lỗi do thiếu bối cảnh
phai: *Harness, phần bạn chỉnh được
- Hướng dẫn nền (system prompt)
- Tài liệu đưa vào (context)
- Project để lưu bối cảnh
- Skill và tìm web
```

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

```so-do
kieu: luong
tieu-de: Ba nấc xử lý một lỗi AI hay lặp lại: từ ghi chép tới chặn tự động
- Gặp lỗi lần đầu | ghi vào sổ lỗi
- Ghi rồi vẫn lặp | chuyển thành hook
- *Hook chạy mỗi lần | tự sửa, hoặc chặn và báo
```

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

```so-do
kieu: luong
tieu-de: Người và AI thay phiên nhau. Ba ô màu tím là ba lần bạn phải can thiệp
- *Bạn: nói rõ đề bài | brief đủ ý, một mục tiêu
- AI: đưa dàn ý | chưa viết vội
- *Bạn: chốt dàn ý | hoặc chọn 1 trong 2–3 phương án
- AI: làm bài | theo dàn ý đã chốt
- *Bạn: kiểm 4 chỗ hay bịa | số liệu, tên, nguồn, ngày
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

```so-do
kieu: luong
tieu-de: Mỗi phiên mới, Claude Code đọc luật chung trước rồi mới đọc luật riêng của khách
- Mở phiên mới | trong thư mục khách
- Đọc CLAUDE.md chung | giọng văn, điều cấm
- Đọc CLAUDE.md của khách | bối cảnh riêng
- *Làm việc đúng luật | không cần nhắc lại trong chat
```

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

```so-do
kieu: luong
tieu-de: Từ tìm skill có sẵn tới skill của riêng mình
- Tìm bằng từ khoá tiếng Anh | + "skill claude"
- Soát 5 điều | sao, cập nhật, giấy phép…
- Chạy thử riêng | thư mục trống, dữ liệu mẫu
- *Học cấu trúc | giữ khung, thay luật của mình
```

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
nguon: Anthropic Engineering · Effective context engineering for AI agents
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
nguon: Anthropic Engineering · Effective harnesses for long-running agents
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
nguon: Tài liệu Claude Code · Manage Claude's memory (CLAUDE.md)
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
nguon: Anthropic · Prompting 101 (YouTube, Code w/ Claude 05/2025)
loai: video
anh: anh/bia-prompting-101.jpg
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

```so-do
kieu: vong
tieu-de: Viết prompt là một vòng lặp: thử, xem AI sai ở đâu, thêm đúng thông tin còn thiếu
giua: Sửa qua 5 bản
- *Viết prompt | bắt đầu từ bản đơn giản
- Chạy thử | trên dữ liệu thật
- Xem AI sai ở đâu | vd đoán nhầm bối cảnh
- Thêm thông tin còn thiếu | bối cảnh, mẫu biểu, thứ tự
```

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

```so-do
kieu: luong
tieu-de: Khung prompt 5 phần, đọc từ trái sang phải
- *Vai trò & nhiệm vụ | 1–2 câu đầu tiên
- Nội dung cần xử lý | thay đổi mỗi lần
- Hướng dẫn từng bước | làm gì trước, gì sau
- Ví dụ mẫu | không bắt buộc
- *Nhắc lại điều quan trọng | đặt ở cuối
```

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

```so-do
kieu: luong
tieu-de: Thứ tự đọc chống bịa: phần rõ ràng trước, phần mơ hồ sau, kết luận phải có dẫn chứng
- Đọc biên bản | phần rõ ràng
- Liệt kê điều chắc chắn | ô nào đã đánh dấu
- Xem hình vẽ | phần mơ hồ
- Đối chiếu hai nguồn | có khớp không
- *Kết luận + dẫn chứng | không chắc thì nói không chắc
```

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

```so-do
kieu: hai-ben
tieu-de: Ép AI trả lời đúng khuôn: cách trong video đã cũ và cách nên dùng bây giờ
giua: nay
trai: Prefill (trong video, đã cũ)
- Viết sẵn chữ mở đầu câu trả lời cho AI
- Model Claude từ đời 4.6 trở đi báo lỗi khi gửi kiểu này
phai: *Cách nên dùng
- Dặn rõ trong prompt: bọc kết quả trong một thẻ riêng
- Lập trình viên dùng structured outputs để ép đúng khuôn
- Phần lập luận vẫn giữ, chỉ lấy phần trong thẻ
```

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

## Claude Code tự edit video từ A–Z (Vincent Do, video)

```hoc-lieu-muc
id: vd-claude-code-edit-video
nguon: Vincent Do | AI & SEO · Hướng dẫn Claude Code tự edit video (YouTube, 12/2026)
loai: video
anh: anh/bia-claude-code-edit-video.jpg
thu-muc: Video bài giảng
tieu-de: Claude Code tự edit video: từ thư mục trống tới Short có phụ đề
mo-ta: Hướng dẫn 50 phút dùng Claude Code và 4 công cụ mã nguồn mở để cắt khoảng lặng, học phong cách video viral, dựng chữ chạy, phụ đề tiếng Việt, rồi biến góp ý thành skill để video sau ít phải sửa.
ngay: 15/12/2026
chu-de: Claude Code, Dựng video, Skill
link: https://www.youtube.com/watch?v=yifADE7GevM
```

```bookmark
link: https://www.youtube.com/watch?v=yifADE7GevM
nguon: Vincent Do | AI & SEO (YouTube, 12/2026, 50 phút) · video · cộng đồng
ngay-luu: 15/12/2026
chu-de: Claude Code, Dựng video, Skill
vi-sao: Quy trình dựng video bằng Claude Code rất gần việc làm video ngắn cho fanpage; phần "góp ý → skill" áp dụng được cho mọi việc lặp lại.
- Claude Code dựng video bằng HTML/CSS chứ không vẽ từng khung hình như Veo, Sora, nên chữ tiếng Việt, logo và màu thương hiệu giữ đúng.
- Bộ đồ nghề gồm 4 công cụ mã nguồn mở: cắt khoảng lặng và câu vấp, soi phong cách video viral, dựng chuyển động, chữ viết tay.
- Claude luôn lập bảng đề xuất cắt cho người duyệt trước rồi mới cắt.
- Sau mỗi video, cho Claude tổng kết các góp ý thành skill và sổ bài học để video sau ít phải sửa.
- Theo kinh nghiệm người làm: video dưới 3 phút thì gói 20 USD đủ, video 20–30 phút dễ chạm giới hạn phiên 5 tiếng.
```

Video hướng dẫn trọn quy trình: mở một thư mục trống trong Claude Code, cài bộ công cụ, rồi để Claude **tự cắt, tự dựng, tự gắn phụ đề** một video ngắn từ file quay màn hình. Người làm chỉ duyệt và góp ý. Đây là video của một kênh cộng đồng (không phải Anthropic), nên các con số chi phí là trải nghiệm riêng của người làm.

```so-do
kieu: luong
tieu-de: 5 giai đoạn dựng video bằng Claude Code. Ô màu tím là chỗ người làm phải duyệt
- Chuẩn bị | cài 4 công cụ, viết CLAUDE.md
- *Cắt thô | duyệt bảng đề xuất cắt
- Học phong cách | soi 1 video viral
- Dựng | chữ chạy, phụ đề, khung 9:16
- *Sửa và đúc kết | góp ý → skill
```

| Giai đoạn | Việc chính | Người làm làm gì |
|---|---|---|
| 0. Chuẩn bị | Tạo thư mục, cài 4 công cụ, viết CLAUDE.md (bộ luật cho Claude) | Chạy 1 câu lệnh cài đặt |
| 1. Cắt thô | Bóc lời, tìm khoảng lặng và câu vấp, đề xuất chỗ cắt | **Duyệt bảng đề xuất** |
| 2. Học phong cách | Soi một video viral: bố cục, màu, hiệu ứng | Chọn video mẫu thật sự viral |
| 3. Dựng | Chữ chạy, chữ viết tay, phụ đề màu, cắt khung dọc 9:16 | Chọn màu thương hiệu |
| 4. Sửa và đúc kết | Nhận góp ý, sửa, rồi ghi thành skill và sổ bài học | Góp ý cụ thể |

### V2.1. Vì sao Claude Code dựng được video, và cần chuẩn bị gì

```bai-hoc
id: hl-ccv-chuan-bi
cap: hl
nhan: Video Claude Code edit video
thoi-gian: 6 phút
nho: Claude Code **viết code HTML/CSS để dựng video** từ cảnh quay thật, không tự vẽ khung hình như Veo hay Sora, nên **chữ tiếng Việt, logo, màu thương hiệu không bị méo**. Vì chạy ngay trên máy nên Claude đọc và cắt được file video của bạn.
```

**Hai kiểu "AI làm video" khác nhau** (phút 02:36):

```so-do
kieu: hai-ben
tieu-de: Hai kiểu "AI làm video": vẽ mới từng khung hình và ghép cảnh thật bằng code
giua: khác nhau
trai: AI tạo video (Veo, Sora…)
- Vẽ ra từng khung hình mới
- Chữ tiếng Việt dễ sai dấu, logo dễ méo
- Người nói ước tính đắt gấp 10–50 lần qua API
- Hợp với cảnh minh hoạ không có thật
phai: *Claude Code dựng video
- Ghép cảnh quay thật với chữ, hình bằng HTML/CSS
- Dùng font và logo thật nên giữ đúng
- Tính vào hạn mức gói Claude đang dùng
- Hợp với video người thật nói, hướng dẫn, review
```

Người nói chia 4 dạng video làm được, trong đó dễ áp dụng nhất là: cắt video dài thành Short có hiệu ứng và phụ đề màu, và video không lộ mặt do AI tự tìm cảnh, minh hoạ rồi ghép (phút 00:50).

**Chuẩn bị** (phút 04:27 – 10:00):

- Mở tab Code trong app Claude trên máy tính, chọn một thư mục làm việc.
- Cài **4 công cụ mã nguồn mở** bằng một câu lệnh nhờ Claude chạy (xem bảng kiểm chứng): HyperFrames của HeyGen (dựng video bằng HTML), herk-edit-kit (cắt khoảng lặng, câu vấp), rea-video (soi phong cách video mẫu), tegaki (hiệu ứng chữ viết tay).
- Máy: người nói khuyên Mac từ 16GB RAM; Windows cần card đồ hoạ từ 8GB; Mac 8GB chỉ nên làm video ngắn.
- Viết **CLAUDE.md** cho thư mục: luật Claude phải theo, ví dụ luôn dùng font tiếng Việt có dấu, không cắt cụt chữ cuối câu. Sau khi cài, nhờ Claude dựng thử một câu "xin chào Việt Nam" để soát font.

```thu-ngay
Chưa cần cài gì: nhờ Claude lên sẵn "bộ luật" cho thư mục dựng video của bạn.
---
Mình sắp dùng Claude Code để dựng video ngắn dọc 9:16 cho fanpage (người thật nói, tiếng Việt). Hãy viết giúp file CLAUDE.md cho thư mục dự án gồm: cấu trúc thư mục (input, reference, work, output), luật về font tiếng Việt có dấu, luật cắt (không cắt cụt chữ cuối câu, chừa nhịp thở), luật màu thương hiệu [điền mã màu], và quy định luôn lập bảng đề xuất cắt cho mình duyệt trước khi cắt. Viết ngắn, dưới 60 dòng.
```

```trac-nghiem
? Vì sao video Claude Code dựng giữ đúng chữ tiếng Việt và logo hơn video do Veo, Sora tạo ra?
- Vì Claude Code dùng model vẽ hình tốt hơn
+ Vì Claude Code ghép cảnh thật và chữ bằng HTML/CSS với font, ảnh logo thật, không vẽ lại từng khung hình
- Vì Claude Code chỉ làm được video tiếng Việt
> Veo, Sora tự vẽ khung hình nên chữ và logo dễ méo. Claude Code viết code để đặt chữ, logo thật lên cảnh quay thật.

? Bạn muốn Claude luôn dùng font tiếng Việt có dấu cho mọi video trong thư mục. Nên ghi luật này ở đâu?
+ Trong file CLAUDE.md của thư mục
- Nhắc lại trong mỗi câu chat
- Đổi tên file video có chữ "tiếng Việt"
> CLAUDE.md là bộ luật Claude đọc mỗi khi làm việc trong thư mục đó, ghi một lần là dùng mãi.
```

### V2.2. Quy trình dựng một video ngắn: cắt thô → học phong cách → dựng

```bai-hoc
id: hl-ccv-quy-trinh
cap: hl
nhan: Video Claude Code edit video
thoi-gian: 8 phút
nho: Claude **bóc lời, tìm khoảng lặng và câu vấp, lập bảng đề xuất cắt để bạn duyệt** rồi mới cắt. Muốn video đẹp, cho Claude **soi một video viral thật** để học bố cục, màu, hiệu ứng, rồi áp vào video của mình. Luôn **thử trên 2 phút đầu** trước khi chạy cả video.
```

**Bước 1: cắt khoảng lặng và câu vấp** (phút 11:02). Người nói đưa file quay màn hình (nhẹ, chạy nhanh hơn bản 4K). Claude chạy Whisper (công cụ nghe giọng nói và chép thành chữ) để bóc lời, tìm chỗ nói vấp, nói lặp và khoảng lặng, rồi **lập bảng các đoạn đề xuất bỏ, chưa cắt gì**. Ví dụ trong video: khoảng 6 phút lời nói, Claude đề xuất bỏ khoảng 26 giây (gồm 10,5 giây lặng).

```so-do
kieu: luong
tieu-de: Quy trình dựng một video ngắn. Hai ô màu tím là lúc Claude dừng lại chờ bạn
- Quay màn hình | file nhẹ, chạy nhanh
- Bóc lời | Whisper nghe và chép chữ
- *Bảng đề xuất cắt | bạn duyệt
- Cắt + làm mờ | che thông tin riêng
- Học phong cách | từ video viral
- Dựng | chữ, phụ đề, khung 9:16
- *Bản xem thử | bạn góp ý
```

![Claude lập bảng các đoạn đề xuất bỏ, có mốc thời gian và câu còn lại, chờ người duyệt](anh/ccv-de-xuat-cat.jpg)

*Ảnh cắt từ video (phút 13:00): bảng đề xuất cắt gồm mốc thời gian, câu bỏ và câu giữ lại. Người làm duyệt xong Claude mới cắt.*

Ba lưu ý của người nói:

- Whisper nghe tiếng Việt chưa chuẩn (vd nghe sai chữ "Claude"), nhưng Claude tự sửa theo ngữ cảnh.
- Cắt quá sát làm chuyển cảnh bị giật, nên dặn thêm "chừa nhịp, đừng cắt sát" và ghi luật đó vào skill (phút 14:14).
- Claude tự hỏi có cần làm mờ thông tin cá nhân trên màn hình không; nên trả lời có (phút 17:01).

**Bước 2: học phong cách từ video viral** (phút 19:01). Dán link một video ngắn đang viral vào công cụ rea-video. Claude tải về, cắt từng cảnh, rồi viết báo cáo: video chia mấy phần, bố cục chữ, bảng màu, kiểu chuyển cảnh. Nên mở cuộc chat mới cho bước này để đỡ tốn bối cảnh (context).

![Màn hình Claude dựng video theo phong cách vừa học, bên phải là báo cáo phân tích video mẫu](anh/ccv-phan-tich-style.jpg)

*Ảnh cắt từ video (phút 25:00): bên trái Claude lên danh sách việc để dựng bản demo, bên phải là báo cáo phân tích phong cách video mẫu.*

**Bước 3: dựng** (phút 23:36). Claude đọc các skill, viết kịch bản cảnh theo lời thoại, cắt khung dọc 9:16 từ cảnh 4K, thêm chữ chạy, chữ viết tay, phụ đề màu theo màu thương hiệu, rồi mở bản xem thử. Video mẫu ra 17 cảnh và 86 cụm phụ đề.

*Áp vào việc marketing (ví dụ của người tóm tắt):* lấy một video livestream hay buổi chia sẻ dài, nhờ Claude cắt thành 3–5 Short theo phong cách của một kênh đối thủ đang làm tốt.

```thu-ngay
Học phong cách từ video viral mà chưa cần cài công cụ: chỉ cần lời thoại và mô tả.
---
Đây là lời thoại của một video ngắn đang viral trong ngành mình: [dán lời thoại]. Mô tả hình ảnh mình quan sát được: [bố cục, màu, chữ trên màn hình]. Hãy phân tích: video chia mấy đoạn, mỗi đoạn dài bao lâu, câu mở đầu giữ chân người xem bằng cách nào, chữ trên màn hình xuất hiện lúc nào. Sau đó lập "công thức" 5–7 dòng để mình áp vào video tiếp theo của mình về [chủ đề].
```

```trac-nghiem
? Trong quy trình ở video, Claude làm gì ngay sau khi tìm ra các câu vấp và khoảng lặng?
- Cắt luôn để tiết kiệm thời gian
+ Lập bảng các đoạn đề xuất bỏ để người làm duyệt trước
- Gửi video lên YouTube
> Người làm duyệt bảng xong Claude mới cắt. Cách "đề xuất trước, làm sau" giúp không mất đoạn quan trọng.

? Video sau khi cắt bị giật ở chỗ chuyển câu. Cách xử lý theo video là gì?
- Đổi sang công cụ cắt khác
+ Dặn Claude chừa nhịp, không cắt sát, và ghi luật này vào skill để lần sau tự làm
- Bỏ bước cắt khoảng lặng
> Người nói thêm ghi chú "đừng cắt sát" và đưa vào skill, để lỗi này không lặp lại ở video sau.
```

### V2.3. Biến góp ý thành skill: vòng lặp tự cải thiện

```bai-hoc
id: hl-ccv-gop-y-skill
cap: hl
nhan: Video Claude Code edit video
thoi-gian: 7 phút
nho: Góp ý bản nháp **cụ thể, đánh số từng ý**. Xong mỗi video, nhờ Claude **tổng kết: làm đúng gì, sai gì, giữ gì, sửa gì**, rồi ghi vào skill, CLAUDE.md và một **thư mục "learning"** (sổ bài học). Video đầu lâu nhất; càng về sau càng ít phải sửa.
```

```so-do
kieu: vong
tieu-de: Vòng lặp tự cải thiện: mỗi video kết thúc bằng bước đúc kết, video sau ít phải sửa hơn
giua: Video sau ít sửa hơn
- Dựng bản nháp | theo skill hiện có
- Góp ý đánh số | cụ thể từng ý
- Claude sửa | đến khi chốt
- *Đúc kết | ghi vào skill + sổ learning
```

**Góp ý bản nháp** (phút 28:11). Người nói đưa một danh sách 8 góp ý đánh số, ví dụ:

| Góp ý | Kiểu góp ý |
|---|---|
| Đổi font viết tay sang font chuyên nghiệp hợp ngành | Phong cách |
| Bớt tiếng hiệu ứng "tích tích" lặp lại | Âm thanh |
| Đầu người không được lòi ra ngoài khung bo góc | Lỗi kỹ thuật |
| Đổi tím sang cam đất cho hợp màu thương hiệu | Màu sắc |
| Khi đang thao tác máy tính thì cắt thẳng cảnh quay màn hình, chữ đặt phía dưới | Bố cục |
| Bỏ bớt từ đệm "thì, là" nhưng giữ nhịp nói tự nhiên | Lời |

**Đúc kết thành skill** (phút 36:03). Sau khi chốt video, nhờ Claude xem lại toàn bộ quá trình góp ý và ghi ra bài học. Luật chung đưa vào skill hoặc CLAUDE.md, còn từng lỗi cụ thể ghi vào thư mục "learning". Ví dụ người nói nêu: lần trước bỏ sót lỗi đầu lòi khỏi khung, nên từ nay phải tự soát lỗi này trước khi đưa bản nháp (phút 37:29).

Người nói cho biết video đầu tiên tốn thời gian nhất, còn từ video thứ ba, thứ tư Claude đã nắm gu của người làm (phút 45:49).

*Áp vào việc khác (ví dụ của người tóm tắt):* cách này dùng được cho mọi việc lặp lại như viết bài, làm báo cáo, thiết kế banner: góp ý theo danh sách đánh số, cuối việc nhờ Claude cập nhật skill.

```thu-ngay
Cuối một việc vừa làm xong với Claude (bài viết, báo cáo, video), nhờ Claude đúc kết góp ý thành luật dùng lại.
---
Mình vừa góp ý cho bạn nhiều lần trong cuộc trò chuyện này. Hãy xem lại toàn bộ và lập 4 nhóm: (1) bạn làm đúng ngay từ đầu, (2) mình phải sửa và sửa ở đâu, (3) luật nên giữ cho mọi lần sau, (4) lỗi cụ thể cần tự soát trước khi đưa bản nháp. Với nhóm 3, viết sẵn đoạn để mình dán vào skill hoặc CLAUDE.md. Với nhóm 4, viết thành checklist ngắn.
```

```trac-nghiem
? Sau khi chốt video đầu tiên, việc nào giúp video thứ hai ít phải sửa nhất?
- Xoá cuộc chat cũ để Claude làm lại từ đầu
+ Nhờ Claude tổng kết góp ý thành luật trong skill/CLAUDE.md và ghi lỗi cụ thể vào sổ bài học
- Dùng lại nguyên prompt cũ, không thay đổi gì
> Bộ nhớ tự động của Claude không chắc giữ đủ từng góp ý. Ghi rõ thành luật trong skill, CLAUDE.md hay thư mục bài học thì lần sau Claude chắc chắn đọc lại.

? Cách góp ý nào giúp Claude sửa đúng nhất?
- "Chưa đẹp lắm, làm lại nhé"
+ Danh sách đánh số, mỗi ý nói rõ chỗ nào sai và muốn thành thế nào
- Gửi lại video mẫu và không nói gì thêm
> Góp ý cụ thể, đánh số giúp Claude sửa từng ý và sau đó tổng kết lại được thành luật.
```

### V2.4. Chi phí, chọn gói và nhận định

```bai-hoc
id: hl-ccv-chi-phi
cap: hl
nhan: Video Claude Code edit video
thoi-gian: 4 phút
nho: Theo trải nghiệm của người nói: video ngắn vài phút thì **gói 20 USD đủ**; video dài 20–30 phút dễ **chạm giới hạn phiên 5 tiếng**, nên tháng đầu dùng **gói 100 USD** để làm nhiều và hoàn thiện quy trình, sau đó có thể hạ gói. Đây là kinh nghiệm cá nhân, không phải số liệu chính thức.
```

```so-do
kieu: hai-ben
tieu-de: Chọn gói theo kinh nghiệm của người làm video (không phải số liệu chính thức)
giua: khi làm nhiều
trai: Gói 20 USD
- Đủ cho video ngắn, dưới khoảng 3 phút
- Video 20–30 phút dễ chạm giới hạn phiên 5 tiếng
phai: *Gói 100 USD (tháng đầu)
- Làm nhiều video để hoàn thiện quy trình
- Sau 3–4 video Claude nắm gu, có thể hạ gói
- Vẫn rẻ hơn thuê ngoài theo người nói
```

| Nội dung | Người nói chia sẻ | Phút |
|---|---|---|
| Một video ngắn 2 phút | Khoảng 1% hạn mức tuần của tài khoản 100 USD, quy ra khoảng 30.000 đồng | 03:19 |
| Video dài | Vài chục nghìn đồng tiền token (khi dùng model 5.5) | 47:09 |
| Gói 20 USD | Đủ cho video dưới khoảng 3 phút | 44:07 |
| Video 20–30 phút | Dễ chạm giới hạn phiên 5 tiếng, phải chờ phiên sau | 44:07 |
| Tháng đầu | Khuyên gói 100 USD (khoảng 2,5 triệu đồng, thực trả cao hơn do thuế, phí thẻ) | 45:49 |
| So với thuê ngoài | 6–8 video ngắn thuê ngoài khoảng 8–10 triệu đồng; tự làm rẻ hơn 3–5 lần | 45:49 |

**Nhận định của người nói** (phút 47:09): chi phí dựng video bằng AI sẽ tiến gần về 0, ai cũng làm được; khác biệt nằm ở nội dung, gu thẩm mỹ và công sức của con người. Đây là dự đoán, không có số liệu kèm theo.

```thu-ngay
Ước lượng xem tự dựng video bằng Claude có đáng không, trước khi nâng gói.
---
Mỗi tháng mình cần khoảng [số] video ngắn dài [số] phút và [số] video dài [số] phút. Hiện mình [thuê ngoài với giá … / tự dựng mất … giờ mỗi video]. Hãy lập bảng so sánh 3 phương án: gói Pro 20 USD, gói Max 100 USD, tiếp tục cách cũ. Tính cả thời gian mình phải duyệt và góp ý. Chỗ nào thiếu số liệu thì ghi [CẦN SỐ LIỆU], đừng tự đoán.
```

```trac-nghiem
? Bạn dựng một video 25 phút bằng Claude Code trên gói 20 USD và bị dừng giữa chừng. Theo video, nguyên nhân khả dĩ nhất là gì?
- Video quá dài nên Claude Code không xử lý được
+ Chạm giới hạn dùng của phiên 5 tiếng, phải chờ phiên sau hoặc dùng gói cao hơn
- Máy tính hết dung lượng ổ cứng
> Người nói chia sẻ video 20–30 phút dễ chạm trần phiên 5 tiếng trên gói thấp; hạn mức theo phiên 5 tiếng là thông tin chính thức của Anthropic.
```

**Lưu ý khi xem:** kênh có giới thiệu bộ kit tặng kèm và các khoá học trả phí ở phần mô tả video. Bốn công cụ trong video đều là mã nguồn mở, tải trực tiếp trên GitHub được (link ở bảng kiểm chứng).

```the-on
HyperFrames | Công cụ mã nguồn mở của HeyGen, dựng video bằng HTML/CSS để AI điều khiển được
Khoảng lặng / câu vấp | Đoạn im lặng hoặc nói lặp, nói sai cần cắt bỏ cho video gọn
Whisper | Công cụ nghe giọng nói và chép thành chữ, dùng để bóc lời video
Khung 9:16 | Khung dọc dùng cho TikTok, Reels, Shorts
CLAUDE.md | File luật Claude tự đọc mỗi khi làm việc trong thư mục đó
Thư mục learning | Sổ ghi lỗi cụ thể đã gặp để Claude tự soát ở các video sau
Giới hạn phiên 5 tiếng | Hạn mức dùng Claude tính theo từng khung 5 giờ, hết thì phải chờ phiên sau
```

### V2.5. Kiểm chứng các ý trong video

Ngày kiểm: 15/12/2026. **Đúng** = khớp nguồn chính thống · **Chưa kiểm chứng được** = kinh nghiệm riêng của người nói, chưa có nguồn chính thống. Không có ý nào Sai.

| Ý trong video | Kết quả | Nguồn |
|---|---|---|
| HyperFrames là công cụ mã nguồn mở của HeyGen, dựng video bằng HTML/CSS cho AI | Đúng | [github.com/heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) |
| herk-edit-kit cắt khoảng lặng và câu vấp, cho người duyệt trước khi cắt | Đúng | [github.com/nateherkai/herk-edit-kit](https://github.com/nateherkai/herk-edit-kit) |
| rea-video phân tích video mẫu theo từng cảnh | Đúng | [github.com/JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video) |
| tegaki tạo hiệu ứng chữ viết tay | Đúng | [github.com/KurtGokhan/tegaki](https://github.com/KurtGokhan/tegaki) |
| Hạn mức Claude tính theo phiên 5 tiếng và theo tuần | Đúng | [support.claude.com](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work) |
| Có gói 20 USD (Pro) và gói 100 USD (Max) mỗi tháng | Đúng. Giá niêm yết bằng USD, chưa gồm thuế; Max dùng gấp 5 lần Pro. Gói cao nhất nay đổi tên thành Ultra (200 USD) | [claude.com/pricing](https://claude.com/pricing), [Gói Max](https://support.claude.com/en/articles/11049741-what-is-the-max-plan), [Ultra](https://claude.com/changelog/ultra-plan) |
| Video 2 phút tốn khoảng 1% hạn mức tuần; gói 20 USD đủ cho video dưới 3 phút | Chưa kiểm chứng được: phụ thuộc độ dài, số lần sửa, model đang chọn | — |
| Tạo video bằng AI (Veo, Sora) qua API đắt gấp 10–50 lần | Chưa kiểm chứng được: ước tính của người nói | — |
| Yêu cầu máy: Mac 16GB, Windows card đồ hoạ 8GB | Chưa kiểm chứng được: kinh nghiệm riêng, các công cụ không ghi yêu cầu này | — |
