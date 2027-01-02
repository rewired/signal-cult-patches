"""Molt, a long-note variation of Skin and Bone. Reuse its transport and drum score."""
from pathlib import Path
import json
import argparse

here = Path(__file__).resolve().parent
patch = json.loads((here / 'Afterform - Skin and Bone.vcv').read_bytes())
mods = {m['id']: m for m in patch['modules']}
score = mods[1]
red, yellow, green, blue = mods[8200]['data']['cableColors'][:4]
labels = mods[620]['data']['labels']


def params(i, values):
    items = values.items() if isinstance(values, dict) else enumerate(values)
    mods[i]['params'] = [dict(id=k,value=float(v)) for k,v in items]


def label(i, text):
    item = next(l for l in labels if l['moduleId']==i)
    center = item['x'] + item['width']/2
    item.update(text=text, width=8.0+5.76*len(text))
    item['x'] = center - item['width']/2


def lane(t, rate, gate, notes):
    # Cell values are signed semitones from the root, biased by 128.
    cells = [1 if n is None else (128+n) | (v << 12) for n,v in notes]
    cells += [1]*(64-len(cells))
    for k,value in [(3,gate),(9,len(notes)),(10,rate)]:
        next(p for p in score['params'] if p['id']==16+28*t+k)['value'] = float(value)
        for scene in score['data']['scenes']:
            scene[164*t+k] = value
    score['data']['steps'][t][:64] = cells
    for scene in score['data']['scenes']:
        scene[164*t+36:164*t+100] = cells


lane(3,11,94,[(0,98),(0,60),(-5,91),(-2,48),(0,76),(3,92),(-5,67),(-2,83)])
lane(4,13,91,[(7,73),(7,85),(None,0),(3,82),(5,47),(0,95),(None,0),(10,59),
              (7,63),(12,93),(10,64),(7,78),(None,0),(5,63),(3,91),(-2,57)])
lane(5,20,37,[(0,v) for v in (9,78,38,92,16,63,31)])
lane(7,17,46,[(0,92),(None,0),(0,71),(None,0),(None,0)])
mods[601]['data']['tileNames'][8]='MOLT'
for i,name in [(9,'Slip saw'),(10,'Reference'),(30,'Skin   /   moving seam'),(31,'Bone   /   drum memory'),
               (32,'Bass hold'),(33,'Reed hold')]:
    label(i,name)
for i,x,role,shape in [(50,18,'Seam sweep',[.675,.64,.19,.56]),(51,83,'Ink swell',[.56,.69,.15,.44])]:
    mods[i] = dict(id=i,model='ADSR',plugin='Fundamental',version='2.6.4',pos=[x,1])
    patch['modules'].append(mods[i])
    labels.append(dict(next(l for l in labels if l['moduleId']==32),moduleId=i))
    label(i,role)
    params(i,shape)
mods[621]['data']['jumpPoints'][9]=dict(moduleIds=[50],zoom=-.12)
for i in [30,32,34,31,33,40,41,8]:
    mods[i]['pos'][0] += 9 if i in (30,32,34) else 18
params(9,{2:.105})
params(10,{2:-12})
params(30,{0:1,1:1,2:.08,3:.09,4:.92,5:.04,6:.86,7:.72,8:.08,9:0,
           13:.26,14:.77,15:.57,16:-.52,17:.31,18:-.74,19:-.66,27:1})
params(31,{0:1,1:1,2:.90,3:.26,4:.89,5:.11,6:.83,7:.38,8:.05,9:.25,
           13:.16,14:-.78,15:.57,16:-.73,17:.41,18:-.78,19:-.34,27:2})
params(32,[.035,.52,.79,.37])
params(33,[.18,.59,.65,.41])
params(34,[.68,.64])
params(25,[.28,.27,.54,1])
for i in [40,41]:
    params(i,[.72,.87,.8,.55 if i==40 else .65,.58])

# Keep the rest of the original rig. The source oscillators never receive note CV.
patch['cables']=[c for c in patch['cables'] if c['inputModuleId'] not in (30,31)]


def wire(a,p,b,q,color=red):
    assert not any(c['inputModuleId']==b and c['inputId']==q for c in patch['cables'])
    patch['cables'].append(dict(id=8000+len(patch['cables']),outputModuleId=a,outputId=p,
                                inputModuleId=b,inputId=q,color=color))


wire(10,0,30,0)
wire(10,3,30,1)
wire(9,2,30,2)
wire(10,3,30,3)
wire(21,0,30,6)
wire(24,0,31,0)
wire(1,21,31,1,blue)
wire(30,0,31,2)
wire(30,2,31,3,blue)
wire(1,5,31,6,blue)
wire(1,13,50,4,blue)
wire(1,29,51,4,blue)
wire(1,12,30,7,yellow)
wire(1,16,31,7,yellow)
for a,p,b,jacks in [
    (50,0,30,[10,11,15,16]),(51,0,30,[12,14]),(1,38,30,[13]),
    (51,0,31,[11,13,15]),(50,0,31,[10,16]),(1,38,31,[12,14])]:
    for jack in jacks:
        wire(a,p,b,jack,green)

patch.update(zoom=-1.52,gridOffset=[-3.0,-.18])
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--magnetic',action='store_true',help='Use Tape and Hybrid write models')
parser.add_argument('personal',nargs='?',type=Path)
args=parser.parse_args()
dest=here/'Afterform - Molt.vcv'
if args.magnetic:
    dest=here/'Afterform - Molt Magnetic.vcv'
    for mid,model in [(30,1),(31,5)]:
        mods[mid]['params'].append(dict(id=28,value=float(model)))
    label(30,'Skin   /   tape sweep')
    label(31,'Bone   /   hybrid ink')
if args.personal:
    dest=args.personal.resolve()
    if here.parents[2] in dest.parents:
        raise ValueError('Personal patches belong outside the repository')
    dest.parent.mkdir(parents=True,exist_ok=True)
    mods[8]['data']=dict(dcFilter=True,audio=dict(driver=6,deviceName='Line (Steinberg UR816C)',
        sampleRate=48000.0,blockSize=256,inputOffset=0,outputOffset=0))
with dest.open('xb' if args.personal else 'wb') as f:
    f.write((json.dumps(patch,indent=2,ensure_ascii=False)+'\n').encode())
