#!/bin/bash
# 跑指令、濾掉代理的雜訊行、最多印 120 行（完整輸出在 /tmp/q.log）
bash -c "$*" > /tmp/q.log 2>&1; rc=$?
grep -v -E "agent-proxy|^- [a-z0-9.-]+:443|If a host that|Allowed domains are set|Use the Read tool on /root/.ccr" /tmp/q.log | tail -n 120
exit $rc
