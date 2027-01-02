"""Generate four-part Afterform pad studies from the existing transport."""
import argparse
import json
from copy import deepcopy
from pathlib import Path

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('name', choices=['Ember', 'Opal'])
parser.add_argument('--ghosts', action='store_true', help='Add historical waves to Ember')
parser.add_argument('--soft', action='store_true', help="Limit the sixth harmonic in Ember's Smoke voice")
parser.add_argument('personal', type=Path, nargs='?')
args = parser.parse_args()
opal = args.name == 'Opal'
if args.ghosts:
    if opal:
        parser.error('--ghosts is an Ember variation')
    args.name = 'Ember Ghosts'
if args.soft:
    if opal:
        parser.error('--soft is an Ember variation')
    args.name += ' Soft'
patch = json.loads((here / 'Afterform - Molt Magnetic.vcv').read_bytes())
src = {m['id']: m for m in patch['modules']}
mods = {i: src[i] for i in [8200, 620, 621, 601, 1]}
patch.update(cables=[], zoom=-1.24, gridOffset=[-3.0, -.2])
red, yellow, green, blue = mods[8200]['data']['cableColors'][:4]
labels = mods[620]['data']['labels']
template = labels[0]
labels.clear()
tile = 'GHOST' if args.ghosts else args.name.upper()
if args.soft:
    tile = 'G SOFT' if args.ghosts else 'SOFT'
mods[601]['data']['tileNames'][8] = tile
score = mods[1]


def label(i, text, hp, cv=False):
    width = 8.0 + 5.76 * len(text)
    assert width < hp * 15
    labels.append(dict(template, moduleId=i, text=text, x=(hp*15-width)/2,
                       width=width, color='#ffe593' if cv else '#ffae88'))


def add(i, original, x, y, text, hp, values=None):
    m = mods[i] = deepcopy(src[original])
    m.update(id=i, pos=[x, y])
    if values is not None:
        items = values.items() if isinstance(values, dict) else enumerate(values)
        m['params'] = [dict(id=k, value=float(v)) for k, v in items]
    label(i, text, hp, original == 32)


def wire(a, p, b, q, color=red):
    assert not any(c['inputModuleId'] == b and c['inputId'] == q for c in patch['cables'])
    patch['cables'].append(dict(id=9000+len(patch['cables']), outputModuleId=a,
                                outputId=p, inputModuleId=b, inputId=q, color=color))


def lane(t, rate, gate, notes):
    cells = [(128+n) | (85 << 12) for n in notes]
    cells += [1]*(64-len(cells))
    for k, value in [(3, gate), (9, len(notes)), (10, rate)]:
        next(p for p in score['params'] if p['id'] == 16+28*t+k)['value'] = float(value)
        for scene in score['data']['scenes']:
            scene[164*t+k] = value
    score['data']['steps'][t][:64] = cells
    for scene in score['data']['scenes']:
        scene[164*t+36:164*t+100] = cells


label(1, args.name + '   /   four parts   /   72 BPM', 68, True)
next(p for p in score['params'] if p['id'] == 5)['value'] = 72.0
# Chromatic playback preserves the semitone voicings including ninths.
for k, value in [(6, 0), (7, 12)]:
    next(p for p in score['params'] if p['id'] == k)['value'] = float(value)
chords = [
    (-12, -5, 2, 7), (-15, -3, 0, 7), (-19, -3, 4, 7), (-17, -5, 2, 9),
    (-20, -1, 2, 7), (-15, -3, 4, 11), (-19, -3, 0, 7), (-17, -5, 2, 5)
] if opal else [
    (-22, -3, 4, 5), (-26, -3, 2, 5), (-19, -5, 0, 9), (-24, -5, 2, 4),
    (-27, -5, 0, 4), (-26, -3, 0, 5), (-29, -2, 2, 9), (-24, -5, 2, 5)
]
for t, notes in enumerate(zip(*chords)):
    lane(t, 8, [73, 83, 78, 71][t], notes)
    lane(t+4, [7, 4, 9, 5][t], [52, 48, 58, 64][t], [0]*8)

for i, name, tune in [(10, 'Cycle clock', -12), (9, 'Octave slip', .028),
                      (11, 'Third partial', 7.025), (12, 'Slow beating', -12.052)]:
    add(i, 9, 82+9*[10, 9, 11, 12].index(i), 0, name, 9, {2: tune})

