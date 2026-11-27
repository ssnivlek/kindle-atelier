"""Render original, fictional documentation previews; no device/network access.

Requires Pillow. These are layout demonstrations, NOT screenshots or live data.
Run: python3 examples/render_demos.py --output-dir /tmp/kindle-atelier-demo
"""
import argparse
import math
import subprocess
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H = 1072, 1448

FONT_PATH = None

@lru_cache(maxsize=64)
def font(size, bold=False):
    if FONT_PATH:
        face = ImageFont.truetype(str(FONT_PATH), size)
    else:
        try:
            return ImageFont.truetype('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf', size)
        except OSError:
            try:
                name = subprocess.check_output(['fc-match', 'sans', '-f', '%{file}'], text=True).strip()
                face = ImageFont.truetype(name, size)
            except (OSError, subprocess.CalledProcessError) as exc:
                raise RuntimeError('Provide --font with a licensed Unicode TrueType font') from exc
    try:
        axes = face.get_variation_axes()
        face.set_variation_by_axes([700 if bold and a['name'] == b'Weight' else a['default'] for a in axes])
    except (AttributeError, OSError):
        pass
    return face

class Page:
    def __init__(self):
        self.image = Image.new('L', (W, H), 255)
        self.draw = ImageDraw.Draw(self.image)
    def text(self, x, y, label, size=28, bold=False, fill=0):
        self.draw.text((x, y), label, font=font(size, bold), fill=fill)
    def card(self, x, y, w, h, fill=255):
        self.draw.rounded_rectangle((x, y, x+w, y+h), radius=18, outline=0, width=2, fill=fill)
    def line(self, y):
        self.draw.line((42, y, 1030, y), fill=0, width=2)
    def label_button(self, x, y, w, h, label):
        self.card(x,y,w,h)
        box = self.draw.textbbox((0,0),label,font=font(23,True))
        self.text(x+(w-(box[2]-box[0]))/2,y+(h-29)/2,label,23,True)
    def demo_footer(self):
        self.line(1360)
        self.text(42,1384,'DEMONSTRAÇÃO · DADOS FICTÍCIOS · SEM CONEXÃO',22,True)

