f=$(ls /home/claude/vellum-check/tools/guide-maker/laws/*$1* | head -1); shift
for s in "$@"; do o=$(python3 /home/claude/vellum-check/tools/guide-maker/sec.py "$f" $s); p=-; echo "$o" | grep -q "พินัย" && p=PIN; j=; echo "$o"|grep -q "จำคุก" && j=jail; echo "$s $p $j $(echo $o | cut -c1-110)"; done
