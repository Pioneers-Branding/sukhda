from PIL import Image
import numpy as np

# Find bounding box of logo on sukhda-multi-original-img (top 35% of image, non-white/non-sky blue/green)
im = Image.open('assets/images/sukhda-multi-original-img.webp').convert('RGB')
arr = np.array(im)
h, w, _ = arr.shape
# Top band y in [100, 300]
band = arr[int(h*0.10):int(h*0.32), int(w*0.40):int(w*0.85)]
# Logo pixels are dark blue or green (low R, not bright white)
mask = (band[:, :, 0] < 80) & (band[:, :, 2] < 160)
ys, xs = np.where(mask)
if len(xs):
    min_x = xs.min() + int(w*0.40)
    max_x = xs.max() + int(w*0.40)
    print(f"sukhda-multi logo X span: {min_x}..{max_x} out of {w} -> {min_x/w:.3f} .. {max_x/w:.3f}, center={(min_x+max_x)/(2*w):.3f}")

# Check medpark too
im2 = Image.open('assets/images/sukhda-medpark-original-img.webp').convert('RGB')
arr2 = np.array(im2)
h2, w2, _ = arr2.shape
band2 = arr2[int(h2*0.10):int(h2*0.35), int(w2*0.50):int(w2*0.82)]
mask2 = (band2[:, :, 0] < 80) & (band2[:, :, 2] < 160)
ys2, xs2 = np.where(mask2)
if len(xs2):
    min_x2 = xs2.min() + int(w2*0.50)
    max_x2 = xs2.max() + int(w2*0.50)
    print(f"sukhda-medpark logo X span: {min_x2}..{max_x2} out of {w2} -> {min_x2/w2:.3f} .. {max_x2/w2:.3f}, center={(min_x2+max_x2)/(2*w2):.3f}")
