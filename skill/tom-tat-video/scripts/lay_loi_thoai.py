#!/usr/bin/env python3
"""Lấy lời thoại (transcript) gọn của một video để Claude tóm tắt, tốn ít token.

Dùng:  python3 lay_loi_thoai.py <link YouTube | đường dẫn file video/âm thanh> --out <thư mục>
Ra:    <out>/loi-thoai.txt   từng đoạn ~60 giây, dạng "[mm:ss] lời nói..."
       <out>/thong-tin.json  tiêu đề, kênh, độ dài, link, chương (chapters), mô tả ngắn
       <out>/phan-XX.txt     (lời thoại > ~45.000 token) chia phần theo chương để trợ lý phụ tóm
Mã thoát: 0 ok · 2 sai đầu vào · 3 link Drive (tải về trước) · 4 thiếu công cụ · 5 không có lời thoại
"""
import argparse, glob, html, json, os, re, shutil, subprocess, sys, time

HOME = os.path.expanduser("~/.tom-tat-video")
YTDLP = os.path.join(HOME, "bin", "yt-dlp")
VENV_BIN = os.path.join(HOME, "venv", "bin")


def ffmpeg_path():
    p = shutil.which("ffmpeg")
    if p:
        return p
    py = os.path.join(VENV_BIN, "python")
    if os.path.exists(py):
        r = subprocess.run([py, "-c", "import imageio_ffmpeg as f;print(f.get_ffmpeg_exe())"],
                           capture_output=True, text=True)
        if r.returncode == 0:
            return r.stdout.strip()
    return None


def fmt(t):
    t = int(t)
    h, m, s = t // 3600, t % 3600 // 60, t % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def ts(x):
    p = x.replace(",", ".").split(":")
    p = [float(v) for v in p]
    while len(p) < 3:
        p.insert(0, 0)
    return p[0] * 3600 + p[1] * 60 + p[2]


def parse_vtt(path):
    """Trả về [(giây, câu)], bỏ thẻ và dòng lặp của phụ đề tự động (cuộn chữ)."""
    out, last = [], ""
    cue_t, buf = None, []

    def flush():
        nonlocal last
        if cue_t is None:
            return
        for line in buf:
            line = html.unescape(re.sub(r"<[^>]+>", "", line)).strip()
            line = re.sub(r"\s+", " ", line)
            if not line or line == last or line in ("[Music]", "[Âm nhạc]"):
                continue
            # phụ đề tự động hay lặp lại đoạn đầu của dòng trước
            if last and line.startswith(last):
                line = line[len(last):].strip()
                if not line:
                    continue
            out.append((cue_t, line))
            last = line

    for raw in open(path, encoding="utf-8", errors="ignore"):
        raw = raw.rstrip("\n")
        m = re.match(r"^(\d[\d:.,]+)\s+-->\s+(\d[\d:.,]+)", raw)
        if m:
            flush()
            cue_t, buf = ts(m.group(1)), []
        elif raw.strip() == "":
            flush()
            cue_t, buf = None, []
        elif cue_t is not None:
            buf.append(raw)
    flush()
    return out


def gom_doan(lines, giay=60):
    doan, cur, start = [], [], None
    for t, s in lines:
        if start is None:
            start = t
        cur.append(s)
        if t - start >= giay and re.search(r"[.?!…]$", s) or t - start >= giay * 1.6:
            doan.append((start, " ".join(cur)))
            cur, start = [], None
    if cur:
        doan.append((start, " ".join(cur)))
    # bỏ từ đệm (uh, um, ừm…) cho đỡ tốn token, không đổi nghĩa
    sach = lambda x: re.sub(r"\s+", " ", re.sub(r"(?i)(?<![\w])(uh|um|uhm|ừm|ờm)[,.]?(?![\w])", "", x)).strip()
    return [(t, sach(s)) for t, s in doan]


