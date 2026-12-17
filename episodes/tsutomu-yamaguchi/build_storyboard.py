import json
man=json.load(open('episodes/tsutomu-yamaguchi/broll/manifest.json'))
def credit(f):
    m=man[f]; return {k:m[k] for k in ('title','author','source','license','url','year')}
def host(expr,mov,x=-0.85,z=1.2,at=0,facing='right'):
    return {"id":"host","species":"host","hostVariant":"jornalista","position":[x,0,z],"facing":facing,"scale":1.0,
      "expressions":[{"atMs":at,"expression":expr}],"movements":[{"atMs":at,"movement":mov}]}
def cam(at,pos,look,fov=46,ease='inOut'):
    return {"atMs":at,"position":pos,"lookAt":look,"fov":fov,"ease":ease}
def broll(id_,s,e,img,label,trans='flash',kb=None,hl=None,expr='curioso'):
    d={"id":id_,"sceneType":"archival_broll","startMs":s,"endMs":e,"transitionIn":trans,
       "image":f"episodes/tsutomu-yamaguchi/broll/{img}","credit":credit(img),"label":label,
       "kenBurns":kb or {"from":{"x":0.5,"y":0.45,"scale":1.05},"to":{"x":0.5,"y":0.4,"scale":1.35}},
       "hostOverlay":{"corner":"bottom-left","hostVariant":"jornalista","movement":"apontando","expression":expr,"display":"sprite"}}
    if hl: d["highlights"]=hl
    return d
