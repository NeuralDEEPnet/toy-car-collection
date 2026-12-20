"""Pod: details on the 3DJ body shell. Fit values come from shared/garage.py."""
import math
import numpy as np
from garage import *  # noqa: F401,F403


def build():
    c = Car('pod', 94, 46, 5.4, [(28, 10), (-28, 10)])
    s = shell('pod')                                     # one body split at the waist, and cladding: pod-shell.3dj.js, built in 3DJ
    c.base, c.top, c.clad = s['base'], s['top'], s['cladding']
    c.engrave('glass', 'y', [[(26, 31.6), (17.4, 39.8), (-2, 39.8), (-2, 31.6)], [(-5, 31.6), (-5, 39.8), (-28, 39.8), (-35, 31.6)]])
    c.engrave('glass', 'x', [symq((16, 32.6), (13.5, 39.8))], 1)
    c.engrave('glass', 'x', [symq((15, 32.2), (14, 39.4))], -1)
    c.engrave('accent', 'x', [rect(-13, 13, 21.8, 23.6)], 1)                                 # light bar
    c.engrave('accent', 'x', [rect(-14, 14, 23.8, 25.6)], -1)
    c.engrave('accent', 'y', [rect(-13, 13, 25.6, 27.2)])                                    # waist line
    c.mount = (-6, 44)
    return c.build('hex')
