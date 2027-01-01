#!/bin/bash
# FILM ve ID ile p/*.mp4 parçalarını birleştirir, sesi ekler, videolar-3b dalına koyar.
set -eo pipefail
pip install -q numpy scipy imageio-ffmpeg
mkdir -p "$HOME/bin"; ln -sf "$(python -c 'import imageio_ffmpeg as i; print(i.get_ffmpeg_exe())')" "$HOME/bin/ffmpeg"; export PATH="$HOME/bin:$PATH"
curl -sfL -o a.mp4 "$(python -c 'import json,os; print(json.load(open("motor3b/filmler/"+os.environ["FILM"]+".json"))["anlatim"])')"
ffmpeg -v error -y -i a.mp4 -vn -ar 48000 -ac 2 a.wav; python motor3b/ses3b.py "$FILM" a.wav s.wav
for f in $(ls p/*.mp4 | sort); do echo "file '$PWD/$f'"; done > l.txt
# GitHub dosya başına en çok 100 MB kabul eder: hız sınırı 6 Mbit/sn (~2 dakika = 85 MB)
ffmpeg -v error -y -f concat -safe 0 -i l.txt -i s.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 20 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -movflags +faststart "$ID.mp4"
ls -la "$ID.mp4"; [ "$(stat -c %s "$ID.mp4")" -lt 99000000 ]
git config user.name "reels-otomasyon"; git config user.email "actions@users.noreply.github.com"
export GIT_INDEX_FILE=/tmp/dizin
if git fetch -q --depth 1 origin videolar-3b; then git read-tree FETCH_HEAD; else git read-tree --empty; fi
git update-index --add --cacheinfo "100644,$(git hash-object -w "$ID.mp4"),$ID.mp4"
git push -q -f origin "$(git commit-tree "$(git write-tree)" -m "3B videolar"):refs/heads/videolar-3b"
