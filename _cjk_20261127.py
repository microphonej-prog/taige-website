import re,sys,glob
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    h1=re.search(r'<h1[^>]*>(.*?)</h1>',s,re.S).group(1)
    t=re.search(r'<title[^>]*>(.*?)</title>',s,re.S).group(1)
    body=re.sub(r'<script.*?</script>|<style.*?</style>|<!--.*?-->',' ',s,flags=re.S)
    txt=' '.join(re.findall(r'>([^<>]+)<',body))
    cjk=re.findall(r'[\u4e00-\u9fff]+',txt)
    print(f,'| title:',t.strip()[:60],'| h1:',re.sub('<[^>]+>','',h1).strip()[:40],'| cjk blocks:',len(cjk), cjk[:6])