def chon_phu_de(info):
    """Ưu tiên: phụ đề người làm (vi > ngôn ngữ gốc > en) > tự động theo ngôn ngữ gốc. Chỉ tải 1 bản."""
    lang = (info.get("language") or "").split("-")[0]
    subs = {k: v for k, v in (info.get("subtitles") or {}).items() if k != "live_chat"}
    auto = info.get("automatic_captions") or {}
    for want in ["vi", lang, "en"]:
        for k in subs:
            if want and k.split("-")[0] == want:
                return k, False
    if subs:
        return next(iter(subs)), False
    for k in [f"{lang}-orig", lang, "en-orig", "en", "vi"]:
        if k in auto:
            return k, True
    origs = [k for k in auto if k.endswith("-orig")]
    return (origs[0], True) if origs else (None, None)


def youtube(url, out):
    if not os.path.exists(YTDLP):
        print("THIẾU CÔNG CỤ: chưa có yt-dlp ở", YTDLP, "→ chạy scripts/cai-dat.sh"); sys.exit(4)
    base = os.path.join(out, "v")
    r = subprocess.run([YTDLP, "--skip-download", "--write-info-json", "--no-warnings", "-o", base, url],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print("LỖI đọc video:", r.stderr.strip()[-400:]); sys.exit(2)
    info = json.load(open(base + ".info.json", encoding="utf-8"))
    k, is_auto = chon_phu_de(info)
    if not k:
        print("KHÔNG CÓ PHỤ ĐỀ trên YouTube → tải âm thanh để Whisper nghe.")
        r = subprocess.run([YTDLP, "-x", "-f", "ba", "--no-warnings", "--ffmpeg-location", ffmpeg_path() or "",
                            "-o", base + ".%(ext)s", url], capture_output=True, text=True)
        files = [f for f in glob.glob(base + ".*") if not f.endswith(".json")]
        if not files:
            print("LỖI tải âm thanh:", r.stderr[-300:]); sys.exit(5)
        return info, whisper(files[0], out), "whisper"
    for lan in range(3):
        r = subprocess.run([YTDLP, "--skip-download", "--no-warnings", "--sub-format", "vtt",
                            "--write-auto-subs" if is_auto else "--write-subs", "--sub-langs", k,
                            "-o", base, url], capture_output=True, text=True)
        vtt = glob.glob(base + "*.vtt")
        if vtt:
            break
        if "429" in r.stderr and lan < 2:
            time.sleep(20 * (lan + 1)); continue
        print("LỖI tải phụ đề:", r.stderr.strip()[-300:]); sys.exit(5)
    nguon = f"phụ đề {'tự động' if is_auto else 'do người làm'} ({k})"
    return info, parse_vtt(vtt[0]), nguon


def whisper(media, out):
    ff = ffmpeg_path()
    exe = os.path.join(VENV_BIN, "mlx_whisper")
    if not ff or not os.path.exists(exe):
        print("THIẾU CÔNG CỤ: cần ffmpeg + mlx_whisper → chạy scripts/cai-dat.sh --whisper"); sys.exit(4)
    wav = os.path.join(out, "am-thanh.wav")
    subprocess.run([ff, "-y", "-loglevel", "error", "-i", media, "-vn", "-ac", "1", "-ar", "16000", wav], check=True)
    model = os.environ.get("WHISPER_MODEL", "mlx-community/whisper-large-v3-turbo")
    subprocess.run([exe, wav, "--model", model, "--output-format", "vtt", "--output-dir", out,
                    "--output-name", "whisper", "--verbose", "False"], check=True)
    os.remove(wav)
    return parse_vtt(os.path.join(out, "whisper.vtt"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("nguon")
    ap.add_argument("--out", required=True)
    ap.add_argument("--phut-moi-phan", type=int, default=40)
    ap.add_argument("--nguong-chu", type=int, default=32000, help="số chữ lời thoại tối thiểu mới chia phần")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    src = a.nguon.strip()

    if re.search(r"drive\.google\.com|docs\.google\.com", src):
        print("LINK DRIVE: hãy tải file về máy bằng kết nối Google Drive (download_file_content) "
              "rồi chạy lại script với đường dẫn file đó."); sys.exit(3)
    if re.match(r"https?://", src):
        info, lines, cach = youtube(src, a.out)
    else:
        info = {}
    if re.match(r"https?://", src):
        meta = {"tieu_de": info.get("title"), "kenh": info.get("channel") or info.get("uploader"),
                "do_dai": fmt(info.get("duration") or 0), "link": info.get("webpage_url") or src,
                "ngay_dang": info.get("upload_date"), "ngon_ngu": info.get("language"),
                "chuong": [{"luc": fmt(c["start_time"]), "ten": c["title"]} for c in info.get("chapters") or []],
                "mo_ta": (info.get("description") or "")[:1500]}
    else:
        path = os.path.expanduser(src)
        if not os.path.exists(path):
            print("KHÔNG THẤY FILE:", path); sys.exit(2)
        lines, cach = whisper(path, a.out), "Whisper nghe trên máy"
        meta = {"tieu_de": os.path.splitext(os.path.basename(path))[0], "file": os.path.abspath(path)}

    if len(lines) < 5:
        print("LỜI THOẠI QUÁ ÍT — video có thể không có tiếng nói. Dừng, không tóm tắt."); sys.exit(5)
    meta["cach_lay_loi_thoai"] = cach
    doan = gom_doan(lines)
    txt = "\n".join(f"[{fmt(t)}] {s}" for t, s in doan)
    open(os.path.join(a.out, "loi-thoai.txt"), "w", encoding="utf-8").write(txt + "\n")
    json.dump(meta, open(os.path.join(a.out, "thong-tin.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    # Chỉ chia phần khi lời thoại RẤT dài (> ~45.000 token, cỡ 2,5 giờ): mỗi trợ lý phụ tốn ~70.000 token
    # khởi động, nên dưới ngưỡng này Claude đọc thẳng một lần còn rẻ hơn. Có chương thì cắt theo ranh giới chương.
    for f in glob.glob(os.path.join(a.out, "phan-*.txt")):
        os.remove(f)
    words_all = len(txt.split())
    phan = []
    if words_all > a.nguong_chu:
        span = a.phut_moi_phan * 60
        moc = [0] + [c["start_time"] for c in (info.get("chapters") or []) if re.match(r"https?://", src)] \
            if re.match(r"https?://", src) else [0]
        cur, start = [], 0
        for t, s in doan:
            ranh = [m for m in moc if start + span * 0.6 <= m <= t]
            if cur and (ranh or t - start >= span * 1.4):
                phan.append(cur); cur, start = [], t
            cur.append(f"[{fmt(t)}] {s}")
        if cur:
            phan.append(cur)
        for i, p_ in enumerate(phan, 1):
            open(os.path.join(a.out, f"phan-{i:02d}.txt"), "w", encoding="utf-8").write("\n".join(p_) + "\n")
    for f in glob.glob(os.path.join(a.out, "v*.vtt")) + glob.glob(os.path.join(a.out, "v.info.json")):
        os.remove(f)

    words = len(txt.split())
    print(f"OK · {meta.get('tieu_de')} · {meta.get('do_dai', '?')} · {cach}")
    print(f"Lời thoại: {len(doan)} đoạn, ~{words} chữ (~{int(words * 1.4)} token) → {a.out}/loi-thoai.txt")
    if phan:
        print(f"Lời thoại rất dài: đã chia {len(phan)} phần phan-XX.txt (theo chương, ~{a.phut_moi_phan} phút/phần)")
    if meta.get("chuong"):
        print("Có", len(meta["chuong"]), "chương → dùng làm khung chia bài")


if __name__ == "__main__":
    main()
