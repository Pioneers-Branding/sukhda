from PIL import Image

def simulate_cover(img_path, box_w, box_h, pos_x=0.68, pos_y=0.15, out_path=None):
    im = Image.open(img_path).convert('RGB')
    iw, ih = im.size
    scale = max(box_w / iw, box_h / ih)
    sw, sh = int(round(iw * scale)), int(round(ih * scale))
    im_scaled = im.resize((sw, sh), Image.Resampling.LANCZOS)
    x0 = int(round((sw - box_w) * pos_x))
    y0 = int(round((sh - box_h) * pos_y))
    cropped = im_scaled.crop((x0, y0, x0 + box_w, y0 + box_h))
    if out_path:
        cropped.save(out_path)
    print(f"{img_path} in {box_w}x{box_h} -> scaled={sw}x{sh}, offset=({x0},{y0})")

simulate_cover('assets/images/sukhda-multi-original-img.webp', 500, 540, 0.68, 0.15, 'scratch/sim_multi_desktop.png')
simulate_cover('assets/images/sukhda-medpark-original-img.webp', 500, 380, 0.68, 0.15, 'scratch/sim_medpark_desktop.png')
