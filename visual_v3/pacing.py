"""Pedagogical timing policy shared by audio and native animation."""
INTRO=1.15
TRANSITION=1.10
STEP_HOLD=1.25
WRITE=.9
READ=.55
OUTRO=.8
MIN_HOLD=2.75

def narration_lead(ch,k):
    # The new bisection state is visible before its associated explanation.
    return 2.0 if ch['kind']=='dynamic' else .45

def minimum_slot(ch,k):
    beat=ch['beats'][k]
    kind=ch['kind']
    if kind=='dynamic':
        visual=INTRO if k==0 else .35+TRANSITION+.45
        return visual+STEP_HOLD+MIN_HOLD+OUTRO+.12
    if k==0:
        visual=INTRO+STEP_HOLD
    elif kind=='deduction' and k==2:
        visual=6*(.65+.20)
    elif kind=='phi':
        visual=.45+.35+.75+STEP_HOLD
    else:
        visual=TRANSITION+STEP_HOLD
    return visual+.45+len(beat['eq'])*(WRITE+READ)+MIN_HOLD+OUTRO+.12
