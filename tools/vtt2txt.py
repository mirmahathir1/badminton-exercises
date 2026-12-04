import re,sys
for path in sys.argv[1:]:
    print("=====",path)
    txt=open(path,encoding='utf-8').read()
    blocks=re.split(r'\n\n+',txt)
    last=None
    for b in blocks:
        m=re.search(r'(\d+):(\d+):(\d+)\.\d+ -->',b)
        if not m: continue
        t=int(m[1])*3600+int(m[2])*60+int(m[3])
        lines=[re.sub(r'<[^>]+>','',l).strip() for l in b.split('\n')[1:] if '-->' not in l]
        s=' '.join(l for l in lines if l)
        if s and s!=last:
            print(f"{t//60}:{t%60:02d} {s}")
            last=s
