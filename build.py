import json
d=json.load(open('data.json',encoding='utf-8'))
t=open('template.html',encoding='utf-8').read()
open('index.html','w',encoding='utf-8').write(t.replace('__DATA__',json.dumps(d,ensure_ascii=False)))
print('built')