def dashboard():
    p=Page();p.text(42,30,'Homelab',54,True);p.text(810,30,'14:30',54,True)
    p.text(44,110,'Visão geral',30);p.text(500,116,'Cidade de exemplo · DEMO',24)
    p.line(174)
    p.card(42,204,988,294);p.text(68,226,'CLIMA EXTERNO · DEMONSTRAÇÃO',23)
    p.text(68,275,'24°',94,True);p.text(360,285,'Parcialmente nublado',33)
    p.text(360,348,'Umidade 62%',28);p.text(360,402,'Vento 9 km/h',28)
    p.draw.ellipse((900,242,972,314),outline=0,width=4)
    p.draw.rounded_rectangle((873,285,1006,338),radius=24,fill=255,outline=0,width=4)
    for i,(day,high,low,condition) in enumerate([('Hoje','26°','18°','Sol entre nuvens'),('Amanhã','25°','17°','Parcialmente nublado'),('Depois','23°','16°','Chuva leve')]):
        x=42+i*336;p.card(x,522,316,164);p.text(x+20,540,day,25,True)
        p.text(x+20,582,high+' / '+low,32);p.text(x+20,636,condition,21)
    p.card(42,712,480,142);p.text(66,732,'INTERIOR · EXEMPLO',21)
    p.text(66,770,'23 °C',44,True);p.text(285,789,'Desligado',22)
    p.card(548,712,482,142);p.text(572,732,'TELEVISÃO · EXEMPLO',21);p.text(572,775,'Em espera',34,True)
    labels=['Ar-condicionado','Ventilação e luz','Timers','Televisão','Controle da TV','Teclado da TV','Sistema','Atualizar','Voltar ao leitor']
    for i,label in enumerate(labels):p.label_button(42+(i%3)*336,880+(i//3)*154,316,136,label)
    p.demo_footer();return p.image

def library():
    p=Page();p.text(42,25,'Kindle Atelier',38,True);p.text(834,30,'DEMO',30,True)
    p.text(42,100,'Biblioteca',28,True);p.text(265,100,'Autores',28);p.text(455,100,'Séries',28);p.text(620,100,'Etiquetas',28)
    p.line(150)
    books=[('Jardins de Papel','Ana Exemplo',24),('Maré de Estrelas','Bruno Exemplo',57),('O Último Farol','Clara Exemplo',11),('Atlas do Silêncio','Davi Exemplo',83),('Entre Duas Luas','Eva Exemplo',36),('Pequenos Universos','Fábio Exemplo',68)]
    for i,(title,author,progress) in enumerate(books):
        x=42+(i%3)*336;y=190+(i//3)*540
        p.card(x,y,316,372,fill=235-i*13)
        # Original fictional cover designs, drawn by code rather than imported artwork.
        ink=20
        p.text(x+20,y+20,'ATELIER · DEMO',17,True)
        words=title.split();lines=[];line=''
        for word in words:
            candidate=(line+' '+word).strip()
            if p.draw.textlength(candidate,font=font(30,True))>278 and line:
                lines.append(line);line=word
            else:line=candidate
        lines.append(line)
        for j,line in enumerate(lines):p.text(x+20,y+57+j*39,line,30,True)
        cx,cy=x+158,y+239
        if i==0:
            for j in range(4):
                dx=cx-75+j*38
                p.draw.ellipse((dx,cy-35,dx+44,cy+36),outline=ink,width=3)
                p.draw.line((dx+22,cy-48,dx+22,cy+69),fill=ink,width=2)
        elif i==1:
            for j in range(18):
                xx=x+25+(j*47)%265;yy=y+168+(j*31)%70
                p.draw.ellipse((xx,yy,xx+3,yy+3),fill=ink)
            for k in range(4):
                pts=[(x+22+t,cy+28+k*13+int(7*math.sin(t/31)))for t in range(270)]
                p.draw.line(pts,fill=ink,width=2)
        elif i==2:
            p.draw.polygon([(cx-37,cy+65),(cx-20,cy-44),(cx+20,cy-44),(cx+37,cy+65)],outline=ink,width=3)
            p.draw.rectangle((cx-25,cy-67,cx+25,cy-42),outline=ink,width=3)
            p.draw.polygon([(cx-34,cy-68),(cx,cy-91),(cx+34,cy-68)],fill=ink)
            for side in [-1,1]:p.draw.line((cx+side*30,cy-55,cx+side*115,cy-90),fill=ink,width=2)
            p.draw.line((x+26,cy+67,x+290,cy+67),fill=ink,width=3)
        elif i==3:
            p.draw.ellipse((cx-63,cy-63,cx+63,cy+63),outline=ink,width=3)
            p.draw.line((cx-95,cy,cx+95,cy),fill=ink,width=2)
            p.draw.line((cx,cy-85,cx,cy+85),fill=ink,width=2)
            p.draw.polygon([(cx,cy-55),(cx+18,cy+24),(cx,cy+12),(cx-18,cy+24)],fill=ink)
        elif i==4:
            for dx in [-56,56]:
                p.draw.ellipse((cx+dx-45,cy-45,cx+dx+45,cy+45),fill=ink)
                p.draw.ellipse((cx+dx-25,cy-57,cx+dx+65,cy+33),fill=235-i*13)
        else:
            for r in [38,61,83]:p.draw.ellipse((cx-r,cy-r//2,cx+r,cy+r//2),outline=ink,width=2)
            p.draw.ellipse((cx-18,cy-18,cx+18,cy+18),fill=ink)
            for dx,dy in [(-65,-36),(48,38),(70,-15)]:p.draw.ellipse((cx+dx-6,cy+dy-6,cx+dx+6,cy+dy+6),fill=ink)
        p.text(x+20,y+335,author,19)
        p.text(x,y+389,title,23,True);p.text(x,y+426,author,22)
        p.draw.rounded_rectangle((x,y+471,x+316,y+482),radius=5,fill=220)
        p.draw.rounded_rectangle((x,y+471,x+int(316*progress/100),y+482),radius=5,fill=0)
        p.text(x+260,y+494,str(progress)+'%',20)
    p.text(310,1310,'Biblioteca fictícia · grade 3 × 2',25)
    p.demo_footer();return p.image

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir',type=Path,required=True)
    parser.add_argument('--font',type=Path,help='Optional licensed Unicode TrueType font')
    args=parser.parse_args()
    global FONT_PATH
    FONT_PATH=args.font
    args.output_dir.mkdir(parents=True,exist_ok=True)
    for name,im in [('dashboard-home-demo.png',dashboard()),('library-grid-demo.png',library())]:
        im.save(args.output_dir/name)
        print('Rendered fictional preview:',name)

if __name__=='__main__':main()
