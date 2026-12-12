#!/bin/bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
if [[ -z "${FF_PYTHON:-}" ]]; then
  if [[ -x .venv/bin/python ]]; then
    FF_PYTHON="$PWD/.venv/bin/python"
  elif [[ -x ../FormFactors/.venv/bin/python ]]; then
    FF_PYTHON="$(cd ../FormFactors && pwd)/.venv/bin/python"
  else
    FF_PYTHON=python3
  fi
fi
export FF_PYTHON
"$FF_PYTHON" sync_plot_inputs.py
mkdir -p ff_three_sets/output
"$FF_PYTHON" ff_three_sets/plot_new.py > ff_three_sets/output/notebook.log 2>&1
