#!/usr/bin/env bash
# 用 cgroup 記憶體上限跑 OCR / 任何吃記憶體的 python，
# 超量時只會被 cgroup 殺掉自己的 python，不會 OOM 掉整個 WSL (也就不會拖垮 dsh)。
#
# 用法：
#   ./ocr_safe.sh folios.py
#   ./ocr_safe.sh -c "import pymupdf; ..."      # 也可直接接 python -c
#   OCR_MEM_MAX=5G ./ocr_safe.sh folios.py      # 自訂上限 (預設 3G)
#
# 背景：2026-12-17 19:37 有一次整頁 dpi=400 的 OCR 衝到 6.7GB，
# 觸發 kernel OOM，之後 WSL 的 init.scope 反覆被 systemd SIGKILL 11 次，
# dsh 就是這樣被連坐殺死的。
set -euo pipefail

MEM="${OCR_MEM_MAX:-3G}"
PY="${OCR_PYTHON:-$(cd "$(dirname "$0")" && pwd)/.venv/bin/python3}"

if [ $# -lt 1 ]; then
  echo "用法: $0 <script.py|arg...>   (OCR_MEM_MAX=3G 可調)" >&2
  exit 2
fi

exec systemd-run --user --scope --quiet \
  -p "MemoryMax=$MEM" -p MemorySwapMax=0 \
  -- "$PY" "$@"
