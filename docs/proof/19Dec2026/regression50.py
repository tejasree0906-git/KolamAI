import contextlib,io,sys,time,json,csv,hashlib,traceback
from pathlib import Path
import cv2,numpy as np
from streamlit.testing.v1 import AppTest
r=Path.cwd()
dest=Path(__file__).parent/'validation'
dest.mkdir(exist_ok=True)
labels=list(csv.DictReader(open('data/labels.csv')))
assert [x['filename'] for x in labels]==[f'k{i:02}.png' for i in range(1,26)]
def snapshot():
 return {str(p):hashlib.sha256(p.read_bytes()).hexdigest() for folder in ('app','src','data/real','.streamlit') for p in Path(folder).glob('*') if p.is_file()}
before=snapshot()
(dest/'snapshot.json').write_text(json.dumps(before,indent=2))
def clean():
 assert not a.exception and not a.error, [x.value for x in [*a.exception,*a.error]]
def click(label):
 b=next(b for b in a.button if label in b.label)
 assert not b.disabled,label
 b.click().run()
 clean()
def start():
 return AppTest.from_file(str(r/'app/app.py'),default_timeout=90).run()
a=start()
matches={}
with (dest/'results.csv').open('w',newline='') as f:
 writer=csv.writer(f)
 writer.writerow(['route','file','expected','found','strands','all_stages','matches_saved_trace','player','seconds_to_stages','status','error'])
 for route in ('Upload','Gallery'):
  for row in labels:
   name=row['filename']; k=name[:-4];raw=Path('data/real',name).read_bytes()
   record=[route,name,int(row['dots_expected']),'','','','','','']
   try:
    assert a.session_state['page']=='Upload'
    if route=='Upload':
     a.file_uploader[0].upload(name,raw,'image/png').run()
     clean()
     assert a.file_uploader[0].value.name==name
    else:
     click('Browse gallery')
     assert a.session_state['page']=='Gallery'
     assert len([b for b in a.button if b.key in [f'K{x:02}' for x in range(1,26)]])==25
     a.button(key=k.upper()).click().run()
     clean()
     assert a.session_state['sample']==k.upper() and a.file_uploader[0].value is None
    assert a.session_state['page']=='Upload'
    assert a.session_state['image_id']==hashlib.sha256(raw).hexdigest()
    assert 'output' not in a.session_state, 'stale output'
    t=time.perf_counter()
    with contextlib.redirect_stdout(io.StringIO()):click('Explore this kolam')
    record[8]=round(time.perf_counter()-t,3)
    assert a.session_state['page']=='Stages'
    out=a.session_state['output']
    record[3:5]=[out['dots'],out['strands']]
    trace=out['trace']
    ref=json.loads(Path('results',f'path_{k}.json').read_bytes())
    assert out['dots']==len(trace['dots'])==record[2]
    assert out['strands']==len(ref['strands'])>0
    for key in ('dots','width','height','crossings','strands'):
     assert trace[key]==ref[key],key
    record[6]='YES'
    assert a.radio(key='view_stage').value=='Dots'
    for stage in ['Original','Skeleton','Graph','Path']:
     a.radio(key='view_stage').set_value(stage).run()
     clean()
     assert a.radio(key='view_stage').value==stage
    pics=a.session_state['output']['stages']
    pixels={n:cv2.imdecode(np.frombuffer(b,np.uint8),1) for n,b in pics.items()}
    assert len(pixels)==5 and all(p.shape[:2]==(ref['height'],ref['width']) and p.min()!=p.max() for p in pixels.values())
    orig=cv2.imdecode(np.frombuffer(raw,np.uint8),1)
    assert np.array_equal(pixels['Original'],cv2.resize(orig,(ref['width'],ref['height'])))
    digest=hashlib.sha256(b''.join(pics.values())).hexdigest()
    if route=='Upload':matches[k]=digest
    else:assert digest==matches[k], 'stage mismatch'
    record[5]='YES'
    click('Start drawing')
    assert a.session_state['page']=='Animation' and len(a.get('iframe'))==1
    frame=a.get('iframe')[0].proto
    template=Path('app/player.html').read_text(encoding='utf-8-sig')
    geometry={key:trace[key] for key in ('width','height','dots','strands')}
    payload=template.replace('__DATA__',json.dumps(geometry))
    assert payload.encode() in frame.SerializeToString(),str([v.name for v,_ in frame.ListFields()])
    (dest/(route+k+'.html')).write_text(payload,encoding='utf8')
    record[7]='YES'
    click('Choose another design')
    writer.writerow(record+['PASS',''])
    print(route,k,'PASS',record[8],flush=True)
   except Exception as e:
    msg=traceback.format_exc(limit=2)
    print(msg,flush=True)
    writer.writerow(record+['FAIL',msg])
    a=start()
   f.flush()
assert snapshot()==before
print('Source snapshot unchanged')
