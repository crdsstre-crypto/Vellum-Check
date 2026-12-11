#!/bin/bash
# usage: step.sh N  -> shows next N guides compactly
cd /tmp/rv
L=$(bash left.sh $1 | tail -1)
echo "$L" > /tmp/rv/cur.txt
python3 brief.py $L | cut -c1-${W:-115}
python3 autoadv.py $L | grep -v "\[\]$"
python3 nolab.py $L | cut -c1-170
python3 notin.py $L | cut -c1-170
cd /home/claude/vellum-check && python3 /tmp/rv/pinscan.py $L 2>/dev/null | cut -c1-200
