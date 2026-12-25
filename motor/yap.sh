cd /home/claude
for k in "$@"; do
 read s d src <<< $(python3 -c "
import cfg,glob;c=cfg.C['$k'];print(c['t'][0],round(c['t'][1]-c['t'][0],2),glob.glob('/mnt/user-data/uploads/'+c['src']+'*')[0])")
 n=$(python3 -c "print(int($d*30))"); h=$((n/2))
 python3 -W ignore klip.py $k 0 $h ${k}_a.mp4 & p=$!; python3 -W ignore klip.py $k $h 99999 ${k}_b.mp4 & q=$!; wait $p && wait $q || { echo "HATA $k"; continue; }
 (cd w; printf "file ${k}_a.mp4\nfile ${k}_b.mp4\n" > $k.txt; ffmpeg -v error -y -f concat -i $k.txt -ss $s -t $d -i "$src" -map 0:v -map 1:a -c:v copy -af "afade=t=in:d=0.3,afade=t=out:st=$(python3 -c "print($d-1.4)"):d=1.35,loudnorm=I=-14:TP=-1.5,aresample=48000" -c:a aac -b:a 192k -shortest -movflags +faststart out/$k.mp4 && echo "TAMAM $k $(date +%T) $(stat -c%s out/$k.mp4)")
done
