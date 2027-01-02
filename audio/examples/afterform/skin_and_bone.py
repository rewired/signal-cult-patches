"""Generate Skin & Bone with original Drift patterns and two linked Afterform voices."""
from pathlib import Path
import copy
import json
import sys

here = Path(__file__).resolve().parent
template = json.loads((here.parent / 'drums/Drum Voices - Nine Lives.vcv').read_bytes())
base = {m['id']: m for m in template['modules']}
patch = dict(version='2.6.6', zoom=-1.42, gridOffset=[-3.0, -.10], modules=[], cables=[])
red, yellow, green, blue = base[8200]['data']['cableColors'][:4]
peach, gold = '#ffae88', '#ffe593'
labels = []


def add(i, x, y, hp, role='', model='', params=None, color=peach):
    if model:
        sc = model in ('Afterform', 'Tension', 'DVKick', 'DVSnare', 'DVHats')
        m = dict(id=i, plugin='SignalCult' if sc else 'Fundamental',
                 version='2.4.0' if sc else '2.6.4', model=model)
    else:
        m = copy.deepcopy(base[i])
    m['pos'] = [x, y]
    if params is not None:
        items = params.items() if isinstance(params, dict) else enumerate(params)
        m['params'] = [dict(id=k, value=float(v)) for k, v in items]
    patch['modules'].append(m)
    if role:
        size = 8.0 if hp <= 6 else 9.0
        width = 8.0 + .64 * size * len(role)
        left = (15 * hp - width) / 2
        assert left >= 8
        labels.append(dict(moduleId=i, text=role, x=left, y=1.0, width=width, size=size,
                           angle=0.0, skew=0.0, opacity=1.0, font=0, color=color, fontColor='#121216'))
    return m


def wire(a, p, b, q, color=red):
    assert not any(c['inputModuleId'] == b and c['inputId'] == q for c in patch['cables'])
    patch['cables'].append(dict(id=5000+len(patch['cables']), outputModuleId=a, outputId=p,
                                inputModuleId=b, inputId=q, color=color))


add(8200, 0, 0, 3)
add(620, 4, 0, 3)['data']['labels'] = labels
add(621, 7, 0, 3)['data']['jumpPoints'] = [
    dict(moduleIds=[i] if i else [], zoom=-.35 if i in (601, 1) else -.12)
    for i in [601, 1, 21, 24, 0, 30, 31, 25, 40, 0]]
add(601, 10, 0, 4)['data']['tileNames'][8] = 'SKIN'
score = add(1, 14, 0, 68, 'Broken pulse   /   116 BPM', color=gold)
# Trigger positions in sixteenths. The last bar leaves space for a high pickup.
patterns = [
    {s: (0, v) for s,v in [(0,100),(6,84),(10,93),(15,48),(16,100),(19,57),(22,83),(26,88),
                            (32,100),(38,94),(41,47),(43,81),(48,99),(54,84),(58,93)]},
    {s: (0, v) for s,v in [(4,89),(11,24),(12,98),(20,88),(23,33),(28,96),(31,28),
                            (36,93),(42,28),(44,98),(52,93),(55,32),(59,48),(60,100),(62,52)]},
    {s: (0, [35,18,77,29,39,25,61,23][s%8]) for s in range(64)
     if s%8 in (0,2,5,6) or s in (7,11,19,27,31,35,47,51,57,61,63)},
    {s: (n,v) for s,n,v in [(0,0,96),(3,12,51),(6,0,84),(9,3,68),(10,0,93),(14,-2,75),
        (16,-5,96),(19,7,48),(22,-5,84),(25,-2,66),(27,0,97),(30,3,53),
        (32,0,99),(35,12,47),(38,0,88),(41,7,74),(43,5,83),(46,3,51),
        (48,-2,96),(51,10,57),(54,-2,88),(57,-5,78),(58,-2,84),(63,-2,44)]},
    {s: (n,v) for s,n,v in [(4,15,74),(7,19,59),(12,14,92),(18,12,45),(20,19,85),(23,22,40),
        (28,15,96),(31,14,47),(36,15,86),(39,19,58),(42,26,43),(44,24,94),(47,22,45),
        (52,17,84),(55,14,62),(59,10,43),(60,14,90),(62,17,68),(63,19,57)]},
    {i:(0,v) for i,v in enumerate([8,34,13,71,22,96,47])},
    {i:(0,74) for i in [14,26,46,50,62]},
    {i:(0,80) for i in [11,27,39,58,61]},
]
lanes = []
for t, pattern in enumerate(patterns):
    lane = score['data']['scenes'][0][:36] + [1]*64 + [0]*64
    lane[9] = 7 if t == 5 else 64
    lane[3] = [18,18,14,73,43,30,30,60][t]
    lane[28] = [0,2,10,5,7,0,9,0][t]
    for step, (semitones, velocity) in pattern.items():
        repeats = 2 if t == 2 and step in (27,47,61) else 0
        lane[36+step] = (126+semitones) | (velocity << 12) | (repeats << 8)
    lanes.append(lane)
