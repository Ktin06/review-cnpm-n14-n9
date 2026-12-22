# Chạy: python doi-chieu-tu-khai.py <thư mục chứa 4 repo ViVuViet-*>
# Đếm hạng mục theo NGƯỜI TẠO ĐẦU TIÊN (có theo dõi đổi tên), chia mốc 15/12/2026.
import subprocess,sys,re,collections
root=sys.argv[1]; R=['backend','frontend-admin','frontend-driver','frontend-user']
def g(r,*a): return subprocess.run(['git','-C',f'{root}/ViVuViet-{r}','-c','core.quotepath=false',*a],capture_output=True,text=True,encoding='utf-8').stdout
N=lambda n:'Vu Hoang Duong' if n=='Vhd' else n
T=re.compile(r'(\.test\.tsx?|\.spec\.ts|Tests?\.java)$')
c=collections.defaultdict(collections.Counter); now=collections.Counter()
for r in R:
    first={}; cur=None
    for l in g(r,'log','--all','--no-merges','--reverse','--topo-order','-M50%','--name-status','--date=short','--pretty=format:C|%an|%ad').splitlines():
        if l.startswith('C|'): _,n,d=l.split('|'); cur=(N(n),d)
        elif l:
            s=l.split('\t')
            if s[0]=='A': first.setdefault(s[1],cur)
            elif s[0][0]=='R': first.setdefault(s[2],first.get(s[1],cur))
    live=set(g(r,'ls-files').splitlines())
    for p,(n,d) in first.items():
        if p not in live: continue
        v='V1' if d<='2026-12-15' else 'V2'
        if T.search(p): c[n]['test '+v]+=1
        if re.search(r'(^|/)page\.tsx$',p): c[n]['page '+v]+=1
        if p.endswith('.md'): c[n]['md '+v]+=1
    for p in live:
        if T.search(p):
            a=g(r,'log','-1','--diff-filter=A','--format=%an','--',p).strip(); now[N(a)]+=1
    if r=='backend':
        for p in live:
            if p.endswith('Controller.java'):
                a=None
                for l in g(r,'blame','--line-porcelain','HEAD','--',p).splitlines():
                    if l.startswith('author '): a=N(l[7:])
                    elif re.match(r'\t\s*@(Get|Post|Put|Patch|Delete)Mapping',l): c[a]['endpoint']+=1
            if '/db/migration/' in p:
                a=None
                for l in g(r,'blame','--line-porcelain','HEAD','--',p).splitlines():
                    if l.startswith('author '): a=N(l[7:])
                    elif re.match(r'\t\s*CREATE TABLE',l,re.I): c[a]['bang DB']+=1
K=['test V1','test V2','page V1','page V2','md V1','md V2','endpoint','bang DB']
print('thanh vien |',' | '.join(K),'| test theo nguoi add gan nhat')
for n in sorted(c): print(n,'|',' | '.join(str(c[n][k]) for k in K),'|',now[n])
print('tong |',' | '.join(str(sum(c[n][k] for n in c)) for k in K),'|',sum(now.values()))
