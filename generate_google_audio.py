import json,re,pathlib,time
from gtts import gTTS
s=pathlib.Path('index.html').read_text(encoding='utf-8')
def read(name):
 return json.loads(re.search(r'const '+name+r'=(\[.*?\]);',s,re.S).group(1))
def split(paragraphs):
 return [dict(text=m.group(),para=i) for i,p in enumerate(paragraphs) for m in re.finditer(r'[^。！？]+[。！？]+[”]?|[^。！？]+$',p)]
def save(t,path):
 p=pathlib.Path(path)
 p.parent.mkdir(parents=True,exist_ok=True)
 if p.exists() and p.stat().st_size>100:return
 for attempt in range(5):
  try:
   tmp=p.with_suffix('.tmp')
   gTTS(t,lang='zh-CN').save(str(tmp))
   if tmp.stat().st_size<=100:raise ValueError('Empty audio')
   tmp.replace(p)
   print(path,flush=True)
   return
  except Exception:
   if attempt==4:raise
   time.sleep(5*(attempt+1))
for unit,items in enumerate([read('EMBEDDED'),split(read('paragraphs2')),split(read('paragraphs3')),split(read('paragraphs4')),split(read('paragraphs5')),split(read('paragraphs6')),split(read('paragraphs7')),split(read('paragraphs8')),split(read('paragraphs9')),split(read('paragraphs10')),split(read('paragraphs11')),split(read('paragraphs12'))],1):
 for i,item in enumerate(items):
  save(item['text'],f'google-audio/{unit}/{i}.mp3')
  for c in sorted(set(item['text'])):
   if '\u3400'<=c<='\u9fff':save(c,f'google-audio/char/{ord(c)}.mp3')
