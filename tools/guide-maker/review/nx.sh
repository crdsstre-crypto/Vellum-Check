#!/bin/bash
# nx.sh slug [from-item-marker]
cd /home/claude/vellum-check
W=${W:-230} S=${S:-260} python3 -I /tmp/rv/rv.py "$1" 2>&1 | cut -c1-${C:-290} | head -c ${H:-9000}
