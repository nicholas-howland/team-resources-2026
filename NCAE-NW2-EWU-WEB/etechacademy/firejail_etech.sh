#!/bin/bash
firejail --noprofile \
  --whitelist="/home/etech/etechacademy" \
  --private-bin=python3,python \
  --private-dev \
  --private-tmp \
  --netfilter \
  --caps.drop=all \
  --seccomp \
  /home/etech/etechacademy/.venv/bin/python3 /home/etech/etechacademy/main.py
