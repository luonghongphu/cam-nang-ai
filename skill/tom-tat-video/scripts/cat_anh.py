#!/usr/bin/env python3
"""Cắt ảnh minh hoạ từ video ở đúng mốc thời gian, nén nhẹ để đưa lên trang.

Bước 1 — xem nhanh (1 ảnh ghép nhiều khung, Claude chỉ cần nhìn 1 ảnh thay vì nhiều ảnh):
  python3 cat_anh.py <link | file> --xem-nhanh 02:10 05:30 12:00 ... --out <thư mục tạm>
  → <out>/xem-nhanh.jpg (lưới 3 cột, đánh số theo thứ tự mốc)
Bước 2 — cắt ảnh chính thức:
  python3 cat_anh.py <link | file> --cat 05:30=prompt-co-cau-truc 12:00=vi-du-xml --repo <repo cẩm nang>
  → <repo>/anh/<ten>.jpg, rộng 960px, dưới 200KB
Ảnh bìa thẻ thư viện:
  python3 cat_anh.py <link | file> --bia <ten-bia> --repo <repo>   → anh/<ten-bia>.jpg rộng 640px
"""
import argparse, glob, os, re, shutil, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(__file__))
from lay_loi_thoai import YTDLP, ffmpeg_path, ts  # noqa: E402

GIOI_HAN = 200 * 1024


def lay_khung(src, giay, dich, ff, rong=960):
    """Lấy 1 khung hình tại giây `giay` → file jpg `dich`."""
    if re.match(r"https?://", src):
        tmp = tempfile.mkdtemp()
        try:
            r = subprocess.run([YTDLP, "--no-warnings", "-q", "-f", "bv*[height<=720]/b[height<=720]/bv*/b",
                                "--ffmpeg-location", ff, "--download-sections", f"*{giay}-{giay + 3}",
                                "--force-keyframes-at-cuts", "-o", os.path.join(tmp, "c.%(ext)s"), src],
                               capture_output=True, text=True)
            files = glob.glob(os.path.join(tmp, "c.*"))
            if not files:
                r = subprocess.run(r.args, capture_output=True, text=True)
                files = glob.glob(os.path.join(tmp, "c.*"))
            if not files:
                raise RuntimeError("không tải được đoạn video: " + r.stderr[-300:])
            vao, seek = files[0], 0.5
            return _xuat(ff, vao, seek, dich, rong)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    return _xuat(ff, os.path.expanduser(src), giay, dich, rong)


def _xuat(ff, vao, seek, dich, rong):
    for q in (4, 6, 9, 13, 18):
        tua = ["-ss", str(seek)] if seek else []  # ảnh tĩnh không được tua, nếu tua ffmpeg ra file rỗng
        subprocess.run([ff, "-y", "-loglevel", "error", *tua, "-i", vao, "-frames:v", "1", "-update", "1",
                        "-vf", f"scale='min({rong},iw)':-2", "-q:v", str(q), dich], check=True)
        if not os.path.exists(dich) or os.path.getsize(dich) == 0:
            raise RuntimeError(f"ffmpeg không xuất được ảnh từ {vao}")
        if os.path.getsize(dich) <= GIOI_HAN:
            return os.path.getsize(dich)
    return os.path.getsize(dich)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("nguon")
    ap.add_argument("--xem-nhanh", nargs="*")
    ap.add_argument("--cat", nargs="*", help="mốc=tên-file-không-dấu")
    ap.add_argument("--out")
    ap.add_argument("--repo")
    ap.add_argument("--bia", help="tên file ảnh bìa thẻ (lấy ảnh bìa YouTube, hoặc khung giữa video nếu là file)")
    a = ap.parse_args()
    ff = ffmpeg_path()
    if not ff:
        print("THIẾU CÔNG CỤ: ffmpeg → chạy scripts/cai-dat.sh"); sys.exit(4)

    if a.xem_nhanh:
        out = a.out or tempfile.mkdtemp()
        os.makedirs(out, exist_ok=True)
        khung = []
        for i, m in enumerate(a.xem_nhanh, 1):
            f = os.path.join(out, f"k{i:02d}.jpg")
            try:
                lay_khung(a.nguon, ts(m), f, ff, rong=480)
                khung.append(f)
                print(f"{i}. {m}")
            except Exception as e:
                print(f"{i}. {m} LỖI: {e}")
        if khung:
            cot = 3
            hang = (len(khung) + cot - 1) // cot
            # đánh số lại liên tục cho ảnh ghép, rồi ghép lưới bằng bộ lọc tile
            for j, f in enumerate(khung, 1):
                os.replace(f, os.path.join(out, f"g{j:02d}.jpg"))
            khung = [os.path.join(out, f"g{j:02d}.jpg") for j in range(1, len(khung) + 1)]
            dich = os.path.join(out, "xem-nhanh.jpg")
            subprocess.run([ff, "-y", "-loglevel", "error", "-start_number", "1", "-i", os.path.join(out, "g%02d.jpg"),
                            "-vf", f"scale=480:270:force_original_aspect_ratio=decrease,pad=480:270:-1:-1:white,"
                                   f"tile={cot}x{hang}:padding=6:margin=6:color=white",
                            "-frames:v", "1", "-q:v", "5", dich], check=True)
            for f in khung:
                os.remove(f)
            print(f"Ảnh xem nhanh ({hang} hàng × {cot} cột, đọc trái→phải): {dich}")

    if a.bia:
        if not a.repo or not re.fullmatch(r"[a-z0-9-]+", a.bia):
            print("Cần --repo và tên bìa chữ thường không dấu"); sys.exit(2)
        os.makedirs(os.path.join(a.repo, "anh"), exist_ok=True)
        dich = os.path.join(a.repo, "anh", a.bia + ".jpg")
        if re.match(r"https?://", a.nguon):
            tmp = tempfile.mkdtemp()
            subprocess.run([YTDLP, "--no-warnings", "-q", "--skip-download", "--write-thumbnail",
                            "--ffmpeg-location", ff, "--convert-thumbnails", "jpg", "-o", os.path.join(tmp, "b"), a.nguon],
                           capture_output=True, text=True)
            f = (glob.glob(os.path.join(tmp, "b*.jpg")) or [None])[0]
            if not f:
                print("Không tải được ảnh bìa"); sys.exit(5)
            _xuat(ff, f, 0, dich, 640)
            shutil.rmtree(tmp, ignore_errors=True)
        else:
            lay_khung(a.nguon, 30, dich, ff, rong=640)
        print(f"Bìa thẻ → anh/{a.bia}.jpg ({os.path.getsize(dich)//1024}KB) — ghi 'anh: anh/{a.bia}.jpg' vào hoc-lieu-muc")

    if a.cat:
        if not a.repo:
            print("Cần --repo"); sys.exit(2)
        os.makedirs(os.path.join(a.repo, "anh"), exist_ok=True)
        for item in a.cat:
            m, _, ten = item.partition("=")
            if not re.fullmatch(r"[a-z0-9-]+", ten or ""):
                print(f"Tên '{ten}' phải là chữ thường không dấu, nối gạch ngang"); sys.exit(2)
            dich = os.path.join(a.repo, "anh", ten + ".jpg")
            size = lay_khung(a.nguon, ts(m), dich, ff)
            print(f"{m} → anh/{ten}.jpg ({size // 1024}KB){'  ⚠ quá 200KB' if size > GIOI_HAN else ''}")


if __name__ == "__main__":
    main()
