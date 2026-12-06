import sys
from html.parser import HTMLParser
L=['zh','en','fr','es','ja','ko']
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.base=0; s.miss={l:0 for l in L}; s.examples={l:[] for l in L}
    def handle_starttag(s,t,a):
        d=dict(a)
        if 'data-zh' in d:
            s.base+=1
            for l in L:
                if l!='zh' and 'data-'+l not in d:
                    s.miss[l]+=1
                    if len(s.examples[l])<2: s.examples[l].append(t+':'+d.get('data-zh','')[:25])
for f in sys.argv[1:]:
    p=P(); p.feed(open(f,encoding='utf-8').read())
    print(f,'| elements with data-zh:',p.base,'| missing:',{k:v for k,v in p.miss.items() if v},'|',p.examples)
