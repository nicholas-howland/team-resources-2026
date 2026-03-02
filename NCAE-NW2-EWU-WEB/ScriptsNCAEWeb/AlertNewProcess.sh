#!/bin/bash
auditctl -a always,exit -F arch=b64 -S execve -k new_process
#sudo ausearch -k new_process -ts today -i
