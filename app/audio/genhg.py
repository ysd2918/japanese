import json,re,pyopenjtalk
m=json.load(open('items2.json'))
def norm(t): return t.replace('〇〇','なになに').replace('〜','ー').replace('3,980','3980')
B=dict(zip('アイウエオカキクケコガギグゲゴサシスセソザジズゼゾタチツテトダヂヅデドナニヌネノハヒフヘホバビブベボパピプペポマミムメモヤユヨラリルレロワヲヴァィゥェォャュョ','아이우에오카키쿠케코가기구게고사시스세소자지즈제조타치츠테토다지즈데도나니누네노하히후헤호바비부베보파피푸페포마미무메모야유요라리루레로와오부아이우에오야유요'))
D={'キャ':'캬','キュ':'큐','キョ':'쿄','ギャ':'갸','ギュ':'규','ギョ':'교','シャ':'샤','シュ':'슈','ショ':'쇼','ジャ':'자','ジュ':'주','ジョ':'조','チャ':'차','チュ':'추','チョ':'초','ニャ':'냐','ニュ':'뉴','ニョ':'뇨','ヒャ':'햐','ヒュ':'휴','ヒョ':'효','ビャ':'뱌','ビュ':'뷰','ビョ':'뵤','ピャ':'퍄','ピュ':'퓨','ピョ':'표','ミャ':'먀','ミュ':'뮤','ミョ':'묘','リャ':'랴','リュ':'류','リョ':'료','ティ':'티','ディ':'디','トゥ':'투','ドゥ':'두','ファ':'화','フィ':'휘','フェ':'훼','フォ':'훠','ウィ':'위','ウェ':'웨','ウォ':'워','シェ':'셰','ジェ':'제','チェ':'체','ツァ':'차'}
P={'、':', ','。':'. ','！':'! ','？':'? ','…':'… '}
def addj(s,j):
    if not s or not '가'<=s[-1]<='힣': return None
    c=ord(s[-1])-0xAC00
    if c%28: return None
    return s[:-1]+chr(ord(s[-1])+j)
def hangul(k):
    out='';i=0
    while i<len(k):
        c=k[i];two=k[i:i+2]
        if two in D: out+=D[two];i+=2;continue
        if c=='ッ':
            r=addj(out,19);out=r if r else out;i+=1;continue
        if c=='ン':
            n=k[i+1:i+2];j=4
            r=addj(out,j);out=r if r else out+'응';i+=1;continue
        if c=='ー': out+='-';i+=1;continue
        out+=B.get(c,P.get(c,c));i+=1
    return out.strip()
def k2h(s): return ''.join(chr(ord(c)-0x60) if 'ァ'<=c<='ヶ' else c for c in s)
hg={}
for t,r in m.items():
    src=norm(t); g=pyopenjtalk.g2p(src,kana=True)
    if r:
        want=pyopenjtalk.g2p(norm(r),kana=True)
        if re.sub(r'[^ァ-ヶ]','',g)!=re.sub(r'[^ァ-ヶ]','',want).replace('ー','') and re.sub(r'[^ァ-ヶー]','',g)!=re.sub(r'[^ァ-ヶー]','',want): g=want
    hg[t]=hangul(g)
json.dump(hg,open('hg.json','w'),ensure_ascii=False,separators=(',',':'))
for t in ['おつかれ！今日、どうだった？','趣味は','歩いて|何分|くらい？'.replace('|',''),'うまっ！','いただき','ありがとう','新大久保','ワンチャンある','3,980円です。','先週、京都に行ってきた！','眠い〜','神すぎる','草','ちょっと待って','こんにちは']:
    if t in hg: print(t,'→',hg[t])
print(len(hg))
