#!/usr/bin/env bash
# Download open-access accepted-paper pages into .cache/raw/
# Usage: bash scripts/fetch_open.sh
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p .cache/raw && cd .cache/raw
UA="Mozilla/5.0 (X11; Linux x86_64) awesome-medical-ai-conferences"
get() {
  echo "-> $2"
  curl -fsSL -A "$UA" --retry 3 --max-time 600 -o "$1.tmp" "$2"
  test -s "$1.tmp"
  mv "$1.tmp" "$1"
}

# CVF open access
get CVPR2025.html "https://openaccess.thecvf.com/CVPR2025?day=all"
get CVPR2026.html "https://openaccess.thecvf.com/CVPR2026?day=all"
get ICCV2025.html "https://openaccess.thecvf.com/ICCV2025?day=all"

# MICCAI open access
get miccai2025.html "https://papers.miccai.org/miccai-2025/"
get miccai2026.html "https://papers.miccai.org/miccai-2026/"

# PMLR: ICML 2025 (v267), ICML 2026 (v306), UAI 2025 (v286), UAI 2026 (v337)
for v in 267 286 306 337; do get "pmlr_v$v.html" "https://proceedings.mlr.press/v$v/"; done

# NeurIPS 2025 proceedings, NeurIPS 2026 accepted-paper list
get nips2025_main.html "https://papers.nips.cc/paper_files/paper/2025/vol38-main-conference"
get neurips2026_virtual.html "https://neurips.cc/virtual/2026/papers.html"

# IJCAI proceedings (grouped by track)
get ijcai2025.html "https://www.ijcai.org/proceedings/2025/"
get ijcai2026.html "https://www.ijcai.org/proceedings/2026/"

# ACL Anthology event pages
for e in acl-2025 acl-2026 emnlp-2025 emnlp-2026 naacl-2025; do
  get "ev_$e.html" "https://aclanthology.org/events/$e/"
done
