import re,sys
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.titles=[]; s.descs=[]
    def handle_starttag(s,t,a):
        d=dict(a)
        if t=='title': s.titles.append(d)
        if t=='meta' and d.get('name')=='description': s.descs.append(d)
for f in sys.argv[1:]:
    p=P(); p.feed(open(f,encoding='utf-8').read())
    t=p.titles[0]; d=p.descs[0]
    print(f)
    for l in ['zh','en','fr','es','ja','ko']:
        print(' ',l,'title',len(t.get('data-'+l,'')),'desc',len(d.get('data-'+l,'')))
    print('  content(zh) len',len(d.get('content','')))
