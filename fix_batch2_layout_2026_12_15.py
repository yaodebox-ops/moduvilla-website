#!/usr/bin/env python3
"""Batch 2 layout fix 2026-12-15 (orphan rows / overlap / placeholders / scroll hints).
Run in repo root AFTER fix_layout_audit_2026_12_15.py:
  python3 fix_batch2_layout_2026_12_15.py
Idempotent (second run: files=0). Scans moduvilla_static_website/**/*.html
Injects one CSS block (id=mv-layout-fix2-2026-12-15) + one JS block
(id=mv-layout-fix2-js) into every page; selectors only match the pages that
have those blocks, so all 6 languages are covered without touching content.
No copy changes (except a CSS ⇄ icon before the existing swipe hint),
no links/products removed. Placeholder video cards are hidden at runtime
only when they have a visible "coming soon" overlay and no real video/image.
"""
import pathlib, re

ROOT = pathlib.Path("moduvilla_static_website")
if not ROOT.is_dir():
    ROOT = pathlib.Path(".")

CSS = """<style id="mv-layout-fix2-2026-12-15">
/* ===== 1. Mobile homepage hero: CTA no longer overlaps the OEM points line.
   Root cause: .hero-cta is absolutely positioned (bottom:28px) while .hero-ov
   content is vertically centred, so on a 390px screen the button column sits
   on top of .mv-hero-points. Fix: flow the text from the top, reserve a
   bottom band for buttons+dots, move arrows to the bottom corners. ===== */
@media(max-width:820px){
section.hero:has(.hero-slider){min-height:620px!important}
section.hero:has(.hero-slider) .hero-ov{justify-content:flex-start!important;padding:36px 20px 168px!important}
section.hero:has(.hero-slider) .hero-slide .hero-cta{bottom:52px!important;left:20px!important;right:auto!important;transform:none!important}
[dir="rtl"] section.hero:has(.hero-slider) .hero-slide .hero-cta{left:auto!important;right:20px!important}
section.hero:has(.hero-slider) .hero-dots{bottom:18px!important}
section.hero:has(.hero-slider) .hero-prev,section.hero:has(.hero-slider) .hero-next{top:auto!important;bottom:8px!important;transform:none!important;width:38px!important;height:38px!important}
section.hero:has(.hero-slider) .hero-prev{left:12px!important}
section.hero:has(.hero-slider) .hero-next{right:12px!important}
}
/* ===== 2. Technology center: equal-height cards, buttons pinned to bottom;
   certificates 8 = 4+4 (was 6+2), installation documents 4 in one row
   (was 3+1). Installation videos (3) keep their 3-column row. ===== */
.svc-af-card{display:flex!important;flex-direction:column!important;height:100%!important;box-sizing:border-box}
.svc-af-body{flex:1 1 auto!important;display:flex!important;flex-direction:column!important}
.svc-af-body .tc-req{margin-top:auto!important;align-self:flex-start}
.svc-af-body p{margin-bottom:14px}
@media(min-width:901px){#tc-cert .grid{grid-template-columns:repeat(4,1fr)!important}}
@media(min-width:641px) and (max-width:900px){#tc-cert .grid{grid-template-columns:repeat(2,1fr)!important}}
@media(min-width:1001px){#tc-install .grid:not(#tc-install-videos){grid-template-columns:repeat(4,1fr)!important}}
@media(min-width:641px) and (max-width:1000px){#tc-install .grid:not(#tc-install-videos){grid-template-columns:repeat(2,1fr)!important}}
/* ===== 3a. Homepage service philosophy: 5 cards in one row on desktop
   (was 3+2); centred 3+2 on small laptops/tablets. ===== */
@media(min-width:1280px){#hb-service .grid{grid-template-columns:repeat(5,1fr)!important}}
@media(min-width:1001px) and (max-width:1279px){
#hb-service .grid{display:flex!important;flex-wrap:wrap;justify-content:center}
#hb-service .grid>.hb-doc-card{flex:0 1 calc((100% - 40px)/3)}
}
/* ===== 3b. Review grids (7 cards = 4+3) and blog grids: flex-wrap with
   centred last row instead of a left-aligned orphan row. Card width stays
   the same as the old grid columns. ===== */
@media(min-width:1001px){
.tst-grid{display:flex!important;flex-wrap:wrap;justify-content:center}
.tst-grid>.tst-card{flex:0 1 calc((100% - 60px)/4)}
}
@media(min-width:641px) and (max-width:1000px){
.tst-grid{display:flex!important;flex-wrap:wrap;justify-content:center}
.tst-grid>.tst-card{flex:0 1 calc((100% - 20px)/2)}
}
@media(min-width:1360px){
.blog-grid{display:flex!important;flex-wrap:wrap;justify-content:center}
.blog-grid>.blog-card{flex:0 1 calc((100% - 72px)/4)}
}
@media(min-width:1001px) and (max-width:1359px){
.blog-grid{display:flex!important;flex-wrap:wrap;justify-content:center}
.blog-grid>.blog-card{flex:0 1 calc((100% - 48px)/3)}
}
/* ===== 5. Horizontal scrollers: fade the trailing edge so a half-cut card
   reads as "swipe for more", not as broken layout. Mask only, clicks pass.
   JS adds .mv-scroll-end (mask off) when scrolled to the end / no overflow. ===== */
.models-scroll,.videos-scroll{
-webkit-mask-image:linear-gradient(to right,#000 calc(100% - 56px),transparent 100%);
mask-image:linear-gradient(to right,#000 calc(100% - 56px),transparent 100%)}
[dir="rtl"] .models-scroll,[dir="rtl"] .videos-scroll{
-webkit-mask-image:linear-gradient(to left,#000 calc(100% - 56px),transparent 100%);
mask-image:linear-gradient(to left,#000 calc(100% - 56px),transparent 100%)}
.models-scroll.mv-scroll-end,.videos-scroll.mv-scroll-end{-webkit-mask-image:none;mask-image:none}
.hb-marquee{
-webkit-mask-image:linear-gradient(to right,transparent 0,#000 40px,#000 calc(100% - 40px),transparent 100%);
mask-image:linear-gradient(to right,transparent 0,#000 40px,#000 calc(100% - 40px),transparent 100%)}
/* ===== 6. Brand comparison table on mobile: sticky first column +
   ⇄ icon on the existing swipe hint (hint text itself is already
   translated on the page; the icon needs no translation). ===== */
.tbl-hint::before{content:"\\21c4  "}
@media(max-width:820px){
.tbl-hint{display:block!important}
.comp-tbl th:first-child,.comp-tbl td:first-child{position:sticky;inset-inline-start:0;z-index:2;background:#FFFFFF;min-width:118px;max-width:150px;box-shadow:6px 0 10px -6px rgba(18,38,63,.25)}
.comp-tbl th:first-child{background:#F9FAFB;z-index:3}
[dir="rtl"] .comp-tbl th:first-child,[dir="rtl"] .comp-tbl td:first-child{box-shadow:-6px 0 10px -6px rgba(18,38,63,.25)}
}
/* ===== 7. Detail pages, mobile/tablet: 5 small cards in 2 columns left a
   lone card at bottom-left (2+2+1). Centre the orphan at the same size.
   nth-child(odd):last-child only matches when the count is odd, so even
   counts are untouched. ===== */
@media(max-width:1000px){
.other-grid>.other-card:last-child:nth-child(odd){grid-column:1/-1;justify-self:center;width:calc(50% - 7px)}
}
</style>"""

