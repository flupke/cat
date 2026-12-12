"""Run with python3 01-video.py FOLDER containing matched shots and 01-strain.csv."""
from PIL import Image,ImageFont,ImageDraw
from pathlib import Path
from functools import lru_cache
import sys, csv, subprocess

folder = Path(sys.argv[1])
quick = '--preview' in sys.argv
ratios = {}
with (folder/'01-strain.csv').open() as fp:
    for row in csv.DictReader(fp):
        ratios[row['patch'],int(row['frame'])] = float(row['ratio'])

dark,mint,gold,white,gray = '#0c191f','#75e0ce','#ffba71','#f4f2e9','#aec1c9'
@lru_cache(None)
def font(size,bold):
    return ImageFont.truetype('/usr/share/fonts/noto/NotoSans-'+('Bold' if bold else 'Regular')+'.ttf',size)
@lru_cache(40)
def capture(side,start,f):
    page=Image.new('RGB',(1920,1080),dark)
    for i,layer in enumerate(('bare','coat')):
        source=folder/'matched'/f'{side}-{layer}-{f:02}.png'
        with Image.open(source) as image:
            assert image.size==(1920,1080)
            page.paste(image.crop((start,14,start+960,902)),(i*960,88))
    return page
def panel(side,part,start,f,speed):
    page = capture(side,start,f).copy()
    draw = ImageDraw.Draw(page)
    def label(x,y,msg,c=white,bold=False,size=28,anchor='lm'):
        draw.text((x,y),msg,font=font(size,bold),fill=c,anchor=anchor)
    for i,layer in enumerate(('Bare skin','Coat')):
        x=i*960
        color=mint if i==0 else gold
        label(x+36,43,layer,color,True,32)
        label(x+925,43,part,gray,False,27,'rm')
        draw.rectangle((x,85,x+959,87),fill=color)
    draw.rectangle((958,4,961,976),fill=dark)
    label(35,1028,'005.01    /    Original',white,True)
    if f:
        label(395,1028,f'Stroll    {speed}    /    Frame {f}',gray)
        for k in range(27,60):
            x=795+(k-27)*13
            draw.rectangle((x,1021,x+8,1035),fill=mint if k<=f else '#425765')
        if side=='left':
            region='axilla' if part.endswith('shoulder') else 'thigh'
            label(1884,1028,f'Left {region} area    {100*ratios[region,f]:.1f}% of frame 27',gold,False,28,'rm')
        else:
            label(1884,1028,'Travel off    /    24 fps',gray,False,28,'rm')
    else:
        label(395,1028,'Neutral pose',gray)
    return page
shots = [('left','Left shoulder',222),('front','Chest from the front',480),('right','Right shoulder',656),
         ('right','Right thigh',100),('left','Left thigh',820)]
if quick:
    panel(*shots[0],37,'¼×').save(folder/'preview.png')
else:
    name = folder/'005-01-baseline-1080p.mp4'
    proc = subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24',
                '-s','1920x1080','-r','24','-i','-','-vf','scale=out_color_matrix=bt709','-colorspace','bt709',
                '-vcodec','libx264','-preset','fast','-crf','15','-threads','8','-pix_fmt','yuv420p',
                '-movflags','+faststart',str(name)],stdin=subprocess.PIPE)
    for shot in shots:
        def output(f,rate,count):
            raw=panel(*shot,f,rate).tobytes()
            for _ in range(count): proc.stdin.write(raw)
        output(0,'',24)
        for f in range(27,59): output(f,'1×',1)
        for f in range(27,60): output(f,'¼×',4)
    proc.stdin.close()
    assert proc.wait()==0

