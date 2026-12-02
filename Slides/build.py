import re, json, base64, sys, os
D = os.path.dirname(os.path.abspath(__file__))
deck = os.path.join(D, 'deck')
s = open(os.path.join(deck, 'clean.html'), encoding='utf-8').read()

# 1) icons into IMG
boxes = json.load(open(os.path.join(deck, 'icons', 'boxes.json')))
ent = ''.join('"ic_%s":"data:image/png;base64,%s",' % (k, base64.b64encode(open(os.path.join(deck, 'icons', k + '.png'), 'rb').read()).decode()) for k in boxes)
assert s.count('const IMG={') == 1
s = s.replace('const IMG={', 'const IMG={' + ent, 1)

# 2) phase slides: swap PNG + ring boxes for the vector model
secs = list(re.finditer(r'<section class="sl ss pg" data-steps="0">', s))
out, last, n_ph = [], 0, 0
for m in secs:
    end = s.find('</section>', m.end())
    body = s[m.start():end]
    k = re.search(r'PHASE (\d) OF 6', body)
    if k:
        ph = k.group(1)
        nb = re.sub(r'<div class="sm"><img class="base" data-img="system_model">.*?</div>\s*(?=<div class="steps">)',
                    '<div class="sm smv" data-ph="%s"></div>\n ' % ph, body, count=1, flags=re.S)
        assert nb != body, ph
        nb = nb.replace('<section class="sl ss pg"', '<section class="sl ss pg ph"', 1)
        n_ph += 1
    elif 'SYSTEM MODEL' in body:
        nb = body.replace('<div class="sm" style="width:1000px;height:563px"><img data-img="system_model" style="width:1000px;height:563px"></div>',
                          '<div class="sm" data-ph="0" style="width:1000px;height:563px"></div>')
        assert nb != body
    else:
        nb = body
    out.append(s[last:m.start()]); out.append(nb); last = end
out.append(s[last:]); s = ''.join(out)
assert n_ph == 6, n_ph
assert 'class="ring"' not in s

# 3) CSS: serif font for the model, no frame on phase panels, no motion on phase slides
css = '''
@font-face{font-family:"Noto Serif";font-weight:700;src:url(https://cdn.jsdelivr.net/fontsource/fonts/noto-serif@latest/latin-700-normal.woff2) format("woff2")}
.ss .sm.smv{width:900px;height:520px;padding:14px;box-sizing:border-box;background:#fff;border:1px solid rgba(255,255,255,.9);border-radius:22px;
 box-shadow:0 12px 34px rgba(15,23,42,.09),0 1px 0 rgba(255,255,255,.9) inset,0 0 0 1px rgba(11,15,25,.05);overflow:hidden}
.ss .sm.smv svg{border-radius:10px;overflow:hidden}
.sm .smg{filter:grayscale(1) contrast(.3) brightness(1.6)}
.sm .smh{filter:saturate(1.5)}
/* phase slides: header never fades; each phase opens on the whole model, then one continuous zoom-in,
   the other parts settle to grey and the phase's parts grow forward */
#stage.instant .sl{transition:none!important}
.sl.ph:not(.on){opacity:.001!important}
.sm .cam,.sm .cam2{transform-origin:0 0;transition:transform 1.3s cubic-bezier(.33,0,.2,1)}
.sm g[data-k]{transition:filter .9s cubic-bezier(.33,0,.2,1)}
.sm .smp{transform-origin:var(--o);transition:transform 1s cubic-bezier(.34,1.35,.64,1) .45s}
.sm .pk{visibility:hidden}
.sm.pkon .pk{visibility:visible}
.sm.nt .cam,.sm.nt .cam2,.sm.nt g[data-k],.sm.nt .smp{transition:none!important}
'''
i = s.find('</style>'); s = s[:i] + css + s[i:]

# 4) JS: model renderer + no-motion path for phase slides
sm = open(os.path.join(D, 'sm.js'), encoding='utf-8').read().replace('__ICONBOXES__', json.dumps(boxes))
anchor = "addEventListener('resize',fit2);"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + '\n' + sm, 1)

