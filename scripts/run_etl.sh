#!/usr/bin/env bash
set -euo pipefail
VENV=.venv
if [ -d "${VENV}" ]; then
    . ${VENV}/bin/activate
fi
python -m etl.main "$@"