for j, voice in enumerate([30, 31, 36, 37]):
    x, y = 66*(j % 2), 1+j//2
    env, motion, amp = 60+j, 50+j, 34+j//2
    model = ([1, 4, 5, 1] if opal else [2, 1, 1, 5])[j]
    name = (['Pearl', 'Halo', 'Prism', 'Air'] if opal else ['Hearth', 'Felt', 'Smoke', 'Glow'])[j]
    add(motion, 32, x, y, name+' colour', 9,
        [[.79, .76, .25, .79], [.86, .78, .42, .82], [.70, .72, .11, .77], [.88, .8, .26, .76]][j])
    add(env, 32, x+51, y, name+' swell', 9,
        [[.65, .76, .78, .675], [.72, .80, .81, .73], [.77, .77, .58, .70], [.74, .83, .67, .74]][j])
    reverse = j in (1, 3)
    values = {0: 1, 1: 1, 2: .82 if reverse else .04, 3: .13, 4: .88, 5: .09,
              6: .81, 7: .74, 8: 0, 9: .5 + [0, -.0011, .0013, -.0006][j],
              14: -.76 if reverse else .86, 15: .32 if opal else .20, 16: -.48,
              17: .22, 18: -.65, 19: -.68, 22: [.002, -.005, .006, -.004][j], 23: .39, 27: 1, 28: model}
    if opal and j in (1, 3):
        values[13] = .14
        wire(50+(j+2)%4, 0, voice, 10, green)
    if not opal and j == 2:
        values[1] = 2
        if args.soft:
            # Two cycles of the third partial put B at six times the played pitch.
            # Keep its motion without letting it take over from the fundamental.
            values.update({2: .015, 14: .18})
    if args.ghosts:
        # Keep Felt static as a reference. Use adjacent colour envelopes on the other parts.
        wet, age, half_life, drift = [
            (.31, .75, 1.6, .28), (.58, 1.23, 3.2, .56),
            (.55, 1.80, 4.1, .61), (.63, 2.45, 4.8, .70)
        ][j]
        values.update({29: wet, 30: (age-.05)/2.95, 31: half_life/6, 32: drift})
        if j != 1:
            for k, depth in enumerate([.24, .09 if j == 0 else -.12, .18, .22]):
                values[33+k] = depth
                wire(50+(j+k+1)%4, 0, voice, 21+k, green)
    add(voice, 30, x+9, y, name+'   /   '+['root', 'inner left', 'inner right', 'crown'][j], 42, values)
    wire(10, [0, 1, 0, 1][j], voice, 0)
    wire(10, 3, voice, 1)
    source, port = ([(9, 1), (11, 0), (12, 2), (11, 1)] if opal else
                    [(12, 1), (9, 2), (11, 0), (9, 1)])[j]
    wire(source, port, voice, 2)
    wire(10, 3, voice, 3)
    wire(1, j*4, voice, 7, yellow)
    wire(1, j*4+1, env, 4, blue)
    wire(1, j*4+17, motion, 4, blue)
    for jack in [11, 15, 16]:
        wire(motion, 0, voice, jack, green)
    wire(50+(j+3)%4, 0, voice, 19, green)
    for jack in [12, 13, 14, 20]:
        wire(50+(j+1)%4, 0, voice, jack, green)
    wire(env, 0, amp, 1+3*(j%2), green)
    wire(voice, 0, amp, 2+3*(j%2))
    for side in [40, 41]:
        wire(amp, j%2, side, j+1)

add(34, 34, 60, 1, 'Low pair', 5, [.72, .62])
add(35, 34, 60, 2, 'High pair', 5, [.61, .57])
add(40, 40, 118, 0, 'Left field', 9, [.72, .76, .92, .48, .7])
add(41, 40, 127, 0, 'Right field', 9, [.72, .76, .48, .92, .84])
add(25, 25, 136, 0, 'Silver room' if opal else 'Copper room', 26,
    [.12, .74, .69, .45] if opal else [.09, .67, .41, .4])
add(8, 8, 162, 0, 'L + R', 5)
for side in range(2):
    wire(40+side, 0, 25, 4+side)
    wire(25, side, 8, side)
mods[621]['data']['jumpPoints'] = [
    dict(moduleIds=[i] if i else [], zoom=-.35 if i in (601, 1) else -.12)
    for i in [601, 1, 10, 40, None, 30, 31, 36, 37, 25]]
patch['modules'] = list(mods.values())
dest = here / ('Afterform - '+args.name+'.vcv')
if args.personal:
    dest = args.personal.resolve()
    if here.parents[2] in dest.parents:
        raise ValueError('Personal patches belong outside the repository')
    dest.parent.mkdir(parents=True, exist_ok=True)
    mods[8]['data'] = dict(dcFilter=True, audio=dict(driver=6, deviceName='Line (Steinberg UR816C)',
                           sampleRate=48000.0, blockSize=256, inputOffset=0, outputOffset=0))
with dest.open('xb' if args.personal else 'wb') as f:
    f.write((json.dumps(patch, indent=2, ensure_ascii=False)+'\n').encode())
