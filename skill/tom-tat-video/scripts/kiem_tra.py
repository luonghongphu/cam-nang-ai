#!/usr/bin/env python3
"""Máy tự soát mục mới trong hoc-lieu.md trước khi cho Phú xem — không tốn token.

Dùng: python3 kiem_tra.py <repo cẩm nang> --muc <id hoc-lieu-muc> [--loi-thoai <loi-thoai.txt>]
Soát: khuôn các khối, id trùng, trắc nghiệm, thẻ ôn, ảnh (có thật, ≤200KB, có mô tả), link,
      thông tin nội bộ, chép nguyên văn lời thoại (≥15 chữ liền), mốc phút vượt độ dài video,
      ngày "Cập nhật lần cuối". Mã thoát 1 nếu có LỖI (phải sửa), 0 nếu chỉ có CẢNH BÁO hoặc sạch.
"""
import argparse, datetime, json, os, re, sys, unicodedata

LOAI = {"bookmark", "video", "tai-lieu", "buoi-hoc"}
NOI_BO = [r"drive\.google\.com", r"docs\.google\.com",
          r"[\w.+-]+@[\w-]+\.[\w.]+", r"(?<!\d)0\d{9}(?!\d)", r"localhost", r"/Users/"]
# Tên công ty, công cụ nội bộ: để trong file riêng trên máy (KHÔNG đưa vào repo công khai), mỗi dòng một từ.
_TU = os.path.expanduser("~/.tom-tat-video/tu-noi-bo.txt")
if os.path.exists(_TU):
    NOI_BO += [r"\b" + re.escape(w.strip()) + r"\b" for w in open(_TU, encoding="utf-8") if w.strip()]
loi, canh_bao = [], []


def err(m): loi.append(m)
def warn(m): canh_bao.append(m)


def khoi(text):
    """[(ngôn ngữ, nội dung, dòng bắt đầu)] các khối ``` ; báo khối chưa đóng."""
    out, lines, i = [], text.split("\n"), 0
    while i < len(lines):
        m = re.match(r"^```([\w-]*)\s*$", lines[i])
        if m:
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"):
                j += 1
            if j >= len(lines):
                err(f"dòng {i+1}: khối ```{m.group(1)} chưa đóng")
                break
            out.append((m.group(1), "\n".join(lines[i + 1:j]), i + 1))
            i = j + 1
        else:
            i += 1
    return out


def truong(body):
    d = {}
    for l in body.split("\n"):
        m = re.match(r"^([a-z-]+):\s*(.*)$", l)
        if m and m.group(1) not in d:
            d[m.group(1)] = m.group(2).strip()
    return d


def chuan(s):
    s = unicodedata.normalize("NFC", s.lower())
    return re.findall(r"\w+", s)


