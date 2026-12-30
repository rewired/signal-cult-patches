"""Build the Drift and signed-speed edition on the Countershaft chassis."""
from pathlib import Path
import json
import runpy
import sys
sys.dont_write_bytecode = True
from iron_loop import write_loop

root, output = (Path(s).resolve() for s in sys.argv[1:3])
original_args = sys.argv
sys.argv = [sys.argv[0], str(root), str(output/'base'), '--show']
base = runpy.run_path(str(Path(__file__).with_name('counterturn.py')))
modules, cables, labels = (base[k] for k in ('modules','cables','labels'))
add, wire, versions = (base[k] for k in ('add','wire','versions'))
audio, cv, timing, pitch, yellow, peach = (base[k] for k in ('audio','cv','timing','pitch','yellow','peach'))
versions["NYSTHI"] = "2.4.23"
removed = {20,21,22,24,25,26,33,621,*range(110,123)}
modules[:] = [m for m in modules if m['id'] not in removed]
labels[:] = [l for l in labels if l['moduleId'] not in removed]
cables[:] = [c for c in cables if not {c['inputModuleId'],c['outputModuleId']} & removed
             and c['inputModuleId'] not in [23,40,41,42,43,52,61,62,73,74]
             and c['outputModuleId'] != 71]
for i, cable in enumerate(cables):
    cable["id"] = 1000+i
ms = {m['id']:m for m in modules}

def params(mid, values):
    m=ms[mid]
    d={q['id']:q['value'] for q in m['params']}
    d.update(values)
    m['params']=[dict(id=k,value=float(v)) for k,v in d.items()]

def role(mid, name, hp):
    l=next(a for a in labels if a['moduleId']==mid)
    width=6.5*len(name)+7.
    l.update(text=name,width=width,x=(hp*15-width)/2.)

# Pinned chromatic notes. Lead, bass, three suspended chord voices,
# signed drive commands, reply articulation and shaft pitch.
lead = [
    [74,0,69,72,0,77,76,0], [74,0,0,65,69,0,72,69],
    [74,0,69,72,0,79,77,76], [0,72,74,0,69,0,65,0],
    [74,0,81,77,0,76,72,0], [69,0,72,74,0,77,76,0],
    [74,0,0,69,72,0,65,67], [69,0,73,76,0,79,76,73]]
bass = [
    [38,0,38,50,0,45,38,0], [34,0,34,46,0,41,0,36],
    [36,0,36,48,0,43,36,0], [31,0,43,0,38,0,41,33],
    [34,0,34,46,0,41,34,0], [36,0,36,48,0,43,36,0],
    [38,0,38,50,0,45,38,0], [33,0,33,45,0,40,43,37]]
chords=[(53,57,64),(53,57,62),(52,55,62),(53,58,62),
        (50,57,65),(52,55,64),(53,60,64),(52,55,61)]
tracks=[sum(lead,[]),sum(bass,[])]
for j in range(3):
    tracks.append([c[j] if n in (0,3,6) else 0 for c in chords for n in range(8)])
# Tune the motor one eighth before each answer, keeping the attack clean.
reply = [
    {4:69,7:65}, {1:62,5:65},
    {4:67,7:64}, {0:62,3:70,5:69,7:67},
    {1:65,4:69,7:74}, {1:72,4:67,7:64},
    {1:69,2:69,5:65}, {1:64,4:73,7:69}]
hits = {8*b+n:v for b,bar in enumerate(reply) for n,v in bar.items()}
shaft = []
for i in range(64):
    shaft.append(hits.get((i+1)%64,shaft[-1] if shaft else hits[63]))
