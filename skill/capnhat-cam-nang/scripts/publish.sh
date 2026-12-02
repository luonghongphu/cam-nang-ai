#!/usr/bin/env bash
# Đẩy nội dung đã sửa lên GitHub; GitHub Pages tự deploy lại.
set -euo pipefail
DIR="${CAMNANG_DIR:-$HOME/.cam-nang-ai}"
MSG="${1:-cap nhat noi dung cam nang}"
cd "$DIR"
git add -A
if git diff --cached --quiet; then
  echo "Không có thay đổi để đẩy."
  exit 0
fi
git -c user.name="luonghongphu" -c user.email="luonghongphu@users.noreply.github.com" \
  commit -m "$MSG

Co-Authored-By: Claude Opus 4.8 <noreply@anthropic.com>"
git push origin main
echo "Đã đẩy. GitHub Pages cập nhật sau ~1-2 phút: https://luonghongphu.github.io/cam-nang-ai/"
