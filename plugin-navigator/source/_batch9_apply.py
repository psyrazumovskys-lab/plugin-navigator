import json,sys
sys.path.insert(0,'/tmp/b9')
exec(open('/tmp/b9/data.py').read())
cur=json.load(open('user_list_curation.json')); pl=json.load(open('plain_language_guide.json'))
rem=json.load(open('../reports/auto_cards_remaining.json'))
AO_FIX=('BlackShow','BlackVibe','BritChannel','BritPre','Britpressor')
for name,g,T in OUT:
    cur['plugins'][name]={'guide':g}
    cl=[dict(name=c['name'],plain=c['role'],turn=c['hear'],start=c['start'],tooFar=c['tooFar']) for c in g['controls']]
    if name in AO_FIX: cl=cl[:4]
    pl['plugins'][name]={'what':T['what'],'why':T['why'],'hear':T['hear'],'diff':T['diff'],'sources':T['sources'],'controls':cl}
    if name in rem['cards']: rem['cards'].remove(name)
json.dump(cur,open('user_list_curation.json','w'),ensure_ascii=False,indent=2)
json.dump(pl,open('plain_language_guide.json','w'),ensure_ascii=False,indent=2)
json.dump(rem,open('../reports/auto_cards_remaining.json','w'),ensure_ascii=False,indent=2)
print('cards',len(OUT),'remaining',len(rem['cards']))
for name,g,T in OUT:
    cyr=sum(('а'<=ch.lower()<='я') or ch.lower()=='ё' for ch in T['what'])
    assert len(T['what'])>=80 and cyr>=35,(name,len(T['what']),cyr)
    assert len(g['workflow'])>=6 and len(g['quickStart'])>=2 and len(g['mistakes'])>=2,name
print('checks ok')
