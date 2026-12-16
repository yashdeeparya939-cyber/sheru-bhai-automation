"""Four-beat cinematic motion renderer for Sheru Bhai Reels."""
from __future__ import annotations
import json, shutil, subprocess, urllib.request
from datetime import date
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from sheru.music_bed import create_music_bed

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"output"; IN=ROOT/"input"
W,H,FPS=1080,1920,30
URL="https://cdn.creativeclaw.co/u/8ae3bef9/images/d343954a-98f5-42d9-ba56-9084c1f0e581.png"
PALETTES=[((7,12,27),(65,38,20),(235,185,92)),((5,16,34),(16,56,78),(120,190,210)),((20,13,12),(92,52,25),(231,174,83)),((10,17,27),(65,48,35),(246,208,132))]
def run(args): subprocess.run(args,check=True)
def font(size,bold=False):
    names=["NotoSans-Bold.ttf","DejaVuSans-Bold.ttf"] if bold else ["NotoSans-Regular.ttf","DejaVuSans.ttf"]
    for base in ["/usr/share/fonts/truetype/noto","/usr/share/fonts/truetype/dejavu"]:
        for name in names:
            p=Path(base)/name
            if p.exists(): return ImageFont.truetype(str(p),size)
    return ImageFont.load_default()
def wrap(draw,text,f,maxw):
    lines=[]; line=""
    for word in text.split():
        test=(line+" "+word).strip()
        if draw.textbbox((0,0),test,font=f)[2]<=maxw: line=test
        else:
            if line: lines.append(line)
            line=word
    if line: lines.append(line)
    return lines
def background(i):
    top,bottom,accent=PALETTES[i]; im=Image.new("RGB",(W,H)); px=im.load()
    for y in range(H):
        t=y/(H-1); c=tuple(int(top[k]*(1-t)+bottom[k]*t) for k in range(3))
        for x in range(W): px[x,y]=c
    d=ImageDraw.Draw(im,"RGBA")
    if i==0:
        d.rectangle((90,480,990,1500),fill=(5,5,10,90),outline=(*accent,180),width=12)
        d.arc((210,320,870,1120),180,360,fill=(*accent,180),width=18)
    elif i==1:
        for x,w,h in [(20,140,620),(180,180,900),(390,130,560),(550,190,1080),(780,120,700),(920,140,880)]:
            d.rectangle((x,1450-h,x+w,1450),fill=(2,9,20,200),outline=(*accent,100),width=3)
            for xx in range(x+20,x+w-10,38):
                for yy in range(1450-h+35,1400,65): d.rectangle((xx,yy,xx+10,yy+18),fill=(*accent,85))
    elif i==2:
        d.rectangle((80,580,1000,1290),fill=(8,8,12,140),outline=(*accent,160),width=8)
        d.polygon([(0,1450),(1080,1450),(920,1250),(160,1250)],fill=(4,5,9,190))
    else:
        d.ellipse((280,350,800,870),fill=(*accent,55))
        for y in range(1050,1550,90): d.line((0,y,W,y),fill=(*accent,45),width=3)
    return im
def scene(i,title,text,character):
    im=background(i).convert("RGBA"); ch=character.copy()
    ch.thumbnail((820 if i%2==0 else 760,1120))
    im.alpha_composite(ch,((W-ch.width)//2+(i-1)*20,390+(i%2)*45))
    d=ImageDraw.Draw(im)
    d.text((70,70),"SHERU BHAI",font=font(64,True),fill=(239,195,105,255),stroke_width=2,stroke_fill=(20,12,5,255))
    d.text((74,160),title,font=font(40,True),fill="white")
    d.rounded_rectangle((48,1500,1032,1845),radius=34,fill=(4,7,14,230),outline=(202,158,79,255),width=3)
    lines=wrap(d,text,font(38,True),870)[:5]; y=1560
    for line in lines:
        d.text((92,y),line,font=font(38,True),fill=(255,249,236,255),stroke_width=1,stroke_fill=(0,0,0,200)); y+=58
    p=OUT/f"scene-{i+1}.png"; im.convert("RGB").save(p); return p
def main():
    OUT.mkdir(exist_ok=True); IN.mkdir(exist_ok=True)
    stories=json.loads((ROOT/"stories/story_bank.json").read_text(encoding="utf-8"))
    story=stories[date.today().toordinal()%len(stories)]
    charpath=OUT/"sheru-character.png"; urllib.request.urlretrieve(URL,charpath)
    character=Image.open(charpath).convert("RGBA")
    parts=[story[k] for k in ("hook","scene","twist","ending")]
    bunty=IN/"narration.mp3"
    voice=OUT/("narration-bunty.mp3" if bunty.exists() else "narration.wav")
    if bunty.exists():
        shutil.copy2(bunty,voice); print("Using supplied Bunty narration.")
    else:
        run(["espeak-ng","-v","hi","-s","135","-w",str(voice)," ".join(parts)])
        print("Bunty audio not supplied; local Hindi TTS fallback used.")
    duration=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","default=noprint_wrappers=1:nokey=1",str(voice)],text=True).strip())
    music=OUT/"original-cinematic-bgm.wav"; create_music_bed(music,duration)
    weights=[max(1,len(x)) for x in parts]; total=sum(weights)
    secs=[duration*w/total for w in weights]; secs[-1]+=duration-sum(secs)
    titles=["THE ENTRY","THE MOMENT","THE TWIST","THE LESSON"]; clips=[]
    for i,(part,seconds) in enumerate(zip(parts,secs)):
        still=scene(i,titles[i],part,character); clip=OUT/f"motion-{i+1}.mp4"; clips.append(clip)
        run(["ffmpeg","-y","-loop","1","-i",str(still),"-an","-vf",f"zoompan=z='min(zoom+0.0007,1.10)':d=1:s={W}x{H}:fps={FPS},format=yuv420p","-frames:v",str(max(1,round(seconds*FPS))),"-c:v","libx264","-preset","veryfast","-pix_fmt","yuv420p",str(clip)])
    listing=OUT/"scenes.txt"; listing.write_text("".join(f"file '{p.as_posix()}'\n" for p in clips),encoding="utf-8")
    silent=OUT/"scenes-joined.mp4"; run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(listing),"-c","copy",str(silent)])
    video=OUT/f"sheru-reel-{date.today().isoformat()}.mp4"
    run(["ffmpeg","-y","-i",str(silent),"-i",str(voice),"-i",str(music),"-filter_complex","[1:a]volume=1.0[v];[2:a]volume=0.14[b];[v][b]amix=inputs=2:duration=first:dropout_transition=2,alimiter=limit=0.95[a]","-map","0:v:0","-map","[a]","-t",f"{duration:.3f}","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart",str(video)])
    shutil.copy2(OUT/"scene-1.png",OUT/"poster.png")
    (OUT/"caption.txt").write_text(story["title"]+"\n\n"+story["ending"]+"\n\n#SheruBhai #HinglishStories #Motivation",encoding="utf-8")
    print(f"Created {video} with four moving scenes ({duration:.1f}s).")
if __name__=="__main__": main()
