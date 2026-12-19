import json, base64
cars = [('boxer', 'BOXER 73', 'Seventies rear-engined coupe'), ('origami', 'ORIGAMI', 'Folded-paper wedge supercar'),
        ('wangan', 'WANGAN GT', 'Nineties grand tourer'), ('touge', 'TOUGE', 'Eighties hatch coupe')]
Z = {'boxer': -1.65, 'origami': -0.55, 'wangan': 0.55, 'touge': 1.65}
solo = {'boxer': (0, 4.5), 'origami': (4.5, 8.5), 'wangan': (8.5, 12.0), 'touge': (12.0, 15.5)}
LINE = 15.5; END = 20.0
cast, tracks = [], []
for k, name, sub in cars:
    src = 'data:model/gltf-binary;base64,' + base64.b64encode(open(f'{k}.glb', 'rb').read()).decode()
    cast.append(dict(id=k, kit='glb', src=src, units='mm', up='z', scaleBy=10, center=True, at=[0, 0, Z[k]]))
    a, b = solo[k]
    keys = [dict(t=0, v=k == 'boxer')]
    if k != 'boxer': keys.append(dict(t=a, v=True))
    keys += [dict(t=b, v=False), dict(t=LINE, v=True)]
    tracks.append(dict(type='visible', target=k, keys=keys))
    tracks.append(dict(type='turntable', target=k, start=a, end=b, turns=0.16, ease='inOutSine'))
tracks.insert(0, dict(type='materialize', target='boxer', start=0.5, end=3.4, **{'from': 'sketch'}, edgeColor='#3fc8f2'))
prod = {
 'meta': dict(title='Pocket Garage: Retro Icons', studio='Neural Deep Net Studio', fps=30, duration=END, width=1920, height=1080, seed=73, version=1,
   brief='A 20 second product film for the four retro cars in Pocket Garage: Boxer 73, Origami, Wangan GT and Touge. Each car gets one shot that shows what makes it its era, then all four line up. The real print files from the CAD build, in the app colours.',
   dna=dict(principles=['The real CAD meshes, unchanged: what you see is what prints', 'One idea per shot, one car per shot', 'Calm bone studio, one cyan signal', 'Low camera, toy at hero scale'],
            anti=['No fake detail, badges or brand names', 'No fast cuts or flashes', 'No colour the app does not offer'])),
 'look': dict(toneMapping='neutral', exposure=0.88, bloom=dict(strength=0.16, radius=0.4, threshold=0.93), vignette=0.22, grain=0.015, grade=dict(contrast=1.04, saturation=1.02)),
 'world': dict(background='#eeebe4', environment='studio', envIntensity=0.7,
   sun=dict(az=35, el=55, intensity=1.9, color='#ffffff', shadow=dict(center=[0, 0.2, 0], size=5.0, mapSize=4096, radius=3, normalBias=0.02)),
   ambient=dict(sky='#ffffff', ground='#bdb7ad', intensity=0.45)),
 'camera': dict(primary='boxer'),
 'set': [dict(id='floor', kit='stage', radius=12, shadow=0.34)],
 'cast': cast,
 'lights': [dict(id='rim', type='spot', at=[-3.2, 2.6, -3.6], target=[0, 0.25, 0], color='#bfe6ff', intensity=70, angle=40, penumbra=0.6, distance=14)],
 'tracks': tracks,
 'shots': [
   dict(name='Sketch', start=0, end=4.5, preset='cad_isometric', target='boxer', framing=0.82, az=35),
   dict(name='Origami', start=4.5, end=8.5, motion='pull_out', angle='low_angle', lens='tight_hero', target='origami', framing=0.66, az=40, el=-8, pacing='smooth_cinematic'),
   dict(name='Wangan', start=8.5, end=12.0, preset='lateral_profile', target='wangan', framing=0.85, az=90, el=6),
   dict(name='Touge', start=12.0, end=15.5, motion='push_in', angle='high_angle', lens=50, target='touge', framing=0.78, az=-35, el=24),
   dict(name='Lineup', start=LINE, end=END, lens=40, pacing='smooth_cinematic', keys=[dict(pos=[4.4, 2.3, 3.3], look=[0, 0.15, 0]), dict(pos=[4.1, 1.35, 3.0], look=[-0.1, 0.16, -0.05])]),
 ],
 'titles': [
   dict(start=0.6, end=4.2, style='title', text='POCKET GARAGE', sub='RETRO ICONS', y=0.16, size=0.06, fadeOut=0.5, dots=True, color='#16181d', shadow=False),
   dict(start=1.2, end=4.3, style='lower', text='BOXER 73', sub='Seventies rear-engined coupe', size=0.034, color='#16181d', shadow=False),
   dict(start=5.0, end=8.3, style='lower', text='ORIGAMI', sub='Folded-paper wedge supercar', size=0.034, color='#16181d', shadow=False),
   dict(start=9.0, end=11.8, style='lower', text='WANGAN GT', sub='Nineties grand tourer', size=0.034, color='#16181d', shadow=False),
   dict(start=12.5, end=15.3, style='lower', text='TOUGE', sub='Eighties hatch coupe', size=0.034, color='#16181d', shadow=False),
   dict(start=16.4, end=END, style='end', text='RETRO ICONS', sub='4 SNAP-TOGETHER TOY CARS \u00b7 DESIGNED BY NEURAL DEEP NET', y=0.84, size=0.05, dots=True, color='#16181d', shadow=False),
 ],
 'fades': [dict(start=0, end=0.5, **{'from': 1}, to=0), dict(start=19.3, end=END, **{'from': 0}, to=1)],
 'sound': dict(master=0.8, reverb=dict(time=2.8, decay=2.2, mix=0.3), cues=[
   dict(type='drone', start=0, end=END, note=55, level=0.2),
   dict(type='pulse', start=4.5, end=15.5, bpm=96, note=110, level=0.16),
   dict(type='riser', start=2.8, end=4.5, level=0.24), dict(type='hit', t=4.5, level=0.45),
   dict(type='servo', t=8.5, duration=0.6, level=0.16), dict(type='servo', t=12.0, duration=0.6, **{'from': 340}, to=460, level=0.16),
   dict(type='riser', start=13.8, end=15.5, level=0.28), dict(type='braam', t=15.5, note=55, duration=3.2, level=0.4)]),
}
json.dump(prod, open('retro-icons.json', 'w'))
print('ok')
