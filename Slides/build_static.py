import os
D=os.path.dirname(os.path.abspath(__file__)); p=os.path.join(D,'deck','veredact-pq-talk.html')
s=open(p,encoding='utf-8').read()
a='<section class="sl sa" data-steps="9">'
i=s.find(a); assert i>0
s=s[:i]+'<section class="sl sa still" data-steps="9">'+s[i+len(a):]
assert s.count('<section class="sl sa still"')==1 and 'Redacting a blockchain' in s[i:i+3000]
a='restore(i);cur=i;step=0;const N=+slides[i].dataset.steps;'
assert s.count(a)==1
s=s.replace(a,a+"if(slides[i].classList.contains('still')){const T=window.setTimeout;window.setTimeout=f=>{f();return 0};try{for(let k=1;k<=N;k++)reveal(i,k)}finally{window.setTimeout=T}step=N;return}",1)
css='.sl.still,.sl.still *{transition:none!important;animation:none!important}\n'
i=s.find('</style>'); s=s[:i]+css+s[i:]
s=s.replace('<title>VeRedact-PQ talk</title>','<title>VeRedact-PQ talk (no blockchain animation)</title>',1)
open(os.path.join(D,'deck','veredact-pq-talk-static.html'),'w',encoding='utf-8').write(s); print('ok')
