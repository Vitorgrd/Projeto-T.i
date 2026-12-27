import sys,json,re
sys.path.insert(0,'../tts')
from lines import L
def caps(words):
    out=[];cur=[]
    for i,w in enumerate(words):
        cur.append(i)
        n=len(' '.join(words[k]['t'] for k in cur))
        nx=words[i+1]['t'] if i+1<len(words) else ''
        if not nx or (re.search(r'[.!?]$',w['t']) and not w['t'].endswith('...')) or re.search(r'[.,!?:]$',w['t']) and len(cur)>1 or len(cur)>=4 or n+len(nx)>22: out.append(cur);cur=[]
    r=[]
    for a,c in enumerate(out):
        ws=[words[k] for k in c]; ln=[len(x['t']) for x in ws]
        best=[list(range(len(ws)))]
        if sum(ln)+len(ln)-1>12 and len(ws)>1:
            j=min(range(1,len(ws)),key=lambda j:max(sum(ln[:j])+j,sum(ln[j:])+len(ws)-j)); best=[best[0][:j],best[0][j:]]
        r.append(dict(w=ws,lines=best,s=ws[0]['s']-.04,e=(words[out[a+1][0]]['s']-.04) if a+1<len(out) else ws[-1]['e']+.25))
    return r
def build(scenes,dur):
    c=[]
    for s in scenes:c+=caps(s['w'])
    json.dump(dict(sc=scenes,caps=c,dur=dur),open('tl.json','w'),ensure_ascii=False)
    return c
if __name__=='__main__':
    T=0;sc=[]
    for t,_ in L:
        ws=t.split();x=T+.15;w=[]
        for k in ws:
            d=.09+.062*len(k);w.append(dict(t=k,s=round(x,3),e=round(x+d,3)));x+=d+(.3 if k[-1] in '.!?:' else .12 if k[-1]==',' else 0)
        sc.append(dict(s=T,e=x,w=w));T=x
    build(sc,T);print(T)
