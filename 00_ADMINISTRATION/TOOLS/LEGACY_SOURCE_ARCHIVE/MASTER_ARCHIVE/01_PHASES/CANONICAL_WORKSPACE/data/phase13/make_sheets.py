from PIL import Image, ImageDraw
import os, math
base=r"C:\Users\PlayNexus\investigations\lake-eildon-the-family"
src=os.path.join(base,r"sources\extracted_text\S017_page_images")
out_dir=os.path.join(base,r"data\phase13\s017_contact_sheets")
thumb_dir=os.path.join(base,r"data\phase13\s017_thumbnails")
os.makedirs(out_dir, exist_ok=True)
os.makedirs(thumb_dir, exist_ok=True)
files=sorted([f for f in os.listdir(src) if f.lower().endswith('.jpg')])
groups={
 'G01':['G01_P1_p01.jpg'],
 'G08-12':[f'G{i:02d}_P1_p{i:02d}.jpg' for i in range(8,13)],
 'G17-21':[f'G{i:02d}_P1_p{i:02d}.jpg' for i in range(17,22)],
 'G26':['G26_P2_p01.jpg'],
 'G32-37':[f'G{i:02d}_P2_p{(i-25):02d}.jpg' for i in range(32,38)],
 'G44-51':['G44_P2_p19.jpg','G45_P2_p20.jpg','G46_P2_p21.jpg','G47_P2_p22.jpg','G48_P2_p23.jpg','G49_P2_p24.jpg','G50_P2_p25.jpg','G51_P3_p01.jpg'],
 'G53':['G53_P3_p03.jpg'],
}
for f in files:
    im=Image.open(os.path.join(src,f)).convert('RGB')
    im.thumbnail((800,800))
    im.save(os.path.join(thumb_dir,f), quality=85)

def sheet(name, flist):
    imgs=[]
    for f in flist:
        im=Image.open(os.path.join(src,f)).convert('RGB')
        im.thumbnail((600,600))
        imgs.append((f,im))
    cols=min(3,len(imgs))
    rows=math.ceil(len(imgs)/cols)
    pad=20; label_h=30
    cw=max(im.size[0] for _,im in imgs)+pad
    ch=max(im.size[1] for _,im in imgs)+label_h+pad
    W=cw*cols+pad; H=ch*rows+pad
    canvas=Image.new('RGB',(W,H),(245,245,245))
    draw=ImageDraw.Draw(canvas)
    for idx,(f,im) in enumerate(imgs):
        r=idx//cols; c=idx%cols
        x=pad+c*cw; y=pad+r*ch
        canvas.paste(im,(x,y))
        draw.text((x,y+im.size[1]+4),f,fill=(0,0,0))
    out=os.path.join(out_dir,f"contact_{name.replace('-','_')}.jpg")
    canvas.save(out, quality=90)
    return out
for k,v in groups.items():
    sheet(k,v)
print('ok',len(files))