def giay(m):
    p = [int(x) for x in m.split(":")]
    return sum(v * 60 ** i for i, v in enumerate(reversed(p)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("--muc", required=True)
    ap.add_argument("--loi-thoai")
    ap.add_argument("--thong-tin", help="thong-tin.json để soát mốc phút")
    a = ap.parse_args()
    f = os.path.join(a.repo, "hoc-lieu.md")
    full = open(f, encoding="utf-8").read()

    # ----- toàn file: id trùng, ngày cập nhật -----
    all_ids = {}
    for lang, body, ln in khoi(full):
        if lang in ("hoc-lieu-muc", "bai-hoc", "thuc-hanh"):
            i = truong(body).get("id")
            if i:
                if i in all_ids:
                    err(f"id '{i}' bị trùng (dòng {all_ids[i]} và {ln})")
                all_ids.setdefault(i, ln)
    hom_nay = datetime.date.today().strftime("%d/%m/%Y")
    m = re.search(r"Cập nhật lần cuối:\s*(\S+)", full)
    if not m or m.group(1) != hom_nay:
        warn(f"dòng 'Cập nhật lần cuối' chưa là {hom_nay}")

    # ----- tách đúng mục cần soát -----
    parts = re.split(r"(?m)^(?=## )", full)
    muc = [p for p in parts if re.search(rf"(?m)^id:\s*{re.escape(a.muc)}\s*$", p)]
    if not muc:
        err(f"không thấy mục có id: {a.muc}"); return ket_thuc()
    sec = muc[0]
    blocks = khoi(sec)
    if not blocks or blocks[0][0] != "hoc-lieu-muc":
        err("ngay dưới tiêu đề ## phải là khối ```hoc-lieu-muc")
    else:
        d = truong(blocks[0][1])
        for k in ("id", "loai", "thu-muc", "tieu-de", "mo-ta", "ngay", "chu-de"):
            if not d.get(k):
                err(f"hoc-lieu-muc thiếu '{k}:'")
        if d.get("loai") and d["loai"] not in LOAI:
            err(f"loai '{d['loai']}' không hợp lệ ({', '.join(sorted(LOAI))})")
        if d.get("ngay") and not re.fullmatch(r"\d{2}/\d{2}/\d{4}", d["ngay"]):
            err("ngay phải dạng dd/mm/yyyy")
        if len(d.get("mo-ta", "")) > 260:
            warn("mo-ta dài quá 260 ký tự, thẻ chỉ hiện ~3 dòng")
        if d.get("anh"):
            if not re.fullmatch(r"anh/[\w.-]+", d["anh"]):
                err("anh (bìa thẻ) phải dạng anh/<ten>.jpg")
            elif not os.path.exists(os.path.join(a.repo, d["anh"])):
                err(f"ảnh bìa {d['anh']} không có trong repo")
        elif d.get("loai") == "video":
            warn("video chưa có ảnh bìa thẻ (anh:) — chạy cat_anh.py --bia (không có thì trang tự vẽ bìa)")
        if not d.get("nguon") and not d.get("link"):
            err("thiếu cả 'nguon:' lẫn 'link:' — đầu bài sẽ không có dòng Nguồn tóm tắt")
        elif not d.get("nguon"):
            warn("nên thêm 'nguon:' (tên nguồn dễ đọc) — dòng Nguồn tóm tắt đang chỉ hiện tên miền")
        if not re.fullmatch(r"[a-z0-9-]+", d.get("id", "x")):
            err("id chỉ dùng chữ thường không dấu và gạch ngang")
    if sec.count("\n## ") > 0:
        err("trong một mục không được có thêm tiêu đề ## (dùng ### trở xuống)")

    so_bai = 0
    for lang, body, ln in blocks:
        d = truong(body)
        if lang == "bai-hoc":
            so_bai += 1
            for k in ("id", "cap", "thoi-gian", "nho"):
                if not d.get(k):
                    err(f"bai-hoc dòng ~{ln}: thiếu '{k}:'")
            if d.get("cap") == "hl":
                if not d.get("id", "").startswith("hl-"):
                    err(f"bai-hoc '{d.get('id')}': cap hl thì id phải bắt đầu 'hl-'")
                if not d.get("nhan"):
                    err(f"bai-hoc '{d.get('id')}': thiếu 'nhan:'")
        elif lang == "bookmark":
            for k in ("link", "nguon", "ngay-luu", "chu-de", "vi-sao"):
                if not d.get(k):
                    err(f"bookmark thiếu '{k}:'")
            n = len(re.findall(r"(?m)^- ", body))
            if not 1 <= n <= 5:
                warn(f"bookmark có {n} ý (nên 3–5)")
            if "utm_" in d.get("link", ""):
                warn("link còn đuôi utm_")
        elif lang == "trac-nghiem":
            for q in [c for c in re.split(r"\n\s*\n", body.strip()) if c.strip()]:
                ql = q.strip().split("\n")
                head = ql[0][:50]
                if not ql[0].startswith("?"):
                    err(f"trac-nghiem dòng ~{ln}: câu phải bắt đầu bằng '? '"); continue
                dung = sum(l.startswith("+") for l in ql)
                sai = sum(l.startswith("-") for l in ql)
                if dung != 1:
                    err(f"câu '{head}…' có {dung} đáp án đúng (phải đúng 1)")
                if sai < 1:
                    err(f"câu '{head}…' chưa có đáp án sai")
                if not any(l.startswith(">") for l in ql):
                    warn(f"câu '{head}…' thiếu giải thích '>'")
        elif lang == "the-on":
            for l in body.strip().split("\n"):
                if l.strip() and l.count("|") != 1:
                    err(f"the-on: dòng '{l[:40]}' phải đúng dạng 'Thuật ngữ | giải thích'")
        elif lang == "so-do":
            k = d.get("kieu", "luong")
            muc_ = re.findall(r"(?m)^- ", body)
            if k not in ("luong", "vong", "hai-ben"):
                err(f"so-do dòng ~{ln}: kieu '{k}' không hợp lệ (luong | vong | hai-ben)")
            elif k == "luong" and not 2 <= len(muc_) <= 9:
                err(f"so-do luong dòng ~{ln}: cần 2–9 bước, đang có {len(muc_)}")
            elif k == "vong" and not 3 <= len(muc_) <= 6:
                err(f"so-do vong dòng ~{ln}: cần 3–6 bước, đang có {len(muc_)}")
            elif k == "hai-ben" and not (re.search(r"(?m)^trai:", body) and re.search(r"(?m)^phai:", body)):
                err(f"so-do hai-ben dòng ~{ln}: thiếu 'trai:' hoặc 'phai:'")
            if not d.get("tieu-de"):
                warn(f"so-do dòng ~{ln}: nên có 'tieu-de:' (chú thích dưới hình)")
            for l in body.split("\n"):
                t = l[2:].split("|")[0] if l.startswith("- ") else ""
                if len(t) > 60:
                    warn(f"so-do dòng ~{ln}: ô '{t[:30]}…' dài quá 60 ký tự, hình sẽ chật")
        elif lang == "thu-ngay":
            if "\n---\n" not in "\n" + body + "\n":
                err(f"thu-ngay dòng ~{ln}: thiếu dòng '---' ngăn mô tả và câu lệnh mẫu")

    # ----- đủ phần cho mỗi bài (bookmark/tài liệu ngắn không có bài học thì bỏ qua) -----
    loai_muc = truong(blocks[0][1]).get("loai") if blocks else ""
    ngan = loai_muc in ("bookmark", "tai-lieu") and so_bai == 0
    ten = {lang for lang, _, _ in blocks} | ({"trac-nghiem", "thu-ngay", "the-on"} if ngan else set())
    for can, ten_vn in (("trac-nghiem", "trắc nghiệm"), ("thu-ngay", "thử ngay"), ("the-on", "thẻ ôn")):
        if can not in ten:
            warn(f"mục chưa có khối {can} ({ten_vn})")
    if so_bai:
        for lang in ("trac-nghiem", "thu-ngay"):
            n = sum(1 for l, _, _ in blocks if l == lang)
            if n < so_bai:
                warn(f"{so_bai} bài nhưng chỉ {n} khối {lang}")

    # ----- ảnh -----
    anh = re.findall(r"!\[([^\]]*)\]\(([^)\s]+)\)", sec)
    so_do = sum(1 for l, _, _ in blocks if l == "so-do") + len(re.findall(r"::diagram:\w+::", sec))
    if so_do == 0 and not ngan:
        err("mục chưa có sơ đồ minh hoạ nào (khối so-do) — ảnh chụp màn hình không thay được sơ đồ")
    elif so_bai and so_do < so_bai:
        warn(f"{so_bai} bài nhưng chỉ {so_do} sơ đồ — nên mỗi bài có ít nhất 1")
    for mm in re.finditer(r"(?m)^(?!```)[^\n]*?```[^\n]*", sec):
        err(f"có ``` nằm giữa dòng (khối sẽ không hiện): '{mm.group(0)[-50:]}'")
    for alt, p in anh:
        if not alt.strip():
            err(f"ảnh {p} thiếu mô tả trong ![...]")
        if re.match(r"https?://", p):
            warn(f"ảnh {p} lấy từ web ngoài — nên lưu vào anh/")
            continue
        fp = os.path.join(a.repo, p)
        if not os.path.exists(fp):
            err(f"ảnh {p} không có trong repo")
        elif os.path.getsize(fp) > 200 * 1024:
            err(f"ảnh {p} nặng {os.path.getsize(fp)//1024}KB (>200KB)")

    # ----- nội bộ -----
    for pat in NOI_BO:
        for mm in re.finditer(pat, sec, re.I):
            err(f"có thể là thông tin nội bộ/riêng tư: '{mm.group(0)}' — trang công khai")

    # ----- mốc phút -----
    if a.thong_tin and os.path.exists(a.thong_tin):
        dd = json.load(open(a.thong_tin, encoding="utf-8")).get("do_dai")
        if dd:
            maxs = giay(dd)
            for mm in re.finditer(r"\b(\d{1,2}:\d{2}(?::\d{2})?)\b", sec):
                if giay(mm.group(1)) > maxs + 5:
                    err(f"mốc {mm.group(1)} vượt độ dài video ({dd})")

    # ----- chép nguyên văn -----
    if a.loi_thoai and os.path.exists(a.loi_thoai):
        src = chuan(re.sub(r"\[\d[\d:]*\]", " ", open(a.loi_thoai, encoding="utf-8").read()))
        grams = {" ".join(src[i:i + 15]) for i in range(len(src) - 14)}
        # bỏ khối thu-ngay (câu lệnh mẫu) khỏi phép so
        body = re.sub(r"```thu-ngay.*?```", " ", sec, flags=re.S)
        w = chuan(body)
        hit = [" ".join(w[i:i + 15]) for i in range(len(w) - 14) if " ".join(w[i:i + 15]) in grams]
        if hit:
            err(f"có {len(hit)} đoạn ≥15 chữ chép nguyên văn lời thoại, vd: \"{hit[0]}\" — viết lại bằng lời mình")

    print(f"Mục {a.muc}: {so_bai} bài, {sum(1 for l,_,_ in blocks if l=='so-do')} sơ đồ, {len(anh)} ảnh, "
          f"{sum(1 for l,_,_ in blocks if l=='trac-nghiem')} khối trắc nghiệm")
    return ket_thuc()


def ket_thuc():
    for m in loi:
        print("❌ LỖI:", m)
    for m in canh_bao:
        print("⚠️  CẢNH BÁO:", m)
    if not loi and not canh_bao:
        print("✅ Sạch, không thấy lỗi.")
    sys.exit(1 if loi else 0)


if __name__ == "__main__":
    main()
