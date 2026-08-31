"""Original deterministic geometric stimuli, not the task-flow illustration."""
from pathlib import Path
from PIL import Image, ImageDraw
import random, hashlib, json

def generate():
    root=Path(__file__).resolve().parents[1]; out=root/'assets/displays';out.mkdir(parents=True,exist_ok=True)
    for a,b in [(192,180),(192,168),(180,168)]:
        for h,v in [(a,b),(b,a)]:
            for q in range(5):
                im=Image.new('RGB',(512,512),'white');d=ImageDraw.Draw(im)
                d.rectangle((256-h//2,255,256+h//2-1,257),fill='black')
                d.rectangle((255,256-v//2,257,256+v//2-1),fill='black')
                if q:
                    x=256+(-64 if q in (1,3) else 64);y=256+(-64 if q in (1,2) else 64)
                    d.rectangle((x-10,y-10,x+9,y+9),fill=(128,128,128))
                im.save(out/f'cross_{h}_{v}_{q}.png')
    im=Image.new('RGB',(512,512),'white');ImageDraw.Draw(im).ellipse((253,253,258,258),fill='black');im.save(out/'fixation.png')
    rng=random.Random(136031);im=Image.new('RGB',(512,512),'white');d=ImageDraw.Draw(im)
    for y in range(0,512,8):
        for x in range(0,512,8):d.rectangle((x,y,x+7,y+7),fill='black' if rng.random()<.5 else 'white')
    aperture=Image.new('L',(512,512),0);ImageDraw.Draw(aperture).ellipse((64,64,447,447),fill=255)
    Image.composite(im,Image.new('RGB',(512,512),'white'),aperture).save(out/'mask.png')
    (root/'references/material_manifest.json').write_text(json.dumps({p.name:{'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'size':[512,512]} for p in sorted(out.glob('*.png'))},indent=2),encoding='utf8')
if __name__=='__main__':generate()
