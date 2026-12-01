"""Example 3D shot: a gold coin flips up, lands, and a row of loss tiles stands behind it. 4 seconds."""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blender_kit as k

k.new_scene(seconds=4)

# the coin: thin bevelled gold cylinder with a raised "50%" on its face
coin = k.cylinder('coin', r=1.1, h=.16, mat=k.metal(k.GOLD, rough=.2), bevel=.035)
face = k.text('face', '50%', size=.7, loc=(0, 0, .09), mat=k.metal((1.0, 0.75, 0.25), rough=.35), depth=.02, rot=(0, 0, 0))
face.parent = coin

TAU = math.pi * 2
k.key(coin, 1, loc=(0, 0, .08), rot=(0, 0, 0))
k.key(coin, 8, loc=(0, 0, .08), rot=(0, 0, 0))
k.key(coin, 38, loc=(0, 0, 4.2), rot=(TAU * 2.5, 0, .6))      # top of the flip
k.key(coin, 66, loc=(0, 0, .08), rot=(TAU * 5, 0, 1.2))       # lands face up
k.key(coin, 72, loc=(0, 0, .32), rot=(TAU * 5 + .18, 0, 1.2))  # small bounce
k.key(coin, 80, loc=(0, 0, .08), rot=(TAU * 5, 0, 1.2))

# five red loss tiles standing in an arc behind, rising one by one
for i in range(5):
    a = (i - 2) * .30
    x, y = math.sin(a) * 3.4, 3.0 + (1 - math.cos(a)) * 2
    t = k.box('loss%d' % i, size=(.82, .2, 1.3), loc=(x, y, -1), mat=k.glow((0.9, 0.03, 0.09), 1.1), bevel=.05)
    t.rotation_euler = (0, 0, -a)
    k.key(t, 44 + i * 5, loc=(x, y, -1))
    k.key(t, 56 + i * 5, loc=(x, y, .72))

# camera: low and close, rises with the flip, settles above the landed coin
k.look((0, -7.5, 1.4), (0, 0, .8), frame=1)
k.look((1.0, -9.0, 3.0), (0, 0, 2.4), frame=38)
k.look((0, -8.0, 4.2), (0, .9, .5), frame=84)
k.look((0, -7.6, 4.0), (0, .9, .5), frame=120)
k.focus(coin, fstop=2.8)

k.render(__file__)
