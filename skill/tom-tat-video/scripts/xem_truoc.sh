#!/usr/bin/env bash
# Mở bản thử cẩm nang trên máy: http://localhost:8765/#hoc-lieu  (chạy nền, gọi lại nhiều lần không sao)
set -euo pipefail
DIR="${CAMNANG_DIR:-$HOME/.cam-nang-ai}"
if ! curl -s -o /dev/null http://localhost:8765/index.html; then
  (cd "$DIR" && nohup python3 -m http.server 8765 >/dev/null 2>&1 &)
  sleep 1
fi
echo "Xem thử: http://localhost:8765/#hoc-lieu"
