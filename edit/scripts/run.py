import subprocess, sys
args=open('/home/user/work/build/args.txt').read().split('\n')
n=sum(1 for a in args if a=='-i')
T=sys.argv[1]; outp=sys.argv[2]; crf=sys.argv[3] if len(sys.argv)>3 else '18'; preset=sys.argv[4] if len(sys.argv)>4 else 'veryfast'
cmd=['ffmpeg','-v','error','-y']+args+['-f','f32le','-ar','48000','-ac','2','-i','/home/user/work/build/mix.f32',
 '-filter_complex_script','/home/user/work/build/graph.txt','-map','[vout]','-map',f'{n}:a',
 '-af','alimiter=limit=0.84:level=false:attack=3:release=60,aresample=48000']
if T!='full': cmd+=['-t',T]
cmd+=['-c:v','libx264','-preset',preset,'-crf',crf,'-pix_fmt','yuv420p','-r','25','-g','50','-movflags','+faststart','-c:a','aac','-b:a','256k',outp]
r=subprocess.run(cmd); sys.exit(r.returncode)
