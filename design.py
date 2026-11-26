"""American Printing Inc. (Akron, OH) — 'In register' identity. Facts from americanprintinginc.com only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "_engine2"))
from common import write_site, BASE_CSS, ico, E

PHONE, TEL, EMAIL = "330-630-1121", "+13306301121", "amerprint@nls.net"
ADDR = "1121 Tower Drive, Akron, Ohio 44305"

CSS = BASE_CSS + """
:root{--paper:#FCFCFA;--ink:#1D1D22;--red:#BE1E2D;--steel:#6B6F76;--rule:#E2E2DE;
--serif:"Bodoni Moda",Didot,serif;--sans:"Work Sans",system-ui,sans-serif}
body{font-family:var(--sans);font-size:17.5px;line-height:1.6;color:var(--ink);background:var(--paper)}
.ribbon{background:var(--ink);color:#d8d8d4}
.site-head{border-bottom:1px solid var(--rule)}
.brand{font-family:var(--serif);font-weight:700;font-size:24px;letter-spacing:-.01em;font-variation-settings:"opsz" 28}
.brand small{font-family:var(--sans);font-size:13.5px;color:var(--steel);margin-left:8px;font-weight:500}
.site-nav a{font-weight:500;color:var(--ink)}
.site-nav a[aria-current]{color:var(--red)}
.head-call{border:1.5px solid var(--ink);padding:10px 16px;font-weight:600}
.head-call:hover{background:var(--ink);color:#fff}
.site-nav.open{background:var(--paper);border-bottom:1px solid var(--rule)}
.wrap{max-width:1200px;margin:0 auto;padding:0 clamp(16px,4vw,48px)}
h1,h2,h3{font-family:var(--serif);font-weight:700;letter-spacing:-.02em;line-height:1}
.btn{display:inline-flex;align-items:center;gap:10px;font:600 16.5px var(--sans);text-decoration:none;padding:15px 22px;border:1.5px solid var(--ink);cursor:pointer}
.btn-ink{background:var(--ink);color:#fff}
.btn-red{background:var(--red);border-color:var(--red);color:#fff}
.btn-line{background:transparent;color:var(--ink)}

/* the one bold element: a headline that comes into register */
.hero{padding:clamp(48px,7vw,110px) 0 clamp(40px,5vw,72px)}
.reg{position:relative;font-family:var(--serif);font-weight:800;font-size:clamp(52px,9.6vw,150px);line-height:.92;letter-spacing:-.035em;max-width:11ch;font-variation-settings:"opsz" 96}
.reg .k{position:relative;z-index:1;color:var(--ink);mix-blend-mode:multiply}
.reg .r{position:absolute;inset:0;color:var(--red);transform:translate(0,0)}
.ready .reg .r{animation:register 1.3s cubic-bezier(.2,.8,.2,1) .2s 1 both}
@keyframes register{from{transform:translate(14px,-9px)}to{transform:translate(0,0)}}
.hero-row{display:grid;grid-template-columns:7fr 5fr;gap:clamp(24px,5vw,72px);align-items:end;margin-top:34px}
.hero-row p{font-size:20px;max-width:46ch}
.actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px}
.marks{display:flex;gap:22px;flex-wrap:wrap;color:var(--steel);font-size:15px;border-top:1px solid var(--rule);padding-top:16px}
.marks b{display:block;color:var(--ink);font-family:var(--serif);font-size:30px;line-height:1.05}

.band{padding:clamp(56px,7vw,104px) 0;border-top:1px solid var(--rule)}
.band h2{font-size:clamp(36px,4.8vw,64px);max-width:16ch}
.lede{font-size:19px;max-width:58ch;margin-top:14px}
.flow{list-style:none;display:grid;grid-template-columns:repeat(4,1fr);gap:0;margin-top:44px;counter-reset:f}
.flow li{counter-increment:f;padding:0 22px 0 0;margin-right:22px;border-right:1px solid var(--rule)}
.flow li:last-child{border:0;margin:0}
.flow li:before{content:counter(f);font-family:var(--serif);font-size:56px;color:var(--red);display:block;line-height:1;margin-bottom:10px}
.flow h3{font-size:26px;margin-bottom:8px}
.flow p{color:#3b3b42;font-size:16.5px}
.dark{background:var(--ink);color:#e6e6e2;border:0}
.dark h2,.dark h3{color:#fff}
table.press{width:100%;border-collapse:collapse;margin-top:34px}
.press th{text-align:left;font-weight:600;font-size:14px;color:#b9b9b5;padding:10px 0;border-bottom:1px solid #ffffff40}
.press td{padding:16px 16px 16px 0;border-bottom:1px solid #ffffff1f;vertical-align:top}
.press td:first-child{font-family:var(--serif);font-size:24px;color:#fff;width:40%}
.coat{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}
.coat span{border:1px solid #ffffff55;padding:8px 14px;font-size:15px}
.time{list-style:none;margin-top:40px;border-left:2px solid var(--red);padding-left:28px}
.time li{position:relative;padding-bottom:28px}
.time li:before{content:"";position:absolute;left:-36px;top:12px;width:14px;height:14px;border-radius:50%;background:var(--paper);border:2px solid var(--red)}
.time b{font-family:var(--serif);font-size:34px;line-height:1;display:block}
.time span{display:block;max-width:60ch;color:#3b3b42;margin-top:4px}
.split{display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,6vw,90px);align-items:start}
.people{list-style:none;margin-top:28px;border-top:1px solid var(--rule)}
.people li{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;padding:14px 0;border-bottom:1px solid var(--rule)}
.people b{font-family:var(--serif);font-size:22px}
.people a{color:var(--red);text-decoration:none;font-weight:500;word-break:break-all}
.list2{columns:2;column-gap:40px;margin-top:22px;list-style:none}
.list2 li{padding:9px 0;border-bottom:1px solid var(--rule);break-inside:avoid}

.page-head{padding:clamp(48px,7vw,96px) 0 clamp(24px,3vw,40px)}
.page-head h1{font-size:clamp(46px,7vw,100px);max-width:13ch}
.page-head p{font-size:19px;max-width:56ch;margin-top:16px}
.prose p{margin-bottom:16px;max-width:62ch;font-size:18.5px}
.contact{display:grid;grid-template-columns:7fr 5fr;gap:clamp(24px,5vw,64px)}
form{border:1.5px solid var(--ink);padding:clamp(20px,3vw,34px);background:#fff}
label{display:block;font-weight:600;margin:16px 0 6px}
input,select,textarea{width:100%;font:inherit;padding:12px 14px;border:1px solid #1d1d2266;background:#fff;border-radius:0}
input:focus,select:focus,textarea:focus{outline:3px solid #be1e2d40;border-color:var(--red)}
textarea{min-height:130px}
.row2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
[data-status]{margin-top:12px;font-weight:600;color:var(--red)}
.facts{list-style:none;border-top:1.5px solid var(--ink)}
.facts li{padding:14px 0;border-bottom:1px solid var(--rule)}
.facts small{display:block;color:var(--steel);font-size:14px}
.facts a,.facts strong{font-family:var(--serif);font-weight:700;font-size:22px;text-decoration:none}
.map{margin-top:20px;border:1px solid var(--ink)}
.map iframe{display:block;width:100%;height:280px;border:0}
.site-foot{background:var(--ink);color:#cfcfca;padding:52px clamp(16px,4vw,48px) 30px}
.foot{max-width:1200px;margin:0 auto;display:grid;grid-template-columns:2fr 1fr 1fr;gap:30px}
.foot h3{color:#fff;font-size:24px;margin-bottom:8px}
.foot a{display:block;text-decoration:none;padding:3px 0}
.credit{max-width:1200px;margin-left:auto!important;margin-right:auto!important}
.float-call{background:var(--red);color:#fff;font-weight:600}
@media (max-width:900px){
  .hero-row,.split,.contact,.row2,.foot{grid-template-columns:1fr}
  .flow{grid-template-columns:1fr 1fr;row-gap:30px}
  .flow li:nth-child(2n){border:0;margin-right:0}
  .list2{columns:1}
}
@media (max-width:520px){.flow{grid-template-columns:1fr}.flow li{border:0;margin:0}}
"""

FLOW = [("Prepress","We preflight your files, fix and color-correct art, and make plates with thermal computer-to-plate."),
        ("Press","Digital and offset, one to full color, with X-Rite IntelliTrax color control on every multi-color press."),
        ("Bindery","Folding, binding, die cutting, scoring, numbering, saddle stitching and letterpress."),
        ("Fulfillment","Assembly, bulk distribution and single literature requests, plus warehousing.")]
flow = '<ol class="flow">' + "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a,b in FLOW) + "</ol>"
PRESSES = [("Heidelberg CD74/LXF","5 color with coater, CP2000 console, X-Rite auto-tracking densitometer"),
           ("Heidelberg PM 52/4","4 color with CPC console, X-Rite auto-tracking densitometer"),
           ("Komori Lithrone 226","2 color with PQC console"),("Heidelberg PM 46","2 color"),("Konica Minolta C-6501","Digital press")]
press = '<table class="press"><thead><tr><th>Press</th><th>Setup</th></tr></thead><tbody>' + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a,b in PRESSES) + "</tbody></table>"
TIME = [("1927","Founded as the American Printing and Publishing Company."),
        ("1952","Clark E. Hall joins the shop after graduating from Hower Vocational High School."),
        ("1966","Clark, still a pressman, buys the company with three coworkers. He later becomes sole owner and renames it American Printing, Inc."),
        ("1993","His son David is named president. Clark's four children carry the business on."),
        ("1995","After a fire destroys the North Arlington plant, we move to Tower Drive in North Akron."),
        ("Today","A union print shop with digital, offset, large-format, letterpress and bindery under one roof.")]
time = '<ol class="time">' + "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a,b in TIME) + "</ol>"
PEOPLE = [("Bill Griffin","billg@americanprintinginc.com"),("Keith Myers","keithm@americanprintinginc.com"),("Dave Hall","daveh@americanprintinginc.com"),("Steve Spinell","steves@americanprintinginc.com"),("Kim Kreitz","kimk@americanprintinginc.com")]
people = '<ul class="people">' + "".join(f'<li><b>{a}</b><a href="mailto:{b}">{b}</a></li>' for a,b in PEOPLE) + "</ul>"
BIND = ["Folding","Bookbinding","Shrink wrapping","Round cornering","1 to 5 hole drilling","Programmable cutting","Letterpress","Die cutting","Scoring","Perforating","Numbering","Pocket folder gluing","Security tear strips","Saddle stitching","Screw posts and rings","Hand assembly","Collating"]

HEAD = "Printing for Northeast Ohio since 1927"
HOME = f"""
<section class="hero"><div class="wrap">
<h1 class="reg" aria-label="{HEAD}"><span class="r" aria-hidden="true">{HEAD}</span><span class="k">{HEAD}</span></h1>
<div class="hero-row"><div><p>A locally owned union print shop in Akron. Digital, offset, large-format and letterpress, with bindery and fulfillment in the same building.</p>
<div class="actions"><a class="btn btn-red" href="contact.html">Request a quote</a><a class="btn btn-line" href="tel:{TEL}">{ico('phone',18)} {PHONE}</a></div></div>
<div class="marks"><div><b>1927</b>founded</div><div><b>Hall family</b>owners since 1966</div><div><b>Union</b>print shop</div></div></div>
</div></section>
<section class="band"><div class="wrap"><h2>From your file to the finished piece</h2><p class="lede">We coordinate the whole job, so nothing gets lost between vendors.</p>{flow}</div></section>
<section class="band dark"><div class="wrap split"><div><h2>Color you can count on</h2><p class="lede" style="color:#cfcfca">Every multi-color press runs X-Rite color control, so the last sheet matches the first. We also offer in-line aqueous coatings.</p>
<div class="coat"><span>Satin</span><span>Gloss</span><span>Soft touch</span><span>Strike-through</span></div></div><div>{press}</div></div></section>
<section class="band"><div class="wrap split"><div><h2>Talk to a person, not a portal</h2><p class="lede">Email a salesperson directly for a quote, or call the office for samples and a plant tour.</p>
<div class="actions"><a class="btn btn-ink" href="tel:{TEL}">{ico('phone',18)} Call the office</a></div></div><div>{people}</div></div></section>
"""

SERVICES = f"""
<section class="page-head"><div class="wrap"><h1>What we print and finish</h1><p>Digital, conventional (including large format), packaging and other specialty work, run by pressmen involved in every step.</p></div></section>
<section class="band" style="border:0;padding-top:10px"><div class="wrap">{flow}</div></section>
<section class="band dark"><div class="wrap"><h2>Pressroom</h2>{press}</div></section>
<section class="band"><div class="wrap"><h2>Letterpress, bindery and finishing</h2><ul class="list2">{''.join(f'<li>{b}</li>' for b in BIND)}</ul></div></section>
"""

ABOUT = f"""
<section class="page-head"><div class="wrap"><h1>A family print shop since 1966</h1><p>Founded in 1927, owned and run by the Hall family for more than half a century.</p></div></section>
<section class="band" style="border:0;padding-top:10px"><div class="wrap split"><div class="prose">
<p>American Printing is one of Northeast Ohio's most experienced, long-standing union printers. We keep adding new technology, efficient processes and talented people to give you innovative, environmentally friendly printing.</p>
<p>Our work has been recognized with honors from the Northeast Ohio Craftsmen Club. Our salespeople, technicians and customer service staff work around your deadline and your budget, and we offer pick-up and delivery.</p></div>
<div>{time}</div></div></section>
"""

CONTACT = f"""
<section class="page-head"><div class="wrap"><h1>Request a quote</h1><p>Tell us about the job, or ask for print samples or a tour of the plant.</p></div></section>
<section class="band" style="border:0;padding-top:10px"><div class="wrap contact">
<form><h2 style="font-size:34px">Your project</h2>
<div class="row2"><div><label for="co">Company name</label><input id="co" required autocomplete="organization"></div><div><label for="n">Contact name</label><input id="n" required autocomplete="name"></div></div>
<div class="row2"><div><label for="e">Email</label><input id="e" type="email" required autocomplete="email"></div><div><label for="p">Phone</label><input id="p" type="tel" autocomplete="tel"></div></div>
<label for="t">I'm asking for</label><select id="t"><option>A project quote</option><option>Print samples</option><option>A facility tour</option></select>
<label for="m">Details</label><textarea id="m" placeholder="Quantity, size, stock, colors, deadline"></textarea>
<p style="margin-top:18px"><button class="btn btn-red">Send request</button></p><p data-status role="status"></p></form>
<div><ul class="facts"><li><small>Office</small><a href="tel:{TEL}">{PHONE}</a></li><li><small>General email</small><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><small>Plant</small><strong>{ADDR}</strong></li></ul>
<h3 style="font-size:24px;margin-top:28px">Sales</h3>{people}
<div class="map"><iframe loading="lazy" title="Map to American Printing" src="https://www.google.com/maps?q=1121+Tower+Drive,+Akron,+OH+44305&output=embed"></iframe></div></div>
</div></section>
"""

C = {"name":"American Printing","desc":"American Printing Inc.: a locally owned union print shop serving Northeast Ohio since 1927. Digital, offset, letterpress, bindery and fulfillment.",
     "phone":PHONE,"tel":TEL,"brand_html":"American Printing<small>Akron, since 1927</small>",
     "footer_html":f"""<div class="foot"><div><h3>American Printing, Inc.</h3><p>A full-service union printer serving Northeast Ohio since 1927.</p></div>
     <div><h3>Office</h3><a href="tel:{TEL}">{PHONE}</a><a href="mailto:{EMAIL}">{EMAIL}</a></div><div><h3>Plant</h3><span>{ADDR}</span></div></div>"""}

write_site(Path(__file__).parent, C, CSS, [
  ("index.html","American Printing | Akron printer since 1927","Home",HOME),
  ("services.html","Printing and finishing | American Printing","Printing",SERVICES),
  ("about.html","Our history | American Printing","History",ABOUT),
  ("contact.html","Request a quote | American Printing","Request a quote",CONTACT)],
  fonts="family=Bodoni+Moda:opsz,wght@6..96,600..800&family=Work+Sans:wght@400;500;600")
