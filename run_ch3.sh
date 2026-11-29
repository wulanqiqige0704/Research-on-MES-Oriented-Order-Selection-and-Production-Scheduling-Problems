#!/usr/bin/env bash
set -euo pipefail
python -m chapter3_mps_mdp.experiments --runs "${RUNS:-1000}"
