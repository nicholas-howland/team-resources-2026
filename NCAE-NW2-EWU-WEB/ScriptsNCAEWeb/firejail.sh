#!/bin/bash
firejail --noprofile \
  --whitelist="~/epic-escape" \
  --private-bin=python3,python \
  --private-dev \
  --private-tmp \
  --netfilter \
  --caps.drop=all \
  --seccomp \
  ~/epic-escape/.venv/bin/python3 ~/epic-escape/main.py
