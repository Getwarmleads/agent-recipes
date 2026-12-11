import json,base64,html,re
d=json.load(open('report.json'))
fire=base64.b64encode(open('../../../public/emoji/fire.svg','rb').read()).decode()
e=lambda s: html.escape(str(s if s is not None else ''))
def num(s):
    m=re.match(r'\s*(\d+)',str(s)); return int(m.group(1)) if m else 0
def bars(rows,total=None):
    mx=max([r['value'] for r in rows] or [1])
    return '<div class="bars">'+''.join(f'<div class="bar"><span class="bl">{e(r["label"])}</span><span class="bt"><i style="width:{max(2,round(100*r["value"]/mx))}%"></i></span><span class="bv">{e(r["value"])}</span></div>' for r in rows)+'</div>'
def ids(L):
    out=[]
    for x in L or []:
        if isinstance(x,dict): out.append(f'<span class="id">{e(x.get("lead_id") or x.get("id"))}<em>{e(str(x.get("reply_channel","")).replace("_"," "))}</em></span>')
        else: out.append(f'<span class="id">{e(x)}</span>')
    return '<div class="ids">'+''.join(out)+'</div>' if out else ''
def kv(pairs): return '<dl class="kv">'+''.join(f'<dt>{e(k)}</dt><dd>{e(v)}</dd>' for k,v in pairs if v)+'</dl>'
def table(head,rows): return '<div class="tw"><table><thead><tr>'+''.join(f'<th>{e(h)}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{e(c)}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
ch={c['title']:c for c in d['charts']}
def chart(prefix):
    for t,c in ch.items():
        if t.startswith(prefix) and c['type']=='bar': return f'<figure><figcaption>{e(t)}</figcaption>{bars(c["data"])}<p class="take">{e(c.get("takeaway",""))}</p></figure>'
    return ''
S=[]
qb=sum(num(p['leaving']) for p in d['switching_map']['products'] if 'QuickBooks' in p['product'])
S.append('''<p class="siteline">This report also lives on <a href="https://getwarmleads.co/recipes/market-intelligence/example">getwarmleads.co</a>, with every lead linked. Get it for your market with the <a href="https://getwarmleads.co/recipes/market-intelligence">Market intelligence recipe</a>.</p>''')
S.append(f'''<header class="top"><div class="brandline"><span class="fire" style="height:20px"></span>Getwarmleads <span class="tag">Market intelligence · full access</span></div>
<h1>{e(d["title"])}</h1>
<p class="lede">Built by an agent that read all {d["posts_read"]} hand-picked posts in this market, as of {e(d["as_of"])}. No poster is quoted or named; every line is a paraphrase and every number carries its base.</p>
<ul class="stats"><li><b>{d["posts_read"]}</b>posts read, one by one</li><li><b>{len(d["segments"])}</b>buyer segments found</li><li><b>{qb}</b>leaving a QuickBooks product</li><li><b>{len(d["plays"])}</b>plays, each with leads to work</li></ul></header>''')
S.append(f'<section class="brief"><h2>The brief, in one paragraph</h2><p>{e(d["one_page_brief"])}</p></section>')
S.append('<section><h2>Seven findings</h2><ol class="finds">'+''.join(f'<li><h3>{e(f["finding"])}</h3><p class="ev"><span>Evidence</span>{e(f["evidence"])}</p><p class="sw"><span>So what</span>{e(f["so_what"])}</p></li>' for f in d['headline_findings'])+'</ol></section>')
S.append('<section><h2>Who is asking</h2>'+chart('Who is asking')+'<div class="segs">'+''.join(f'<article class="seg"><header><h3>{e(s["name"])}</h3><span class="size">{e(s["size"])}</span></header>'+kv([("Who",s.get("who")),("Situation",s.get("situation")),("Trigger",s.get("trigger")),("Wants",s.get("what_they_want")),("Rejects",s.get("what_they_reject")),("Price sense",s.get("price_sense")),("Urgency",s.get("urgency"))])+f'<p class="win"><span>How to win them</span>{e(s.get("how_to_win"))}</p>'+ids(s.get("lead_ids"))+'</article>' for s in d['segments'])+f'</div><p class="note">Outside these eight: {e(d.get("outside_the_eight_segments",""))}</p></section>')
sm=d['switching_map']
S.append('<section><h2>The switching map</h2>'+chart('Where QuickBooks leavers')+''.join(f'<article class="sw-p"><header><h3>{e(p["product"])}</h3><span class="size">{e(p["leaving"])} leaving · {e(p.get("undecided",""))} undecided</span></header><div class="two"><div><h4>Reasons</h4>{bars([dict(label=r["reason"],value=r["posts"]) for r in p["reasons"]])}</div><div><h4>Candidates named</h4>{bars([dict(label=c["name"],value=c["posts"]) for c in p.get("candidates",[])]) if p.get("candidates") else "<p class=note>None named.</p>"}</div></div><p class="win"><span>What would have kept them</span>{e(p.get("what_would_have_kept_them"))}</p></article>' for p in sm['products'])+'<h4>Named moves between products</h4>'+table(['From','To','Posts'],[(f['from'],f['to'],f['posts']) for f in sm['flows']])+f'<p class="note">{e(sm.get("note",""))}</p></section>')
S.append('<section><h2>What starts the search</h2>'+bars([dict(label=t['trigger'],value=t['posts']) for t in d['triggers']])+table(['Trigger','Posts','What they do next'],[(t['trigger'],t['posts'],t['what_they_do_next']) for t in d['triggers']])+'</section>')
S.append('<section><h2>Objection library</h2>'+table(['Objection','Posts','The fear behind it','The answer that works'],[(o['objection'],o['posts'],o['the_fear_behind_it'],o['answer_that_works']) for o in d['objections']])+'</section>')
dc=d['decision_criteria']
S.append('<section><h2>What decides</h2>'+table(['Criterion','Posts','Note'],[(c['criterion'],c['posts'],c.get('note','')) for c in dc['ranked']])+f'<p class="callout"><span>Stated against real</span>{e(dc["stated_vs_real"])}</p></section>')
lg=d['language']
S.append('<section><h2>The words buyers use</h2><div class="chips">'+''.join(f'<span>{e(t["term"])}<b>{e(t["posts"])}</b></span>' for t in lg['buyer_terms'])+f'</div><p class="note">{e(lg.get("counting_note",""))}</p><p class="callout"><span>Words vendors use and buyers do not</span>{e(lg["vendor_terms_buyers_do_not_use"])}</p><p class="callout"><span>How to phrase it</span>{e(lg["phrasing_advice"])}</p></section>')
m=d['money']
S.append('<section><h2>Money</h2>'+table(['Figure','What it refers to'],[(p['figure'],p['refers_to']) for p in m['price_points']])+f'<p class="callout"><span>What they compare price with</span>{e(m["anchors"])}</p><p class="callout"><span>Willingness to pay</span>{e(m["willingness"])}</p>'+table(['Segment','Price note'],[(x['segment'],x['note']) for x in m['by_segment']])+'</section>')
S.append('<section><h2>Tools named alongside</h2>'+table(['Tool','Posts','Role'],[(t['tool'],t['posts'],t['role']) for t in d['stack']])+'</section>')
S.append('<section><h2>Where nobody is answering</h2><div class="segs">'+''.join(f'<article class="seg"><header><h3>{e(w["need"])}</h3><span class="size">{e(w["posts"])} posts</span></header>'+kv([("Who",w.get("who")),("Why unserved",w.get("why_unserved"))])+f'<p class="win"><span>Idea</span>{e(w.get("idea"))}</p></article>' for w in d['whitespace'])+'</div></section>')
mo=d['momentum']
S.append(f'<section><h2>What is moving</h2><p class="note">{e(mo["base"])}</p>'+table(['Rising','Latest 30 days','60 days before','How far to trust it'],[(r['what'],r['latest_30'],r['prior_60'],r['trust']) for r in mo['rising']])+table(['Falling','Latest 30 days','60 days before','How far to trust it'],[(r['what'],r['latest_30'],r['prior_60'],r['trust']) for r in mo['falling']])+f'<p class="note">Flat: {e(mo["flat"])}</p><p class="callout"><span>Verdict</span>{e(mo["verdict"])}</p></section>')
vb=d['versus_baselines']; cols=[k for k in vb['table'][0].keys()]
S.append('<section><h2>Against neighbouring markets</h2>'+table([c.capitalize() for c in cols],[[r.get(c,'') for c in cols] for r in vb['table']])+f'<p class="callout"><span>Reading</span>{e(vb["reading"])}</p></section>')
S.append('<section><h2>Five plays</h2><ol class="plays">'+''.join(f'<li><h3>{e(p["play"])}</h3>'+kv([("For",p.get("for_whom")),("Reach",p.get("reach")),("Build",p.get("asset_to_build")),("This week",p.get("first_step_this_week"))])+ids(p.get("lead_ids"))+'</li>' for p in d['plays'])+'</ol></section>')
S.append(f'<section class="foot"><h2>How this was made, and its limits</h2><p>{e(d["method"])}</p><p>{e(d["limits"])}</p></section>')
css='''
:root{--canvas:#fff;--panel:#f7f6f5;--line:#ebeae8;--ink:#222;--muted:#6a6a6a;--brand:#ff5a5f;--brand-ink:#c2333b;--brand-tint:#fff0ee;--display:"Bricolage Grotesque","Geist",ui-sans-serif,system-ui,sans-serif;--text:"Geist",ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif;--fire:url("data:image/svg+xml;base64,__FIRE__")}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){color-scheme:dark;--canvas:#161616;--panel:#1f1f1f;--line:#2c2c2c;--ink:#f2f2f0;--muted:#a3a3a0;--brand-ink:#ff8a8d;--brand-tint:#2a1b1b}}
:root[data-theme="dark"]{color-scheme:dark;--canvas:#161616;--panel:#1f1f1f;--line:#2c2c2c;--ink:#f2f2f0;--muted:#a3a3a0;--brand-ink:#ff8a8d;--brand-tint:#2a1b1b}
*{box-sizing:border-box}html,body{margin:0}
body{background:var(--canvas);color:var(--ink);font-family:var(--text);font-size:16px;line-height:1.55;-webkit-font-smoothing:antialiased}
.wrap{max-width:980px;margin:0 auto;padding:40px 20px 80px;display:flex;flex-direction:column;gap:56px}
.fire{display:inline-block;background:var(--fire) center/contain no-repeat;aspect-ratio:23/29}
.brandline{display:flex;align-items:center;gap:8px;font-family:var(--display);font-weight:700;font-size:15px;flex-wrap:wrap}
.tag{font-family:var(--text);font-weight:500;font-size:12.5px;color:var(--brand-ink);background:var(--brand-tint);border-radius:999px;padding:3px 10px;margin-left:6px}
.siteline{margin:0 0 20px;padding:10px 14px;border-radius:10px;background:#fff1ec;font-size:14.5px;line-height:1.5}
.siteline a{color:inherit;font-weight:600}
header.top{display:flex;flex-direction:column;gap:16px}
h1{font-family:var(--display);font-weight:800;font-size:clamp(30px,5.2vw,48px);line-height:1.04;letter-spacing:-.02em;margin:0;text-wrap:balance}
.lede{margin:0;color:var(--muted);font-size:17px;max-width:64ch}
.stats{list-style:none;margin:8px 0 0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.stats li{border-top:2px solid var(--brand);padding-top:10px;font-size:14px;color:var(--muted)}
.stats b{display:block;font-family:var(--display);font-weight:800;font-size:38px;line-height:1;color:var(--brand);font-variant-numeric:tabular-nums;margin-bottom:4px}
section{display:flex;flex-direction:column;gap:18px}
h2{font-family:var(--display);font-weight:800;font-size:clamp(24px,3.4vw,30px);letter-spacing:-.015em;margin:0;line-height:1.1}
h3{font-family:var(--display);font-weight:700;font-size:19px;line-height:1.25;margin:0;letter-spacing:-.005em;text-wrap:balance}
h4{font-size:12px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin:6px 0 0}
p{margin:0}
.brief{background:var(--brand-tint);border-radius:18px;padding:26px 28px}
.brief p{font-size:18px;line-height:1.6}
.finds,.plays{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:0;counter-reset:n}
.finds li,.plays li{counter-increment:n;display:flex;flex-direction:column;gap:10px;padding:22px 0 22px 56px;border-top:1px solid var(--line);position:relative}
.finds li::before,.plays li::before{content:counter(n);position:absolute;left:0;top:18px;font-family:var(--display);font-weight:800;font-size:34px;color:var(--brand);line-height:1}
.finds h3{font-size:22px}
.ev,.sw,.win,.callout{font-size:15px;color:var(--muted)}
.ev span,.sw span,.win span,.callout span{display:block;font-size:11.5px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--brand-ink);margin-bottom:2px}
.sw,.win{color:var(--ink)}
.callout{border-left:3px solid var(--brand);padding:2px 0 2px 14px;color:var(--ink)}
figure{margin:0;display:flex;flex-direction:column;gap:10px}
figcaption{font-size:12px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.take,.note{font-size:14.5px;color:var(--muted)}
.bars{display:flex;flex-direction:column;gap:7px}
.bar{display:grid;grid-template-columns:minmax(120px,38%) 1fr 44px;gap:12px;align-items:center;font-size:14.5px}
.bt{height:12px;background:var(--panel);border-radius:999px;overflow:hidden}
.bt i{display:block;height:100%;background:var(--brand);border-radius:999px}
.bv{text-align:right;font-weight:600;font-variant-numeric:tabular-nums}
.segs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.seg,.sw-p{border:1px solid var(--line);border-radius:16px;padding:20px;display:flex;flex-direction:column;gap:12px;min-width:0}
.seg header,.sw-p header{display:flex;flex-direction:column;gap:4px}
.size{font-size:13.5px;color:var(--brand-ink);font-weight:600}
.kv{margin:0;display:grid;grid-template-columns:86px 1fr;gap:6px 12px;font-size:14.5px}
.kv dt{color:var(--muted);font-size:12.5px;padding-top:2px}
.kv dd{margin:0}
.ids{display:flex;flex-wrap:wrap;gap:6px}
.id{font-size:12.5px;border:1px solid var(--line);border-radius:999px;padding:2px 10px;font-variant-numeric:tabular-nums;white-space:nowrap}
.id em{font-style:normal;color:var(--muted);margin-left:6px}
.two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}
.tw{overflow-x:auto;border:1px solid var(--line);border-radius:14px}
table{border-collapse:collapse;width:100%;font-size:14.5px;min-width:520px}
th,td{text-align:left;padding:10px 14px;vertical-align:top;border-bottom:1px solid var(--line)}
th{font-size:12px;font-weight:600;letter-spacing:.05em;text-transform:uppercase;color:var(--muted);background:var(--panel)}
tr:last-child td{border-bottom:0}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips span{border:1px solid var(--line);border-radius:999px;padding:5px 12px;font-size:15px}
.chips b{color:var(--brand-ink);margin-left:8px;font-variant-numeric:tabular-nums}
.foot p{color:var(--muted);font-size:14.5px}
@media (max-width:720px){.stats{grid-template-columns:repeat(2,minmax(0,1fr))}.segs,.two{grid-template-columns:1fr}.finds li,.plays li{padding-left:0;padding-top:52px}.finds li::before,.plays li::before{top:16px}.bar{grid-template-columns:minmax(96px,40%) 1fr 36px}.kv{grid-template-columns:1fr}.kv dt{padding-top:6px}}
'''.replace('__FIRE__',fire)
doc=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Accounting software buyers: market intelligence</title>
<link rel="canonical" href="https://getwarmleads.co/recipes/market-intelligence/example">
<meta name="claude:search" content="A sample deep market intelligence report built by an agent from every Getwarmleads post about accounting software: findings, buyer segments, the switching map, objections, language, money and five plays.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=Geist:wght@400;500;600&display=swap" rel="stylesheet">
<style>{css}</style></head><body><main class="wrap">{"".join(S)}</main></body></html>'''
open('index.html','w').write(doc); print(len(doc))
