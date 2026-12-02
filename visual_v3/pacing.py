"""Pedagogical timing policy shared by audio and native animation."""
INTRO=1.15
TRANSITION=1.10
STEP_HOLD=1.25
WRITE=.9
READ=.55
OUTRO=.8
MIN_HOLD=2.75

def minimum_slot(ch,k):
    beat=ch['beats'][k]
    kind=ch['kind']
    if k==0:
        visual=INTRO+STEP_HOLD+(2.6 if kind=='dynamic' else 0)
    elif kind=='deduction' and k==2:
        visual=6*(.65+.20)
    elif kind=='dynamic':
        visual=(2 if k==1 else 4)*(TRANSITION+STEP_HOLD)
    elif kind=='phi':
        visual=3*(TRANSITION+STEP_HOLD)
    else:
        visual=TRANSITION+STEP_HOLD
    return visual+.45+len(beat['eq'])*(WRITE+READ)+MIN_HOLD+OUTRO+.12
