import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'.agents/skills/pixel-apk/scripts'))
from bar_timing import matches_clock
from film_polish import exact_stalls, overlap

assert matches_clock(32,32,64)
assert not matches_clock(32,32,32)
assert not matches_clock(32,32,80)
assert not matches_clock(32,48,64)
assert not matches_clock(32,None,64)
assert exact_stalls(list('aabcdde'),list(range(7)),[(4,5)]) == []
assert exact_stalls(list('aabcdde'),list(range(7)),[]) == [5]
a=np.zeros((6,12),bool);a[2:4,4:6]=True
assert overlap(a,a,0,4,.5,.5)==0
assert overlap(a,a,0,1,.5,.5)==2
assert overlap(a,a,0,0,.2,1)==0
assert overlap(a,a,0,0,1,.201)==4
print('Clock-relative timing, exact holds, clipped glyph ink and both 0.2-opacity boundaries passed.')
