#!/bin/bash
cd /home/claude/rv
for v in "$@"; do mkdir -p out/$v; python3 narracao.py roteiros/$v.json out/$v/narracao 2>&1 | tail -1 | sed "s/^/$v /"; done
