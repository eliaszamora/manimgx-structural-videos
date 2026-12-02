"""Validate chapter coverage and timing budget before ManimGX render."""
import json
from pathlib import Path
ROOT=Path(__file__).parent
story=json.loads((ROOT/'story.json').read_text())
boards=json.loads((ROOT/'derivations.json').read_text())
assert set(boards)=={c[0] for c in story}
for ident, heading, kind, beats in story:
    assert len(boards[ident])==len(beats),ident
    old=[]
    for k,page in enumerate(boards[ident]):
        assert isinstance(page,list) and len(page)<=5,(ident,k)
        assert all(isinstance(row,str) and row.strip() for row in page),(ident,k)
        assert len(set(page))==len(page),(ident,k)
        keep=0
        while keep<min(len(old),len(page)) and old[keep]==page[keep]:keep+=1
        spent=(1.35 if k==0 else .85)+(.25 if len(old)>keep else 0)+.4*(len(page)-keep)+.2+(.55 if k==len(beats)-1 else 0)
        assert spent<=5,(ident,k,spent)
        old=page
print(f'Validated {len(story)} chapters, {sum(len(c[3]) for c in story)} beats; all within minimum 5 s clock')