old = "go=function(i){_go(i);const sec=slides[i];if(!sec)return;slides.forEach(s=>s.classList.remove('go','fx'));"
assert s.count(old) == 1
new = ("go=function(i){const isPh=k=>!!(slides[k]&&slides[k].classList.contains('ph'));"
       "const phOf=k=>+slides[k].querySelector('.sm[data-ph]').dataset.ph;const from=1;"
       "document.getElementById('stage').classList.toggle('instant',isPh(i)||isPh(cur));"
       "_go(i);const sec=slides[i];if(!sec)return;slides.forEach(s=>s.classList.remove('go','fx'));"
       "if(isPh(i)){const sm=sec.querySelector('.sm.smv'),ph=phOf(i),tok=sec._t=Math.random();"
       "sm.classList.remove('pkon');sm.classList.add('nt');SM.state(sm,from);sm.offsetWidth;sm.classList.remove('nt');"
       
       "SM.state(sm,ph);sec.classList.add('go');"
       "setTimeout(()=>{if(sec._t===tok)sm.classList.add('pkon')},2100);"
       "document.getElementById('bar').style.width=((i+1)/slides.length*100)+'%';return}")
s = s.replace(old, new, 1)
for a,b in [("function restore(i){slides[i].innerHTML=SNAP[i]}","function restore(i){if(slides[i].classList.contains('ph'))return;slides[i].innerHTML=SNAP[i]}"),
             (".forEach(d=>d.classList.add('shine'))",".forEach(d=>0)")]:
    assert s.count(a)==1,a; s=s.replace(a,b)

# 5) click-only stepping + page 11 (CORA) regroups in place
for a,b,n in [
 ("if(N>0)timer=setInterval(()=>{step++;reveal(i,step);if(step>=N)clearInterval(timer)},1100)}","}",1),
 ("if(step<N){clearInterval(timer);while(step<N){step++;reveal(cur,step)}}",
  "if(step<N){const has=k=>$$(`.st[data-s=\"${k}\"]`,slides[cur]).length||(ACT[cur]&&ACT[cur][k]);step++;while(step<N&&!has(step))step++;reveal(cur,step)}",1),
 ("if(m){go(+m[1]);if(+slides[+m[1]].dataset.steps)setTimeout(()=>next(),50)}","if(m)go(+m[1])",1),
 ('<div class="lab" style="position:absolute;left:24px;top:22px">VALIDATED QUEUE</div>',
  '<div class="lab" id="cqL" style="position:absolute;left:24px;top:22px;transition:opacity .4s">VALIDATED QUEUE</div>',1),
 ('style="position:absolute;left:500px;top:22px">CORA','style="position:absolute;left:24px;top:22px">CORA',1),
 ('style="position:absolute;left:500px;top:70px;font-size:16px;font-weight:700">Batch b1','style="position:absolute;left:24px;top:70px;font-size:16px;font-weight:700">Batch b1',1),
 ('style="position:absolute;left:500px;top:200px;font-size:16px;font-weight:700">Batch b2','style="position:absolute;left:24px;top:200px;font-size:16px;font-weight:700">Batch b2',1),
 ("c.style.left=(500+k*112)+'px'","c.style.left=(24+k*285)+'px'",2),
 ("c.style.width='100px'","c.style.width='260px'",2),
 (r"c.innerHTML=c.innerHTML.replace(/ · b\d · pos \d/,'')",r"c.innerHTML=c.innerHTML.replace(/ · b\d/,'')",1),
 ("$('#tmax').style.left='500px';","$('#tmax').style.left='24px';$('#cqL').style.opacity=0;",1),
 ("3:()=>{},5:()=>{let n=6","5:()=>{let n=6",1)]:
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
css2 = """
/* click-only: a slide appears as a whole; nothing cascades in on its own */
.rv,.sl.go .rv{transition:opacity .3s ease!important;transform:none!important;filter:none!important}
.wipe,.sl.go .wipe{clip-path:none!important;transition:none!important}
.pop,.sl.go .pop{transform:none!important;transition:none!important}
"""
i = s.find('</style>'); s = s[:i] + css2 + s[i:]
s = s.replace('<title>VeRedact-PQ talk (animated)</title>', '<title>VeRedact-PQ talk</title>', 1)

open(os.path.join(deck, 'veredact-pq-talk.html'), 'w', encoding='utf-8').write(s)
print('ok', len(s))
