#!/usr/bin/env bash
# Đồng bộ bản sao làm việc của cẩm nang về máy (clone nếu chưa có, pull nếu đã có).
set -euo pipefail
DIR="${CAMNANG_DIR:-$HOME/.cam-nang-ai}"
REPO="https://github.com/luonghongphu/cam-nang-ai.git"
if [ -d "$DIR/.git" ]; then
  echo "Cập nhật repo tại $DIR"
  git -C "$DIR" pull --ff-only
else
  echo "Clone repo về $DIR"
  git clone "$REPO" "$DIR"
fi
echo "---"
echo "CAMNANG_DIR=$DIR"
ls "$DIR"
