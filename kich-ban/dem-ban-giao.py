# Chạy: python dem-ban-giao.py <thư mục chứa 4 repo ViVuViet-*>
# Tìm file bị xóa rồi được thêm lại cùng đường dẫn từ 16/12/2026, so nội dung bằng blob hash.
import subprocess,collections,sys,importlib.util
root=sys.argv[1]
repos=['backend','frontend-admin','frontend-driver','frontend-user']
def g(r,*a): return subprocess.run(['git','-C',f'{root}/ViVuViet-{r}','-c','core.quotepath=false',*a],capture_output=True,text=True,encoding='utf-8').stdout
allpairs=[];hand={}
for r in repos:
    cur=None;D=collections.defaultdict(list);A=[]
    for l in g(r,'log','--all','--no-merges','--no-renames','--raw','--abbrev=40','--reverse','--date=iso-strict','--since=2026-12-16','--pretty=format:C|%h|%an|%ad|%s').splitlines():
        if l.startswith('C|'): _,h,n,d,s=l.split('|',4);cur=(h,n if n!='Vhd' else 'Vu Hoang Duong',d,s)
        elif l.startswith(':'):
            m,p=l.split('\t',1);_,_,o,nw,st=m.split()
            if st=='D': D[p].append((cur,o))
            if st=='A': A.append((cur,nw,p))
    used=set()
    for c,b,p in A:
        for i,(dc,o) in enumerate(D.get(p,[])):
            if (p,i) in used: continue
            used.add((p,i)); 
            n=g(r,'cat-file','-p',b).count('\n')
            allpairs.append((r,p,dc,c,o==b,n)); break
print('cap xoa+them cung duong dan:',len(allpairs),'giong het:',sum(x[4] for x in allpairs),'khac tac gia:',sum(x[2][1]!=x[3][1] for x in allpairs),'dong:',sum(x[5] for x in allpairs))
print('so file khac nhau (khac tac gia):',len({(r,p) for r,p,d,c,s,n in allpairs if d[1]!=c[1]}))
k=collections.Counter();L=collections.Counter();I=collections.Counter()
for r,p,d,c,same,n in allpairs:
    q=(r,d[1],c[1]);k[q]+=1;L[q]+=n;I[q]+=same
for q in sorted(k): print(q,k[q],'giong',I[q],'dong',L[q])
give=collections.Counter();get=collections.Counter()
for r,p,d,c,same,n in allpairs:
    if d[1]!=c[1]: give[d[1]]+=n;get[c[1]]+=n
print('giao',dict(give));print('nhan',dict(get))
cs={}
for r,p,d,c,same,n in allpairs:
    for x in(d,c): cs[(r,x[0])]=x
print(len(cs),'commit')
for (r,h),x in sorted(cs.items(),key=lambda t:t[1][2]): print(r,h,x[1],x[2],x[3])
print('KHAC NOI DUNG',[(r,p) for r,p,d,c,s,n in allpairs if not s][:20])