JS = """<script id="mv-layout-fix2-js">
(function(){
/* 4. Hide pure placeholder video cards: visible "coming soon" overlay and
   no real <video> source and no image. Cards with real media are untouched,
   whatever language the overlay text is in (structure-based check).
   If a whole video section ends up empty, hide the section too so no
   heading is left above a blank strip (only when the section contains
   nothing else: no links, forms, images or videos). */
function hidePlaceholders(){
  var containers=[];
  document.querySelectorAll('.vid-card').forEach(function(card){
    var soon=card.querySelector('.vid-soon');
    var hasMedia=card.querySelector('video[src],video source[src],img[src]:not([src=""])');
    if(soon&&!soon.hidden&&!hasMedia){
      card.style.setProperty('display','none','important');
      var box=card.closest('.videos-scroll,.ws-vid-grid');
      if(box&&containers.indexOf(box)<0)containers.push(box);
    }
  });
  containers.forEach(function(box){
    var visible=[].slice.call(box.querySelectorAll('.vid-card')).filter(function(c){return c.style.display!=='none';});
    if(visible.length)return;
    var sec=box.closest('section');
    if(sec&&!sec.querySelector('a,form,input,video,img[src]:not([src=""])')){
      sec.style.setProperty('display','none','important');
    }else{
      box.style.setProperty('display','none','important');
    }
  });
}
/* 5. Turn the edge fade off once a scroller reaches its end (or never
   overflows), so the last card is never left faded. */
function markScrollEnds(){
  document.querySelectorAll('.models-scroll,.videos-scroll').forEach(function(el){
    function check(){
      var max=el.scrollWidth-el.clientWidth;
      var atEnd=max<=4||Math.abs(el.scrollLeft)>=max-4;
      el.classList.toggle('mv-scroll-end',atEnd);
    }
    el.addEventListener('scroll',check,{passive:true});
    check();
  });
}
function run(){hidePlaceholders();markScrollEnds();}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run);else run();
window.addEventListener('load',markScrollEnds);
})();
</script>"""

# coverage markers (for the run report only)
MARKERS = {  # body markup only, so injected CSS does not inflate counts
    "hero_home": 'id="heroSlider"',
    "tech_center": 'id="tc-cert"',
    "service_philosophy": 'id="hb-service"',
    "reviews_tst_grid": 'class="tst-grid"',
    "blog_grid": 'class="blog-grid"',
    "video_cards": 'vid-card"',
    "hscroll": 'class="models-scroll"',
    "compare_table": 'class="comp-tbl"',
    "detail_other_grid": 'class="other-grid"',
}
stats = {"files": 0, "css": 0, "js": 0}
cover = {k: 0 for k in MARKERS}
for p in sorted(ROOT.rglob("*.html")):
    t = p.read_text(errors="ignore")
    orig = t
    for k, m in MARKERS.items():
        if m in t:
            cover[k] += 1
    if 'id="mv-layout-fix2-2026-12-15"' in t:
        t = re.sub(r'<style id="mv-layout-fix2-2026-12-15">.*?</style>', lambda _: CSS, t, flags=re.S)
    elif "</head>" in t:
        t = t.replace("</head>", CSS + "\n</head>", 1)
        stats["css"] += 1
    if 'id="mv-layout-fix2-js"' in t:
        t = re.sub(r'<script id="mv-layout-fix2-js">.*?</script>', lambda _: JS, t, flags=re.S)
    elif "</body>" in t:
        t = t.replace("</body>", JS + "\n</body>", 1)
        stats["js"] += 1
    if t != orig:
        p.write_text(t)
        stats["files"] += 1
print(stats)
print("coverage(pages containing block):", cover)