tracks += [[84 if i//8 in (3,6,7) else 60 for i in range(64)],
           [60 if i in hits else 0 for i in range(64)], shaft]
settings={0:0,5:216,6:0,7:12}
grid=[]
for k,notes in enumerate(tracks):
    offset=16+28*k
    settings.update({offset+9:64,offset+10:13,offset+3:56,offset+16:0})
    row=[]
    for i, note in enumerate(notes):
        length=([12,7,5,8,7,10,6,5] if not k else [9,6,5,6,5,6,8,4])[i%8]
        if k in (2,3,4):
            length=13 if i%8==0 else 8
        if k==6:
            length=5 if i%8!=7 else 8
        vel=[99,74,78,96,82,89,80,74][i%8]
        row.append((128+note-60) | (vel<<12) | (length<<23) if note else 1)
    grid.append(row+[0]*64+[-1]*8)
add(130,"SignalCult","Drift",101,0,68,"Hook / bass / harmony / direction",yellow,
    settings,dict(steps=grid))
wire(4,0,130,0,timing)
wire(12,0,130,1,timing)
wire(1,10,130,19,timing)
for i in range(6):
    wire(130,8+4*(i%3),23,i,pitch)
for mid,x in [(23,169),(70,183),(71,186),(72,189)]:
    ms[mid]['pos'][0]=x
add(136,"Fundamental","ADSR",174,0,9,"Reply pulse",yellow,[.16,.41,.26,.38])
role(43,'Reply',30)
role(93,'Reply gear',10)
role(86,'Reply disc',16)
ms[601]['data']['tileNames'][4]='REPLY'
role(40,'Low pulse',30)
role(41,'Hook',30)
role(42,'Afterglow',30)
role(31,'Bass gate',9)
role(32,'Hook gate',9)
role(91,'Lead gear',10)
role(92,'Pad gear',10)
role(84,'Hook disc',16)
role(85,'Chord disc',16)
for mid,s,port in [(40,130,4),(41,130,0),(42,23,0),(43,130,28)]:
    wire(s,port,mid,14,pitch)
    wire(12,0,mid,16,timing)
    wire(1,10,mid,15,timing)
    wire(130,20,mid,17,cv)
wire(130,20,2,17,cv)
wire(130,25,136,4,timing)
wire(136,0,43,20,cv)
# No phase saw at the IR input. Continuous envelopes sweep the optics.
wire(31,0,41,21,cv)
wire(32,0,42,20,cv)
params(2,{3:81})
params(602,{1:.81})
params(40,{2:58,3:29,4:2,5:0,7:90,17:0,12:20})
params(41,{2:48,3:34,4:2,5:0,7:94,28:3,30:0,31:0,39:.035,12:39,10:63,11:59,9:5})
params(42,{2:55,3:39,4:2,5:0,7:86,15:.18,37:-.13,12:29,26:0})
# Voices 1–3 and 4–6 share the score but follow SIN and COS respectively.
add(138,"Fundamental","VCA",157,2,5,"Sway",yellow,[1,1])
add(139,"Fundamental","Merge",162,2,5,"L/R CV",yellow)
add(140,"Fundamental","Split",167,2,5,"Voices",peach)
wire(139,0,42,1,cv)
wire(42,4,140,0,audio)
ms[52]['model']='Mixer'
ms[52]['pos']=[172,2]
role(52,'L',3)
add(141,"Fundamental","Mixer",175,2,3,"R",peach)
for side,bus in enumerate((52,141)):
    wire(79,1+side,138,2+3*side,cv)
    wire(2,7,138,1+3*side,cv)
    for note in range(3):
        lane=3*side+note
        wire(138,side,139,lane,cv)
        wire(140,lane,bus,note,audio)
# Average the two sets of housings on the common BODY bus.
add(142,"Fundamental","8vert",178,2,8,"Pad body",peach,[.5])
wire(71,0,142,0,audio)
wire(142,0,72,4,audio)
params(43,{1:0,2:65,3:28,4:1,5:0,7:94,8:1,9:7,10:51,11:43,12:53,
           26:0,30:0,31:0,34:8,36:22,37:.24})
for mid,gate,env in [(31,5,[.145,.43,.68,.38]),(32,1,[.19,.47,.52,.45])]:
    params(mid,dict(enumerate(env)))
    wire(130,gate,mid,4,timing)
add(131,"Fundamental","ADSR",202,1,9,"Chord tail",yellow,[.37,.51,.51,.58])
wire(130,9,131,4,timing)
for i in range(2):
    params(61+i,{1:.94,2:.72,3:.46,4:[.21,.24][i]})
    for j,(s,port,env) in enumerate([(40,4,31),(51,0,32),((52,141)[i],0,131),(43,4,136)]):
        wire(s,port,61+i,j+1,audio)
        wire(env,0,61+i,j+5,cv)
    add(132+i,"Fundamental","Delay",139+9*i,2,9,['Left echo','Right echo'][i],peach,
        [.632 if i==0 else .675,.29,.43,.15 if i==0 else .225])
    wire(61+i,0,132+i,4,audio)
    wire(132+i,0,73+i,0,audio)
    wire(72,0,73+i,1,audio)
# Signed, linear transport. At 3456 RPM, 4.608 V * depth / 5 * 2 = 1x.
deck = add(134,"NYSTHI","Simpliciter",106,2,22,"Shaft-driven drums",peach,
           {0:0,1:5/9.216,13:1},dict(m_autoplay_on_load=False,m_cycled=True,
           m_cv_can_be_negative=True,m_slices=1,m_curr_slice=1,slice_start=0,slice_end=196000))
wire(12,0,134,5,timing)
wire(2,5,134,24,cv)
# Individual jacks override the corresponding lanes in the VIS cable.
wire(134,5,81,11,cv)
params(85,{6:.5,7:.5})
for side in range(2):
    wire(138,side,85,6+side,cv)
role(85,"Chord + L/R sway",16)
role(81,"Drum position",24)
image=ms[81]['data']
image['name']="Iron Return"
needles=Path(__file__).with_name('afterglow.glsl').read_text('utf8')
image['imageCode']=image['imageCode'].replace(
    'float gap = iParam[k+6];','float gap = id==3 ? (1.2-.5)/4.5 : iParam[k+6];').replace(
    'float poles = floor(iParam[k+7]*64.0+.5);',
    'float poles = id==0 ? 2. : id==3 ? 8. : floor(iParam[k+7]*64.0+.5);').replace(
    'void mainImage(',needles+'\nvoid mainImage(').replace(
    '    c = wheel(c,local,.17,id,accent);',"""    c = wheel(c,local,.17,id,accent);
    if (id==3 && abs(local.x)<.212 && abs(local.y)<.18) {
        c = swayHand(c,local/.17,-1.,iParam[30],vec3(.21,.80,1.));
        c = swayHand(c,local/.17, 1.,iParam[31],vec3(1.,.34,.66));
    }""").replace(
    '    fragColor = vec4(c,1.);', """
    // P8 measures the drum loop, including coasting and backwards travel.
    float x = p.x/.60+.5;
    float cursor = iParam[7];
    if (x>=0. && x<=1. && abs(p.y+.322)<.009) {
        float gap = abs(fract(16.*x)-.5);
        float lane = disc(gap,.45,.025)*disc(abs(p.y+.322),.0035,.001);
        c += lane*mix(vec3(.16,.22,.24),jade,disc(abs(floor(16.*x)-floor(16.*cursor)),.1,.01));
        c += red*disc(abs(x-cursor),.003,.001);
    }
    fragColor = vec4(c,1.);""")
(output/'iron-return.glsl').write_text(image['imageCode'],'utf8')
add(135,"Fundamental","VCA",128,2,5,"Kit",peach,[.66,.66])
for i in range(2):
    wire(134,i,135,2+3*i,audio)
    wire(2,7,135,1+3*i,cv)
    wire(135,i,73+i,2,audio)
    ms[602]['data']['maps'][16+i].update(moduleId=135,paramId=i,rangeMax=1.)
params(602,{4:.66})
targets=[80,130,134,135,81,2,41,40,61,72]
add(621,"Stoermelder-P1","Goto",7,0,3,data=dict(panelTheme=-1,ignoreZoom=False,
    smoothTransition=True,triggerMode=0,centerModule=1,
    jumpPoints=[dict(moduleIds=[i],zoom=float(-.45 if i==130 else .2)) for i in targets]))
for variant in ['personal','portable']:
    target=output/variant
    target.mkdir(exist_ok=True)
    wav=target/'Iron Return.wav'
    write_loop(wav)
    if variant=='personal' and len(original_args)>3:
        wav=Path(original_args[3])/wav.name
    deck['data']['m_original_file_name']=str(wav.resolve())
    if variant=='portable':
        ms[15].pop('data',None)
    patch=dict(version="2.6.6",zoom=.5,gridOffset=[-5.,-4.],modules=modules,cables=cables)
    (target/'Iron Return.vcv').write_text(json.dumps(patch,indent=2,ensure_ascii=False)+'\n','utf8')
