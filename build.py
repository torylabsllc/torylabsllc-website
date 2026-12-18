import json,pathlib,html,re
D=pathlib.Path('dist')
items=json.load(open('projects.json'))
assert len(set(i[0] for i in items))==len(items)
logo='<svg width="34" height="38" viewBox="0 0 40 44" fill="none" stroke="#b0ff56" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"><path d="M13 5H27M15 5V17L4 35Q2 39 7 39H33Q38 39 36 35L25 17V5M11 25Q16 22 20 25T30 25"/></svg>'
mail='mailto:torylabsllc@gmail.com'
def page(title,desc,body):
 return f'''<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>{title}</title><meta name=description content="{desc}"><link rel=stylesheet href="/style.css"><header><nav><a class=brand href="/">{logo}Tory Labs</a><a href="/#projects">Projects</a><a class=contact href="{mail}">Get in touch</a></nav></header><main>{body}</main><footer><span>© 2026 Tory Labs LLC</span><a href="{mail}">torylabsllc@gmail.com</a></footer></html>'''
cards=''
for i,row in enumerate(items):
 slug,name,kind,brief,detail,url,bg,ink,path=map(html.escape,row)
 assert re.fullmatch('[a-z0-9-]+',slug)
 art=f'<div class=art style="--bg:#{bg};--ink:#{ink}"><svg aria-hidden=true viewBox="0 0 100 100" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"><path d="{path}"/></svg></div>'
 status='<small class=live>Live</small>' if url else '<small>In development</small>'
 cards+=f'<a class=card data-state="{int(bool(url))}" href="/{slug}">{art}<div class=row><h3>{name}</h3>{status}</div><p>{brief}</p></a>'
 cta=f'<a class=cta href="{url}">Visit {name}</a>' if url else f'<a class=cta href="{mail}?subject={slug}">Ask about this project</a>'
 nxt=items[(i+1)%len(items)]
 body=f'<article><div><div class=meta>{kind} {status}</div><h1>{name}</h1><h2>{brief}</h2><p>{detail}</p>{cta}</div>{art}</article><section class=links><a href="/#projects">All projects</a><a href="/{nxt[0]}">Next project · {html.escape(nxt[1])}</a></section>'
 (D/slug).mkdir(exist_ok=True)
 (D/slug/'index.html').write_text(page(name+' | Tory Labs',brief,body))
(D/'index.html').write_text(page('Tory Labs | Software studio','Explore software built by Tory Labs in Minnesota.',f'''<div class=hero><canvas aria-hidden=true></canvas><section><div class=meta>Independent software studio</div><h1>Tory Labs<b>.</b></h1><p>We build apps for designing your home, protecting your privacy and making things personal.</p></section></div>
<section id=projects><div class=bar><h2>Projects</h2><div role=group aria-label="Filter projects"><button aria-pressed=true>All</button><button aria-pressed=false>Live</button><button aria-pressed=false>In development</button></div></div><div class=grid>{cards}</div></section><script src="/home.js"></script>'''))
