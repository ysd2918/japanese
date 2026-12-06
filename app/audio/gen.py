import json,re,subprocess,base64,io,wave,numpy as np,pyopenjtalk
items=json.load(open('items.json'))
def norm(t): return t.replace('〇〇','なになに').replace('〜','').replace('…','。').replace('3,980','3980')
def kata2hira(s): return ''.join(chr(ord(c)-0x60) if 'ァ'<=c<='ヶ' else c for c in s)
def strip(s): return re.sub(r'[^ぁ-ゖー]','',kata2hira(s))
out={};fixed=[]
for it in items:
    t=it['t'];src=norm(t)
    if it['r'] and len(t)>1:
        got=strip(pyopenjtalk.g2p(src,kana=True)); want=strip(pyopenjtalk.g2p(norm(it['r']),kana=True))
        if got.replace('ー','')!=want.replace('ー','') and want:
            fixed.append((t,got,want)); src=norm(it['r'])
    x,sr=pyopenjtalk.tts(src)
    x=np.clip(x/ max(1,np.abs(x).max())*0.9*32767,-32768,32767).astype(np.int16)
    pad=np.zeros(int(sr*0.08),dtype=np.int16); x=np.concatenate([pad,x,pad])
    b=io.BytesIO(); w=wave.open(b,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(x.tobytes()); w.close()
    mp3=subprocess.run(['ffmpeg','-loglevel','error','-f','wav','-i','-','-ar','24000','-ac','1','-b:a','32k','-f','mp3','-'],input=b.getvalue(),capture_output=True).stdout
    out[t]=base64.b64encode(mp3).decode()
json.dump(out,open('clips.json','w'),ensure_ascii=False,separators=(',',':'))
for f in fixed: print('reading used:',*f)
print(len(out),'clips', sum(len(v) for v in out.values())//1024,'KB')
