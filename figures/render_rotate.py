"""Build the standalone camera viewer and its rotating GIF from rotate-model.json."""
import argparse
import html
import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PALETTE = ["#137b78", "#be5737", "#485d91", "#5d9c67", "#84633e", "#748689"]
PAPER = "#f6f4ed"
FACE = "#fffefa"
INK = "#172b35"
AXIS = "#637b84"
SUBDUED = "#4c636b"
WIDTH, HEIGHT = 1000, 650
PLOT = (35, 105, 965, 526)
FRAMES = 48
FPS = 8


def format_number(value):
    return f"{value:.3f}".rstrip("0").rstrip(".").replace("-", "−")


def tick_values(lower, upper):
    if upper == lower:
        return [lower]
    aim = (upper-lower)/3.4
    power = 10 ** math.floor(math.log10(aim))
    step = next(v*power for v in (1,2,2.5,5,10) if v*power >= aim)
    values = [lower]
    v = step * math.ceil(lower/step + 1e-9)
    while v < upper - step*.22:
        if v > lower + step*.22:
            values.append(v)
        v += step
    return [*values, upper]


class Scene:
    def __init__(self, data, regular, bold):
        self.data = data
        self.xyz = [p[1:] for p in data["points"]]
        self.lo = [min(p[i] for p in self.xyz) for i in range(3)]
        self.hi = [max(p[i] for p in self.xyz) for i in range(3)]
        self.center = [(a+b)/2 for a,b in zip(self.lo,self.hi)]
        span = max(max(b-a for a,b in zip(self.lo,self.hi)), .01)
        self.base = [a - span*.105 for a in self.lo]
        self.end = [b + span*.16 for b in self.hi]
        self.radius = max(math.dist(self.center, [self.end[i] if bits & (1<<i) else self.base[i] for i in range(3)]) for bits in range(8))
        self.regular = regular
        self.bold = bold
        self.fonts = {}
        self.objects = []
        for i, face in enumerate(data.get("faces", [])):
            group = data.get("faceGroups", list(range(len(data.get("faces", [])))))[i] % len(data["legend"])
            self.objects.append(("face", face, group))
        self.objects.extend(("edge", e, g) for e,g in zip(data["edges"], data["edgeGroups"]))
        self.objects.extend(("point", [i], g) for i,g in enumerate(data["pointGroups"]))

    def font(self, size, bold=False):
        key = (size,bold)
        if key not in self.fonts:
            self.fonts[key] = ImageFont.truetype(self.bold if bold else self.regular, size)
        return self.fonts[key]

    def label_font(self, label, size, bold=False):
        font = self.font(size, bold)
        if bold:
            missing = bytes(font.getmask("\u0378"))
            if any(ord(char) > 127 and bytes(font.getmask(char)) == missing for char in label):
                return self.font(size)
        return font

    def frame(self, yaw):
        title = self.data["title"]
        # Orthonormal rotation followed by projection. One global scale is shared by x, y, z.
        tilt = .43 + .085 * math.sin(yaw+.94)
        cy, sy, ct, st = math.cos(yaw),math.sin(yaw),math.cos(tilt),math.sin(tilt)
        left,top,right,bottom = PLOT
        scale = min(right-left,bottom-top)*.94/(2*self.radius)

        def p(xyz):
            x,y,z = (v-c for v,c in zip(xyz,self.center))
            horizontal = cy*x-sy*y
            depth = sy*x+cy*y
            u, v = (left+right)/2+scale*horizontal, (top+bottom)/2-scale*(ct*z+st*depth)
            assert left+12 < u < right-12 and top+12 < v < bottom-12
            return (u,v,ct*depth-st*z)

        image = Image.new("RGB",(WIDTH,HEIGHT),PAPER)
        draw = ImageDraw.Draw(image)
        draw.rounded_rectangle(PLOT, radius=19, fill=FACE, outline="#cfdad5", width=2)
        title_size = next(size for size in range(33,20,-1) if draw.textlength(title,font=self.font(size,True)) < WIDTH-72)
        draw.text((36,20),title,font=self.font(title_size,True),fill=INK)
        draw.text((37,65),"Orthographic view  /  Equal units across all axes",font=self.font(18),fill=SUBDUED)
        draw = ImageDraw.Draw(image,"RGBA")
        coords = [p(xyz) for xyz in self.xyz]
        a = p(self.base)

        def line(x,y,color,width=1):
            draw.line((x[:2],y[:2]),fill=color,width=width)

        def arrow(x, y, color):
            angle = math.atan2(y[1]-x[1],y[0]-x[0])
            draw.polygon([y[:2], (y[0]-9*math.cos(angle-.45),y[1]-9*math.sin(angle-.45)),
                (y[0]-9*math.cos(angle+.45),y[1]-9*math.sin(angle+.45))],fill=color)

        for axis in range(2):
            for value in tick_values(self.lo[axis],self.hi[axis]):
                q = self.base.copy()
                q[axis]=value
                r=q.copy()
                r[1-axis]=self.end[1-axis]
                line(p(q),p(r),"#d2dfd9")

        for kind, ids, group in sorted(self.objects, key=lambda obj:sum(coords[i][2] for i in obj[1])/len(obj[1])):
            color=PALETTE[group]
            pts=[coords[i] for i in ids]
            if kind=="face":
                draw.polygon([point[:2] for point in pts],fill=color+"34")
            elif kind=="edge":
                line(*pts,color,3)
                if self.data["arrows"]:
                    eta=.78
                    arrow(pts[0],tuple((1-eta)*x+eta*y for x,y in zip(*pts)),color)
            else:
                x,y=pts[0][:2]
                radius=7 if self.data["problem"]=="Q3450" and ids[0]==len(coords)-1 else 4
                draw.ellipse((x-radius,y-radius,x+radius,y+radius),fill=color,outline=FACE,width=1)

        occupied=[]
        def put(label,x,y,color,size=15,bold=False):
            font=self.label_font(label,size,bold)
            w=draw.textlength(label,font=font)
            x=max(left+6,min(right-w-6,x));y=max(top+11,min(bottom-11,y))
            box=(x-2,y-9,x+w+2,y+9)
            if any(not (box[2]<q[0] or box[0]>q[2] or box[3]<q[1] or box[1]>q[3]) for q in occupied):
                return False
            occupied.append(box)
            draw.text((x,y),label,font=font,fill=color,anchor="lm",stroke_width=2,stroke_fill=FACE)
            return True

        ends=[]
        for axis in range(3):
            xyz=self.base.copy()
            xyz[axis]=self.end[axis]
            end=p(xyz)
            ends.append(end)
            line(a,end,AXIS,1);arrow(a,end,AXIS)

        for i,end in enumerate(ends):
            label=self.data["axes"][i]
            w=draw.textlength(label,font=self.label_font(label,15,True))
            for dx,dy in [(7 if end[0]>=a[0] else -w-7,12),(7,-14),(-w-7,20),(7,25)]:
                if put(label,end[0]+dx,end[1]+dy,"#294853",15,True):
                    break

        for axis,end in enumerate(ends):
            dx,dy=end[0]-a[0],end[1]-a[1]
            length=math.hypot(dx,dy)
            if length<4:
                continue
            nx,ny=-dy/length,dx/length
            last=None
            for value in tick_values(self.lo[axis],self.hi[axis]):
                q=self.base.copy();q[axis]=value
                t=p(q)
                line((t[0]-nx*2,t[1]-ny*2),(t[0]+nx*3,t[1]+ny*3),AXIS)
                if last and math.dist(t[:2],last[:2])<25:
                    continue
                if put(format_number(value),t[0]+nx*12-4,t[1]+ny*12,AXIS,13):
                    last=t

        for pt,(label,*_) in zip(coords,self.data["points"]):
            if label:
                for dx,dy in [(8,-11),(8,12),(-31,-12),(-31,11),(9,-22)]:
                    if put(label,pt[0]+dx,pt[1]+dy,INK,16,True):
                        break

        x,y=38,545
        for i,label in enumerate(self.data["legend"]):
            size=draw.textlength(label,font=self.font(16))
            if x+size+40>WIDTH-40:
                x,y=38,y+23
            draw.ellipse((x,y+3,x+12,y+15),fill=PALETTE[i])
            draw.text((x+19,y),label,font=self.font(16),fill=INK)
            x+=size+52

        def caption_lines(caption):
            lines,buf=[],""
            for word in caption.split():
                text=(buf+" "+word).strip()
                if draw.textlength(text,font=self.font(15))>WIDTH-80:
                    lines.append(buf);buf=word
                else:
                    buf=text
            return [*lines,buf]

        for i,text in enumerate(caption_lines(self.data["caption"])):
            draw.text((38,576+i*20),text,font=self.font(15),fill=SUBDUED)
        return image


def build(root, regular, bold):
    data = json.loads((root/"rotate-model.json").read_text())
    data["palette"] = PALETTE
    template = (root/"rotate-template.html").read_text()
    model = json.dumps(data,ensure_ascii=False).replace("<","\\u003c")
    (root/"rotate.html").write_text(template.replace("__TITLE__",html.escape(data["title"])).replace("__DATA__",model))
    scene = Scene(data,regular,bold)
    images = [scene.frame(-.94+i*math.tau/FRAMES) for i in range(FRAMES)]
    images[0].save(root/"rotate.gif",save_all=True,append_images=images[1:],duration=1000//FPS,loop=0,optimize=True)


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--font",required=True,help="Path to a regular font with mathematical symbols")
    parser.add_argument("--bold",required=True,help="Path to its bold companion")
    parser.add_argument("--output",type=Path,default=Path(__file__).resolve().parent)
    args=parser.parse_args()
    build(args.output,args.font,args.bold)
