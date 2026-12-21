set -e
cd /home/user/work/v3
printf "file 'c%d.mp4'\n" 0 1 2 3 > chunks/list.txt
ffmpeg -y -v error -f concat -safe 0 -i chunks/list.txt -c copy chunks/video.mp4
OUT=/home/user/YT---Video-038/output
ffmpeg -y -v error -i chunks/video.mp4 -f f32le -ar 48000 -ac 2 -i mix3.f32 -map 0:v -map 1:a \
  -af 'alimiter=limit=0.84:level=false:attack=3:release=60,aresample=48000' \
  -c:v copy -c:a aac -b:a 256k -movflags +faststart -shortest $OUT/DorsetGardens_038_v3_master.mp4
ffmpeg -y -v error -i $OUT/DorsetGardens_038_v3_master.mp4 -c:v libx264 -preset slow -b:v 4300k -maxrate 6000k -bufsize 9000k -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart $OUT/DorsetGardens_038_v3_share.mp4
ffmpeg -y -v error -i $OUT/DorsetGardens_038_v3_master.mp4 -t 40 -c:v libx264 -crf 20 -preset medium -c:a aac -b:a 192k -movflags +faststart $OUT/DorsetGardens_038_v3_hook_preview.mp4
ls -la $OUT
