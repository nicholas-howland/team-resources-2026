#!/bin/bash
find / -user root -perm -4000 -perm -0001 -type f 2>/dev/null
#find / -type f -perm -u=s -ls 2>/dev/null
#find / -user root -perm -4000 -print 2>/dev/null