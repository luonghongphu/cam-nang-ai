#!/usr/bin/env bash
# Cài công cụ cho /tom-tat-video vào ~/.tom-tat-video (không đụng hệ thống, xoá thư mục đó là gỡ sạch).
#   bash cai-dat.sh            → yt-dlp (tải phụ đề YouTube) + ffmpeg (cắt ảnh, tách tiếng)
#   bash cai-dat.sh --whisper  → thêm Whisper chạy trên máy Mac (nghe file video trên máy / Drive). Lần đầu tải model ~1.6GB.
set -euo pipefail
H="$HOME/.tom-tat-video"; mkdir -p "$H/bin"
[ -x "$H/venv/bin/python" ] || python3 -m venv "$H/venv"
"$H/venv/bin/pip" install -q --upgrade pip imageio-ffmpeg
# yt-dlp bản chính thức mới nhất (bản cài qua pip trên Python 3.9 đã quá cũ, YouTube chặn)
curl -sSL -o "$H/bin/yt-dlp" https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp_macos
chmod +x "$H/bin/yt-dlp"
# Danh sách từ nội bộ (tên công ty, công cụ) để máy soát chặn: tự tạo file trống nếu chưa có, Phú tự điền
[ -f "$H/tu-noi-bo.txt" ] || touch "$H/tu-noi-bo.txt"
if [ "${1:-}" = "--whisper" ]; then
  "$H/venv/bin/pip" install -q mlx-whisper
  echo "Whisper: $("$H/venv/bin/pip" show mlx-whisper | grep Version)"
fi
echo "yt-dlp $("$H/bin/yt-dlp" --version) · ffmpeg $("$H/venv/bin/python" -c 'import imageio_ffmpeg as f;print(f.get_ffmpeg_version())')"