def scene3d(id_,s,e,setting,sky,trans,chars,props=None,models=None,look=None,dressing=True):
    if setting=='stage':
        for c in chars: c['position'][1]=0.5
    return {"id":id_,"sceneType":"three_3d","startMs":s,"endMs":e,"transitionIn":trans,"setting":setting,
      "sky":[{"atMs":s,"preset":sky}],"dressing":dressing,"look":look or {"saturation":-0.1,"vignette":0.45},
      "camera":[cam(s,[0,2.2,9.5],[0,1.4,-0.5],48),cam((s+e)//2,[0.3,1.8,7.6],[0,1.35,-0.3],46,'whip'),cam(e,[0.3,1.8,7.4],[0,1.35,-0.3],46,'linear')],
      "characters":chars,"props":props or [],"models":models or []}

scenes=[
 broll('abertura-dossie',0,3188,'hiroshima_2.jpg','[ HIROSHIMA · MEMORIAL DA PAZ ]','cut',
   kb={"from":{"x":0.5,"y":0.4,"scale":1.1},"to":{"x":0.5,"y":0.36,"scale":1.4}},expr='chocado'),
 scene3d('gancho',3188,5730,'city_street','sunset','cut',[host('chocado','apontando',at=0)],
   props=[]),
 scene3d('ficha',5730,8993,'stage','day','whip',[host('curioso','parado',at=5730)],
   props=[{"type":"face_prop","id":"dossie","kind":"paper","position":[0.85,0.9,-0.4],"scale":0.9,"popInAtMs":6154}]),
 broll('hiroshima-foto',8993,11631,'hiroshima_1.jpg','[ HIROSHIMA · MEMORIAL DA PAZ ]','flash',
   kb={"from":{"x":0.45,"y":0.42,"scale":1.1},"to":{"x":0.45,"y":0.38,"scale":1.5}},
   hl=[{"rect":[0.33,0.28,0.22,0.34],"style":"circle","atMs":9364}]),
 broll('hiroshima-zoom',11631,14163,'hiroshima_2.jpg','[ HIROSHIMA · 06/08/1945 ]','cut',
   kb={"from":{"x":0.5,"y":0.4,"scale":1.15},"to":{"x":0.5,"y":0.35,"scale":1.55}},expr='chocado'),
 broll('hiroshima-detalhe',14163,16048,'hiroshima_1.jpg','[ HIROSHIMA · 06/08/1945 ]','cut',
   kb={"from":{"x":0.45,"y":0.38,"scale":1.5},"to":{"x":0.45,"y":0.35,"scale":1.75}},expr='chocado'),
 scene3d('volta-casa',16048,17627,'road','sunset','layer_wipe',
   [host('curioso','andando',x=-0.9,at=16048),
    {"id":"yamaguchi","species":"stickbean","position":[0.55,0,0.6],"facing":"left","scale":0.95,"outfit":"uniforme","outfitColor":"#334155","expressions":[{"atMs":16048,"expression":"neutro"}],"movements":[{"atMs":16048,"movement":"andando"}]}]),
 scene3d('chegada',17627,18908,'field','sunset','whip',
   [host('curioso','andando',x=-0.9,at=17627),
    {"id":"yamaguchi2","species":"stickbean","position":[0.55,0,0.6],"facing":"left","scale":0.95,"outfit":"uniforme","outfitColor":"#334155","expressions":[{"atMs":17627,"expression":"neutro"}],"movements":[{"atMs":17627,"movement":"andando"}]}]),
 broll('nagasaki-foto',18908,21610,'nagasaki_1.jpg','[ NAGASAKI · ESTÁTUA DA PAZ ]','flash',
   kb={"from":{"x":0.5,"y":0.42,"scale":1.05},"to":{"x":0.5,"y":0.38,"scale":1.3}},expr='chocado'),
 broll('nagasaki-arvore',21610,24788,'nagasaki_2.jpg','[ NAGASAKI · 09/08/1945 ]','cut',
   kb={"from":{"x":0.5,"y":0.45,"scale":1.05},"to":{"x":0.5,"y":0.4,"scale":1.3}},expr='chocado'),
 scene3d('decadas',24788,29396,'stage','night','layer_wipe',[host('desconfiado','parado',at=24788)],
   props=[{"type":"face_prop","id":"dossie2","kind":"paper","position":[0.85,0.9,-0.4],"scale":0.9,"popInAtMs":25688}]),
 broll('reconhecimento-foto',29396,32754,'nagasaki_1.jpg','[ NAGASAKI · MEMORIAL ]','flash',
   kb={"from":{"x":0.5,"y":0.35,"scale":1.35},"to":{"x":0.5,"y":0.32,"scale":1.6}},expr='curioso'),
 scene3d('reconhecimento',32754,36716,'stage','day','whip',[host('curioso','apontando',at=32754)],
   props=[{"type":"face_prop","id":"dossie3","kind":"paper","position":[0.85,0.9,-0.4],"scale":0.9,"popInAtMs":32860}]),
 scene3d('final',36716,42576,'field','day','layer_wipe',[host('neutro','parado',x=0,z=1.0,at=36716,facing='camera')],
   look={"saturation":0.1,"vignette":0.3}),
]
sb={
 "slug":"tsutomu-yamaguchi",
 "title":"Ele sobreviveu às DUAS bombas atômicas",
 "badge":"HISTORIA","estrutura":"dossie","hostVariant":"jornalista",
 "brandWatermark":True,"brandOutro":{"durationMs":1100,"tagline":"@camadaextratv"},
 "durationMs":42576,
 "audio":{"narration":"episodes/tsutomu-yamaguchi/audio/narration.mp3","captions":"episodes/tsutomu-yamaguchi/audio/captions.json","bgm":{"id":"bgm_mystery","volume":0.15}},
 "emphasis":[{"word":"duas","color":"primary"},{"word":"noventa","color":"accent"},{"word":"Hiroshima,","color":"primary"},{"word":"Nagasaki,","color":"primary"},{"word":"única","color":"accent"},{"word":"nucleares.","color":"accent"}],
 "stamps":[
   {"atMs":1490,"toMs":3188,"text":"DUAS\nBOMBAS","color":"primary","x":0.5,"y":0.3,"rotation":-7,"size":110},
   {"atMs":23125,"toMs":24788,"text":"DE NOVO","color":"primary","x":0.5,"y":0.3,"rotation":6,"size":120},
   {"atMs":32860,"toMs":36716,"text":"ÚNICO\nRECONHECIDO","color":"accent","x":0.42,"y":0.22,"rotation":-5,"size":92}],
 "graphics":[
   {"kind":"title_card","startMs":3188,"endMs":5730,"y":0.2,"title":"93 ANOS","subtitle":"DEPOIS DAS DUAS BOMBAS","color":"accent"},
   {"kind":"title_card","startMs":5730,"endMs":8993,"y":0.2,"title":"YAMAGUCHI","subtitle":"TSUTOMU · ENGENHEIRO DE NAGASAKI","color":"primary"},
   {"kind":"flow_nodes","startMs":16048,"endMs":18908,"y":0.22,"title":"A VOLTA PRA CASA","nodes":[{"label":"HIROSHIMA","color":"primary","atMs":16048},{"label":"FERIDO","color":"accent","atMs":16832},{"label":"NAGASAKI","color":"primary","atMs":17828}]},
   {"kind":"title_card","startMs":24788,"endMs":29396,"y":0.2,"title":"SÓ NAGASAKI","subtitle":"NO REGISTRO OFICIAL, POR DÉCADAS","color":"primary"},
   {"kind":"stat","startMs":38188,"endMs":42576,"y":0.2,"value":93,"suffix":" ANOS","label":"DEFENDENDO UM MUNDO SEM ARMAS NUCLEARES","countMs":900}],
 "sfx":[
   {"id":"stamp_hit","atMs":1490,"word":"bombas","volume":0.85},
   {"id":"crowd_gasp","atMs":3188,"volume":0.6},
   {"id":"pop_in","atMs":3188,"volume":0.55},
   {"id":"whoosh_fast","atMs":5730,"volume":0.55},
   {"id":"pop_in","atMs":6154,"volume":0.55},
   {"id":"camera_click","atMs":8993,"volume":0.55},
   {"id":"sub_bass_drop","atMs":14714,"word":"bomba","volume":0.8},
   {"id":"whoosh_fast","atMs":16048,"volume":0.55},
   {"id":"camera_click","atMs":18908,"volume":0.55},
   {"id":"sub_bass_drop","atMs":21324,"word":"bomba","volume":0.8},
   {"id":"stamp_hit","atMs":23125,"word":"sobreviveu","volume":0.85},
   {"id":"whoosh_fast","atMs":24788,"volume":0.55},
   {"id":"camera_click","atMs":29396,"volume":0.55},
   {"id":"stamp_hit","atMs":32860,"word":"única","volume":0.85},
   {"id":"ding_idea","atMs":34809,"volume":0.6},
   {"id":"whoosh_fast","atMs":36716,"volume":0.5},
   {"id":"pop_in","atMs":38188,"volume":0.55}],
 "scenes":scenes}
json.dump(sb,open('episodes/tsutomu-yamaguchi/storyboard.json','w'),ensure_ascii=False,indent=1)
print('ok',len(scenes))
