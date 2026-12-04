"""Bounded diagnostic suite; preserve evidence even when any case fails."""
import argparse,json,os,re,subprocess,time
from pathlib import Path
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parents[1]
os.chdir(ROOT)
parser=argparse.ArgumentParser()
parser.add_argument('--out',default='gx_diagnostics')
parser.add_argument('--quick',action='store_true')
args=parser.parse_args();out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
story=json.loads(Path('cordova_413_414/story.json').read_text())
cases=[(name,{'mode':name}) for name in ('primitives','math','nested','duplicate','discard','baseline')]
cases += [('first_panel',{'mode':'fade','part':'panel'}),('first_equations',{'mode':'fade','part':'equations'}),('first_add',{'mode':'add'}),('first_full',{'mode':'fade'}),('first_preflight',{'mode':'fade','preflight':True}),('first_two',{'mode':'fade','beats':[[0,0],[0,1]]})]
if not args.quick:
    seen=set()
    for i,ch in enumerate(story):
        for j,b in enumerate(ch['beats']):
            key=(ch['visual'],b['focus'])
            if key not in seen:
                seen.add(key);cases.append((f'panel_{i+1:02}_{j+1:02}_{key[0]}',{'mode':'fade','beats':[[i,j]],'part':'panel'}))
    cases.append(('all_equations',{'mode':'fade','part':'equations','beats':[[i,j] for i,ch in enumerate(story) for j,b in enumerate(ch['beats'])]}))
    cases.append(('all_compositions_no_preflight',{'mode':'fade','beats':[[i,j] for i,ch in enumerate(story) for j,b in enumerate(ch['beats'])]}))
    cases.append(('all_compositions_preflight',{'mode':'fade','preflight':True,'beats':[[i,j] for i,ch in enumerate(story) for j,b in enumerate(ch['beats'])]}))
results=[];frames=[]
video=Path('qa/GXProbe.mp4')
for name,config in cases:
    if video.exists():video.unlink()
    log=out/(name+'.log');t=time.monotonic()
    env=dict(os.environ,GX_PROBE=json.dumps(config,ensure_ascii=False))
    cmd=['manimgx','render','qa/gx_probe_scene.py','GXProbe','-r','1280x720','--fps','15','--crf','23']
    code=None;problem=None
    with log.open('w') as f:
        try:
            code=subprocess.run(cmd,env=env,stdout=f,stderr=subprocess.STDOUT,timeout=100 if name.startswith('all_') else 45).returncode
        except subprocess.TimeoutExpired:problem='timeout'
    s=log.read_text(errors='replace')
    if code==0 and 'PROBE COMPLETE' in s and video.is_file() and video.stat().st_size>0:
        dest=out/(name+'.mp4');video.replace(dest)
        img=out/(name+'.jpg')
        ff=subprocess.run(['ffmpeg','-v','error','-y','-ss','0.3','-i',str(dest),'-frames:v','1',str(img)],capture_output=True,text=True)
        if ff.returncode or not img.is_file():problem='frame extraction failed'
        else:frames.append(img)
    elif not problem:problem='native render failed or missing completion evidence'
    errors=[x.strip() for x in s.splitlines() if re.search(r'RuntimeError|unknown shape|Traceback|ValueError|AssertionError|PROBE (START|BEAT|BUILT|SHOWN|PREFLIGHT)',x)]
    result={'name':name,'config':config,'status':'FAIL' if problem else 'PASS_NATIVE_RENDER','exit':code,'seconds':round(time.monotonic()-t,2),'problem':problem,'layout_counts':[int(n) for n in re.findall(r'layout:\s*(\d+)\s+problems?',s)],'tail':errors[-12:]}
    results.append(result)
    (out/'report.json').write_text(json.dumps({'scope':'native rendering only; layout and teaching QA separate','cases':results},ensure_ascii=False,indent=2))
    print(name,result['status'],result['seconds'],problem or '',flush=True)
    if problem:print('\n'.join(errors[-6:]),flush=True)
if frames:
    w,h=390,219;sheet=Image.new('RGB',(3*400,((len(frames)+2)//3)*250),'#101925');draw=ImageDraw.Draw(sheet)
    for i,p in enumerate(frames):
        x=(i%3)*400+5;y=(i//3)*250+5
        with Image.open(p) as im:sheet.paste(im.resize((w,h)),(x,y))
        draw.text((x,y+h+4),p.stem,fill='white')
    sheet.save(out/'contact.jpg',quality=90)
failed=[r['name'] for r in results if r['status']=='FAIL']
print('FAIL_NATIVE',failed,flush=True)
raise SystemExit(1 if failed else 0)
