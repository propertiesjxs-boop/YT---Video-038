# person mask for every frame of base125 at 240x135 (+ cleaned), via mediapipe at 960x540
import numpy as np, subprocess, mediapipe as mp, cv2
from scipy.ndimage import label
from mediapipe.tasks.python import vision
from mediapipe.tasks.python.core.base_options import BaseOptions
opt=vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path='/home/user/work/seg/selfie_multiclass.tflite'),output_confidence_masks=True,running_mode=vision.RunningMode.VIDEO)
seg=vision.ImageSegmenter.create_from_options(opt)
W,H=960,540
p=subprocess.Popen(['ffmpeg','-v','error','-i','/home/user/work/build/base125.mp4','-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
out=[];i=0
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    fr=np.frombuffer(b,np.uint8).reshape(H,W,3)
    r=seg.segment_for_video(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.ascontiguousarray(fr)),int(i*40))
    m=((1-r.confidence_masks[0].numpy_view())*255).astype(np.uint8)
    # keep components connected to the main body (drop wall smudges), keep blurred hands attached to arms
    lab,n=label(m>110)
    if n>1:
        sizes=np.bincount(lab.ravel()); sizes[0]=0; big=sizes.argmax()
        keep=[k for k in range(1,n+1) if sizes[k]>0.03*sizes[big]]
        m=np.where(np.isin(lab,keep),m,0).astype(np.uint8)
    out.append(cv2.resize(m,(240,135),interpolation=cv2.INTER_AREA)); i+=1
    if i%2000==0: print(i,flush=True)
np.save('/home/user/work/seg/mask125.npy',np.stack(out)); print('done',len(out))