params = {p['id']:p['value'] for p in score['params']}
params.update({0:0, 2:0, 5:116})
for t, lane in enumerate(lanes):
    params.update({16+28*t+k:x for k,x in enumerate(lane[:28])})
    params.update({243+8*t+k:x for k,x in enumerate(lane[28:36])})
score['params'] = [dict(id=k, value=float(v)) for k,v in sorted(params.items())]
scene = sum(lanes, []) + [116,2,3,0,0,0,1193,1,0,0]
score['data'] = dict(steps=[l[36:]+[-1]*8 for l in lanes], scenes=[scene]*8)

for t,(model,role,controls) in enumerate([
    ('DVKick','Deep knock',[1,.38,.43,.32,.5,.84]),
    ('DVSnare','Wire crack',[2,.53,.31,.52,.68,.67]),
    ('DVHats','Dry ticks',[0,.48,.31,.56,.47,.86])]):
    add(20+t,82+t*12,0,12,role,model,controls)
    wire(1,4*t+1,20+t,6,blue)
    wire(1,33+t,20+t,7,green)
    wire(20+t,0,24,t+1)
wire(1,25,22,8,blue)
add(24,118,0,9,'Break bus','VCMixer',[.78,.93,.84,.91,0])
add(25,127,0,26,'Steel chamber','Tension',[.27,.20,.63,1])
wire(21,0,25,4)
wire(34,1,25,5)

add(9,0,1,9,'Saw tooth','VCO',{2:0})
add(10,9,1,9,'Low sine','VCO',{2:-12})
add(30,18,1,42,'Skin   /   struck bass','Afterform',
    {0:1,1:2,2:.08,3:.22,4:.86,5:.11,6:.75,7:.33,8:.96,9:.0,14:.72,15:.38,18:-.37,27:1})
add(32,60,1,9,'Bass decay','ADSR',[.018,.39,.39,.32],gold)
add(34,69,1,5,'Pair','VCA',[.84,.77])
add(31,74,1,42,'Bone   /   glass reply','Afterform',
    {0:3,1:1,2:.23,3:.11,4:.94,5:.065,6:.86,7:.22,8:.91,9:.5,14:.74,19:.47,27:2})
add(33,116,1,9,'Glass tail','ADSR',[.02,.47,.18,.45],gold)
for src,p,q in [(9,2,0),(9,3,1),(10,0,2),(10,3,3)]:
    wire(src,p,30,q)
wire(21,0,30,6)
wire(10,0,31,0)
wire(10,3,31,1)
wire(30,0,31,2)
wire(30,2,31,3,blue)
wire(1,5,31,6,blue)
wire(1,29,31,5,blue)
wire(1,38,30,11,green)
wire(1,36,30,12,green)
wire(32,0,30,15,green)
wire(33,0,31,11,green)
wire(1,38,31,16,green)
for t in range(2):
    wire(1,12+t*4,30+t,7,yellow)
    wire(1,13+t*4,32+t,4,blue)
    wire(32+t,0,34,1+t*3,green)
    wire(30+t,0,34,2+t*3)
for side in range(2):
    add(40+side,125+9*side,1,9,['Left sum','Right sum'][side],'VCMixer',
        [.71,.94,.82,[.50,.65][side],.59])
    for ch,(src,port) in enumerate([(24,0),(34,0),(34,1),(25,side)]):
        wire(src,port,40+side,ch+1)
    wire(40+side,0,8,side)
out = add(8,143,1,5,'L + R')
out.pop('data',None)
out['params'] = [dict(id=0,value=.65)]
dest = here/'Afterform - Skin and Bone.vcv'
if len(sys.argv)>1:
    dest = Path(sys.argv[1]).resolve()
    assert here.parents[2] not in dest.parents
    dest.parent.mkdir(parents=True,exist_ok=True)
    out['data']=dict(dcFilter=True,audio=dict(driver=6,deviceName='Line (Steinberg UR816C)',
        sampleRate=48000.0,blockSize=256,inputOffset=0,outputOffset=0))
with dest.open('xb' if len(sys.argv)>1 else 'wb') as f:
    f.write((json.dumps(patch,indent=2,ensure_ascii=False)+'\n').encode())
