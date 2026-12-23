import json,alt
from pathlib import Path
from PIL import Image,ImageDraw,ImageOps
for k,i in(("goya_fome",381374),("goya_vao",381375)):
    if not Path(f"alt/{k}.jpg").exists(): alt.J[k]=("met",i); print(alt.f(k))
R=Path("/home/user/camada-extra-studio/episodes/ano-sem-verao"); C=json.loads((R/"creditos.json").read_text())
IA=lambda i:dict(source="Internet Archive",license="Domínio público",url=f"https://archive.org/details/{i}")
LO=lambda k:dict(source="Biblioteca do Congresso (EUA)",license="Sem restrições conhecidas",url="https://www.loc.gov/pictures/")
def loc(k): return dict(source="Library of Congress",license="Sem restrições conhecidas",url=json.load(open(f"alt/{k}.json"))["page"])
def met(k): return dict(source="The Met",license="CC0",url=json.load(open(f"alt/{k}.json"))["page"])
def nasa(k): return dict(source="NASA",license="Domínio público",url=json.load(open(f"alt/{k}.json"))["page"])
MHN=dict(author="Alberto Henschel & Co.",year="c. 1870–1880",source="Museu Histórico Nacional, via Internet Archive",license="Domínio público",url="https://archive.org/details/pdffile-13")
X={ # chave: (arquivo, recorte x0,y0,x1,y1, título, autor, ano, fonte, opções)
"mary":("mary_livro",(.17,.17,.83,.70),"Mary Shelley, gravura do retrato de Rothwell","Segundo Richard Rothwell","1889",IA("lifelettersofmar01marsrich"),"g"),
"front1831":("front1831_livro",(.283,.176,.872,.672),"Frankenstein, gravura da edição de 1831","Theodor von Holst / W. Chevalier","1831",IA("shelleyfrankenstein3ed"),"c"),
"livro1818":("rosto1818",(.075,.02,.91,.90),"Frankenstein, primeira edição","Mary Shelley","1818",IA("shelleyfrankenstein01"),""),
"polidori":("polidori_diario",(.08,.03,.95,.62),"O diário de John William Polidori, 1816","Editado por W. M. Rossetti","1911",IA("cu31924013536937"),""),
"vampiro":("vampiro_livro",(0,.02,1,.93),"O Vampiro, folha de rosto","John Polidori","1819",IA("vampyretale00poli"),""),
"raffles":("raffles_livro",(.08,.12,.90,.635),"Busto de Stamford Raffles, gravura","Autor desconhecido","1830",IA("india.history.resource.77382"),""),
"holyoke":("holyoke_velho",(.08,.08,.95,.70),"Edward Holyoke","Pendleton","1829",IA("b29296900"),""),
"krudener":("krudener_livro",(.08,.13,.92,.785),"Baronesa de Krüdener e o filho","Segundo Angelica Kauffmann","1893",IA("lifelettersofmad00fordiala"),""),
"percy":("percy_livro",(.155,.15,.85,.79),"Percy Shelley","Gravura em “The Life of Percy Bysshe Shelley”","1886",IA("lifepercybysshe02dowdgoog"),"g"),
"friburgo":("nf49",(.08,.10,.925,.89),"Vistas do Rio de Janeiro e de Nova Friburgo",None,None,MHN,""),
"picos2":("nf54",(.07,.12,.935,.89),"Vistas do Rio de Janeiro e de Nova Friburgo",None,None,MHN,""),
"picos":("nf55",(.07,.14,.93,.88),"Vistas do Rio de Janeiro e de Nova Friburgo",None,None,MHN,""),
"byron":("byron_pga",(.13,.075,.89,.80),"Lord Byron","Gravura","século 19",loc("byron_pga"),""),
"java":("java_aldeia",(.085,.10,.495,.84),"Aldeia perto de Batávia, Java","Keystone View Company","1923",loc("java_aldeia"),""),
"merapi_lit":("java_canal",(.085,.12,.495,.86),"Canal em Batávia, Java","Keystone View Company","1923",loc("java_canal"),""),
"kelud9":("java_vulcao",(.09,.12,.495,.84),"Vulcão ativo em Java","Keystone View Company","1919",loc("java_vulcao"),""),
"kelud1":("kodiak",(.03,.05,.97,.90),"Igreja coberta de cinza do vulcão Katmai, Alasca","Autor desconhecido","1912",loc("kodiak"),""),
"kelud":("papandayan",(.09,.14,.495,.84),"Cratera do Papandayan, Java","Autor desconhecido","1902",loc("papandayan"),""),
"tephra":("stpierre2",(.02,.03,.98,.95),"Ruínas após a erupção do Pelée, Martinica","Autor desconhecido","1902",loc("stpierre2"),""),
"tambora_paisagem":("tambora_88",(.30,.15,.80,.45),"Cratera do Tambora","Tripulação do STS-26","1988",nasa("tambora_88"),""),
"tambora_savana":("tambora_19",(0,.08,1,1),"Tambora, visto da Estação Espacial","Tripulação da Expedição 59","2019",nasa("tambora_19"),"c"),
"tambora_aereo":("tambora_09",(0,.0,1,.955),"Cratera do Tambora vista do espaço","Tripulação da Expedição 20","2009",nasa("tambora_09"),"c"),
"tambora_pan":("tambora_09",(.05,.03,.78,.68),"Cratera do Tambora vista do espaço","Tripulação da Expedição 20","2009",nasa("tambora_09"),"c"),
"caldeira":("tambora_09",(.26,.17,.78,.80),"Cratera do Tambora vista do espaço","Tripulação da Expedição 20","2009",nasa("tambora_09"),"c"),
"pinatubo":("sarychev",(0,0,1,.955),"Erupção do vulcão Sarychev vista do espaço","Tripulação da Expedição 20","2009",nasa("sarychev"),""),
"sol_branco":("sol_923",(0,0,1,.965),"O Sol com manchas","SDO/GSFC","2014",nasa("sol_923"),""),
"turner":("baleeiros",(.01,.01,.99,.99),"Baleeiros","J. M. W. Turner","c. 1845",met("baleeiros"),""),
"dois_homens":("friedrich_lua",(.02,.03,.98,.97),"Dois homens contemplando a lua","Caspar David Friedrich","c. 1825–30",met("friedrich_lua"),""),
"monge":("elba",(.02,.02,.98,.98),"O rio Elba ao luar","Johan Christian Dahl","1833",met("elba"),""),
"weymouth":("tempestade_met",(.02,.02,.98,.98),"Tempestade na costa da Normandia","Eugène Isabey","c. 1850",met("tempestade_met"),""),
"diodati":("lago_genebra",(.025,.03,.975,.94),"Montreux e o lago de Genebra","Detroit Publishing Co.","c. 1890–1900",loc("lago_genebra"),""),
"lago_casa":("ouchy",(.02,.03,.94,.93),"Ouchy, lago de Genebra","Detroit Publishing Co.","c. 1890–1900",loc("ouchy"),""),
"lago_barco":("clarens",(.02,.03,.98,.92),"Clarens, lago de Genebra","Detroit Publishing Co.","c. 1890–1900",loc("clarens"),""),
"diodati_hoje":("chillon2",(.04,.03,.97,.93),"Castelo de Chillon, lago de Genebra","Detroit Publishing Co.","c. 1890–1900",loc("chillon2"),""),
"lago_vela":("chillon",(.03,.03,.97,.92),"Castelo de Chillon, lago de Genebra","Detroit Publishing Co.","c. 1890–1900",loc("chillon"),""),
"fome":("goya_fome",(.262,.215,.782,.755),"“Cruel lástima!”, a fome de 1811–12 em Madri","Francisco de Goya","c. 1812–15",met("goya_fome"),""),
"goya_vao":("goya_vao",(.243,.24,.758,.765),"“Clamores em vão”","Francisco de Goya","c. 1812–15",met("goya_vao"),"")}
for k,(f,b,t,a,y,s,o) in X.items():
    m=Image.open(f"alt/{f}.jpg"); w,h=m.size; m=m.crop((int(b[0]*w),int(b[1]*h),int(b[2]*w),int(b[3]*h)))
    if "g" in o: m=ImageOps.grayscale(m).convert("RGB")
    if "g" in o or "c" in o: m=ImageOps.autocontrast(m,cutoff=.5)
    if max(m.size)<1920: z=1920/max(m.size); m=m.resize((int(m.width*z),int(m.height*z)),Image.LANCZOS)
    if k=="percy": from PIL import ImageFilter; m=m.resize((m.width//7,m.height),Image.BOX).resize(m.size,Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.2)) if 0 else m.filter(ImageFilter.GaussianBlur(5))
    if k=="mary":
        q=Image.new("L",m.size,0); ImageDraw.Draw(q).ellipse((14,14,m.width-14,m.height-14),fill=255); from PIL import ImageFilter; m=Image.composite(m,Image.new("RGB",m.size,"#191919"),q.filter(ImageFilter.GaussianBlur(8)))
    m.thumbnail((2400,2400)); m.save(R/f"imagens/{k}.jpg",quality=91)
    C[k]=dict(title=t,**{q:v for q,v in s.items()}); 
    if a: C[k]["author"]=a
    if y: C[k]["year"]=y
(R/"creditos.json").write_text(json.dumps(C,ensure_ascii=False,indent=1)+"\n")
n=list(X);W,H=250,205;im=Image.new("RGB",(8*W,((len(n)-1)//8+1)*H));d=ImageDraw.Draw(im)
for i,k in enumerate(n):
    m=Image.open(R/f"imagens/{k}.jpg");m.thumbnail((W-4,H-16));im.paste(m,(i%8*W,i//8*H+13));d.text((i%8*W,i//8*H),k,fill="yellow")
im.save("s.jpg")
# retratos em medalhão
from PIL import ImageFilter,ImageEnhance
def med(k,b=None):
    m=Image.open(R/f"imagens/{k}.jpg").convert("RGB"); w,h=m.size; b=b or (14,14,w-14,h-14)
    q=Image.new("L",(w,h),0); ImageDraw.Draw(q).ellipse(b,fill=255); f=m.convert("RGBA"); f.putalpha(q.filter(ImageFilter.GaussianBlur(3)))
    d=ImageDraw.Draw(f); d.ellipse(b,outline=(196,164,104,255),width=max(6,w//110)); f.save(R/f"imagens/{k}_fg.webp",quality=92)
    ImageEnhance.Brightness(m.crop((w//5,h//6,w*4//5,h*4//5)).resize((w,h)).filter(ImageFilter.GaussianBlur(90))).enhance(.45).save(R/f"imagens/{k}_bg.jpg",quality=88)
med("mary"); H=Image.open(R/"imagens/holyoke.jpg").size; med("holyoke",(int(.07*H[0]),int(.04*H[1]),int(.93*H[0]),int(.90*H[1])))
