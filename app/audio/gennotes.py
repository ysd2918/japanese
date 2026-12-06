import json,re,io,wave,base64,subprocess,numpy as np,pyopenjtalk,importlib.util,sys
J=r'[一-鿿々ぁ-ゖァ-ヺー〜]'
RX=re.compile('('+J+'+(?:[、！？。…]*'+J+'+)*[！？。…]?)(?:\\(([ぁ-ゖー]+)\\))?')
notes=json.load(open('notes.json'))
src=open('genhg.py').read().split('hg={}')[0]; exec(src.replace("m=json.load(open('items2.json'))",''))
def k2h(s): return ''.join(chr(ord(c)-0x60) if 'ァ'<=c<='ヶ' else c for c in s)
def reading(t):
    return k2h(''.join(n['read'] if n['read']!='、' else '、' for n in pyopenjtalk.run_frontend(t)))
segs={}
for n in notes:
    for m in RX.finditer(n):
        t,r=m.group(1),m.group(2) or ''
        if t in segs and not r: continue
        kanji=re.search(r'[一-鿿々]',t) is not None
        base=r if r else t
        if r and len(r)<len(t.replace('〜','')) and not kanji: base=t
        rd=r if r else (reading(t.replace('〜','')) if kanji else '')
        g=pyopenjtalk.g2p(norm(base),kana=True)
        segs[t]=[rd,hangul(g),norm(base)]
clips=json.load(open('clips.json'))
for t,(rd,h,b) in segs.items():
    if t in clips: continue
    x,sr=pyopenjtalk.tts(b.replace('ー','') if b.startswith('ー') else b)
    x=np.clip(x/max(1,np.abs(x).max())*0.9*32767,-32768,32767).astype(np.int16); pad=np.zeros(int(sr*0.08),dtype=np.int16); x=np.concatenate([pad,x,pad])
    bio=io.BytesIO(); w=wave.open(bio,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(x.tobytes()); w.close()
    clips[t]=base64.b64encode(subprocess.run(['ffmpeg','-loglevel','error','-f','wav','-i','-','-ar','24000','-ac','1','-b:a','32k','-f','mp3','-'],input=bio.getvalue(),capture_output=True).stdout).decode()
json.dump(clips,open('clips.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump({t:[v[0],v[1]] for t,v in segs.items()},open('ns.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(segs),'segments;',len(clips),'clips')
for t in list(segs)[:40]: print(t,segs[t][:2])
