import numpy as np, subprocess, mediapipe as mp
from mediapipe.tasks.python import vision
from mediapipe.tasks.python.core.base_options import BaseOptions
opt=vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path='selfie_multiclass.tflite'),output_confidence_masks=True,running_mode=vision.RunningMode.VIDEO)
seg=vision.ImageSegmenter.create_from_options(opt)
T=40; W,H=960,540
p=subprocess.Popen(['ffmpeg','-v','error','-i','/home/user/work/build/base_cut.mp4','-t',str(T),'-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
out=[];i=0
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    fr=np.frombuffer(b,np.uint8).reshape(H,W,3)
    r=seg.segment_for_video(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.ascontiguousarray(fr)),int(i*40))
    bg=r.confidence_masks[0].numpy_view()   # class 0 = background
    out.append(((1-bg)*255).astype(np.uint8)); i+=1
np.save('mask540.npy',np.stack(out)); print(len(out))
