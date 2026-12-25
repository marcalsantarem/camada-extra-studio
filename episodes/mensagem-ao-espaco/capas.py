#!/usr/bin/env python3
"""Fundos das capas (nave da NASA + disco de ouro recortado) e thumbnail.json. Rode da raiz do repositório."""
import json
from PIL import Image,ImageDraw,ImageEnhance,ImageFilter,ImageOps
S="mensagem-ao-espaco"; D=f'episodes/{S}/imagens/'; W,H=1920,1080
def viv(i,c,b,k=1.05): return ImageEnhance.Contrast(ImageEnhance.Brightness(ImageEnhance.Color(i).enhance(c)).enhance(b)).enhance(k)
def cola(f,d,cx,cy,rot=0,borda=16):
    a=viv(Image.open(D+'disco.jpg').convert('RGB').crop((51,36,1232,1210)).resize((d,d),Image.LANCZOS),1.25,1.35,1.1)
    m=Image.new('L',(d*2,d*2)); ImageDraw.Draw(m).ellipse((8,8,d*2-8,d*2-8),fill=255); a.putalpha(m.resize((d,d),Image.LANCZOS)); a=a.rotate(rot,Image.BICUBIC)
    x,y=int(cx-d/2),int(cy-d/2); g=Image.new('RGBA',f.size); ImageDraw.Draw(g).ellipse((x-60,y-60,x+d+60,y+d+60),fill=(255,190,60,150)); f=Image.alpha_composite(f.convert('RGBA'),g.filter(ImageFilter.GaussianBlur(55)))
    ImageDraw.Draw(f).ellipse((x-borda,y-borda,x+d+borda,y+d+borda),fill=(247,243,234,255)); f.alpha_composite(a,(max(x,0),max(y,0)),(max(-x,0),max(-y,0))); return f
nave=ImageOps.mirror(viv(Image.open(D+'inter2.jpg').convert('RGB'),1.3,1.45))
larga=Image.new('RGB',(2500,1080)); larga.paste(ImageOps.mirror(nave.crop((0,0,580,1080))),(0,0)); larga.paste(nave,(580,0))  # mais céu à esquerda, para o texto
def rec(im,x,y,w): return im.crop((x,y,x+w,y+int(w*9/16))).resize((W,H),Image.LANCZOS)
rec(larga,60,0,1920).save(D+'capa_nave.jpg',quality=93)
cola(rec(larga,130,0,1920),430,1130,825,-12).convert('RGB').save(D+'capa_disco.jpg',quality=93)
t=viv(Image.open(D+'terranoite.jpg').convert('RGB'),1.5,1.9,1.1).crop((380,250,1380,812)).resize((W,H),Image.LANCZOS)
cola(t,900,1480,470,8,20).convert('RGB').save(D+'capa_terra.jpg',quality=93)
I=lambda f:f"{D}{f}.jpg"
def L(at,h,rot,expr,size,mw,off,**x): return {"16x9":dict(anchor="left",size=size,maxWidth=mw,badge=False,textStyle="flat",vignette=.15,host=dict(display="expression",outline="surface",variant="padrao",expression=expr,at=at,height=h,rotate=rot),textOffset=off,**x)}
im=lambda f:dict(kind="image",src=I(f)); M=[dict(text="MENSAGEM"),dict(text="AO ESPAÇO",color="accent")]
v=[dict(id="a",note="gatilho: orgulho; arquétipo: prova real (a nave Voyager e o disco)",background=im("capa_disco"),lines=M,tag=dict(text="EM PORTUGUÊS!",scale=.68),layouts=L([.92,.98],.3,5,"chocado",138,.7,[0,-.14])),
 dict(id="b",note="gatilho: curiosidade; arquétipo: destinatário",background=im("capa_nave"),lines=[dict(text="ALGUÉM"),dict(text="OUVIU?",color="accent")],tag=dict(text="MENSAGEM AO ESPAÇO",scale=.5),layouts=L([.92,.98],.3,-5,"chocado",150,.7,[0,0])),
 dict(id="c",note="gatilho: absurdo; arquétipo: objeto gigante (o disco) sobre a Terra",background=im("capa_terra"),lines=M,tag=dict(text="GRAVADA EM OURO",scale=.6),layouts=L([.93,.98],.32,5,"chocado",128,.7,[0,.02]))]
p=f'episodes/{S}/thumbnail.json'; d=json.load(open(p)); d.update(subject="mensagem ao espaço",variants=v,chosen="a"); json.dump(d,open(p,'w'),ensure_ascii=False,indent=2)
