#!/usr/bin/env python3
"""Layout audit fix 2026-12-15: blank/crop/alignment.
Run in repo root: python3 fix_layout_audit_2026_12_15.py
Idempotent. Scans moduvilla_static_website/**/*.html
"""
import pathlib, re, sys
ROOT = pathlib.Path("moduvilla_static_website")
if not ROOT.is_dir():
    ROOT = pathlib.Path(".")
LAYOUT_CSS = """<style id="mv-layout-fix-2026-12-15">
/* show-card is a horizontal grid card; site-align flex-column broke it (machinery categories) */
.show-card{display:grid!important;grid-template-columns:1.15fr 1fr!important;flex-direction:initial!important;height:auto!important}
.show-card.featured{grid-template-columns:1.35fr 1fr!important}
.show-card.rev .show-img{order:2!important}
.show-card .show-img{min-height:300px}
@media(max-width:820px){.show-card,.show-card.featured{grid-template-columns:1fr!important}.show-card.rev .show-img{order:0!important}.show-card .show-img{min-height:200px}}
/* no-image hero: do not keep a 650px tall blank banner */
.lh-hero.mv-hero-noimg{height:clamp(380px,48vh,480px)!important;min-height:380px!important}
.lh-hero.mv-hero-noimg .lh-ov>*{max-width:760px!important}
.hero-slider:not(:has(img[src]:not([src=""]))),.svc-hero:not(:has(img[src]:not([src=""]))),.kh-hero:not(:has(img[src]:not([src=""]))) {height:clamp(380px,48vh,480px)!important;min-height:380px!important}
@media(max-width:640px){.lh-hero.mv-hero-noimg{height:auto!important;min-height:420px!important}}
/* gallery: never crop product */
.fc-slide img{object-fit:contain!important}
</style>"""
GUARD_CSS = '<style id="mv-img-guard-css">\n.fc-ph,.lh-ph{display:none!important}\n.mv-hero-noimg{background:#F6F4EF!important}\n.mv-hero-noimg .lh-slide{background:#F6F4EF!important}\n.mv-hero-noimg .lh-shade{display:none!important}\n.mv-hero-noimg .lh-ov h1,.mv-hero-noimg .lh-ov h2,.mv-hero-noimg h1,.mv-hero-noimg h2{color:#12263F!important}\n.mv-hero-noimg .hero-sub,.mv-hero-noimg .lh-ov p{color:#5A6B7C!important}\n.mv-hero-noimg .hero-brand{color:#C19A5B!important}\n.mv-hero-noimg .mv-hero-points{color:#5A6B7C!important}\n.mv-hero-noimg .lh-arrow,.mv-hero-noimg .lh-dots{display:none!important}\nimg[src=""],img:not([src]){display:none!important}\n/* mv-hero-noimg-fix 2026-12-15 */.mv-hero-noimg .lh-slide{opacity:1!important}.mv-hero-noimg .lh-slide .lh-ov{display:flex!important}\n</style>'
GUARD_JS = '<script id="mv-img-guard">\n(function(){\nfunction hasMedia(el){return !!el.querySelector(\'img[src]:not([src=""]),video source[src],video[src]\');}\nfunction cleanCards(scope){\n  (scope||document).querySelectorAll(\'img\').forEach(function(im){var s=im.getAttribute(\'src\');if(!s||s===\'#\')im.remove();});\n  (scope||document).querySelectorAll(\'.card-media,.model-media,.other-media,.card-img,.model-img,.thumb,.media,.img-wrap,.card-thumb,.blog-thumb,.svc-media,.feat-media\').forEach(function(m){\n    if(!hasMedia(m)&&!m.textContent.trim())m.remove();\n  });\n}\nfunction cleanGallery(){\n  document.querySelectorAll(\'.fc-carousel\').forEach(function(car){\n    var slides=[].slice.call(car.querySelectorAll(\'.fc-slide\'));\n    slides.forEach(function(s){if(!hasMedia(s))s.remove();});\n    var thumbs=[].slice.call(car.querySelectorAll(\'.fc-thumb\'));\n    thumbs.forEach(function(t){if(!hasMedia(t)&&!t.classList.contains(\'fc-thumb-video\'))t.remove();});\n    var left=[].slice.call(car.querySelectorAll(\'.fc-slide\'));\n    var lt=[].slice.call(car.querySelectorAll(\'.fc-thumb\'));\n    left.forEach(function(s,i){s.classList.toggle(\'is-active\',i===0);});\n    lt.forEach(function(t,i){t.classList.toggle(\'is-active\',i===0);t.setAttribute(\'data-i\',i);t.setAttribute(\'onclick\',\'fcShow(\'+i+\')\');});\n    if(typeof FC_TOTAL!==\'undefined\'){try{FC_TOTAL=left.length;}catch(e){}}\n    try{fcIdx=0;}catch(e){}\n    var cnt=car.querySelector(\'.fc-count\');\n    if(cnt)cnt.innerHTML=\'<span id="fcCur">1</span> / \'+left.length;\n    if(left.length<=1){car.querySelectorAll(\'.fc-arrow,.fc-count,.fc-thumbs\').forEach(function(e){e.style.display=\'none\';});}\n    if(!left.length)car.style.display=\'none\';\n  });\n}\nfunction cleanHero(){\n  document.querySelectorAll(\'[data-lh-hero],.lh-hero\').forEach(function(sec){\n    var slides=[].slice.call(sec.querySelectorAll(\'.lh-slide\'));\n    if(!slides.length)return;\n    var withImg=slides.filter(hasMedia);\n    var changed=false;\n    if(withImg.length&&withImg.length<slides.length){slides.forEach(function(s){if(!hasMedia(s)){s.remove();changed=true;}});}\n    else if(!withImg.length){slides.slice(1).forEach(function(s){s.remove();});sec.classList.add(\'mv-hero-noimg\');changed=true;}\n    var left=[].slice.call(sec.querySelectorAll(\'.lh-slide\'));\n    left.forEach(function(s,i){s.classList.toggle(\'is-active\',i===0);});\n    var dots=[].slice.call(sec.querySelectorAll(\'.lh-dot\'));\n    dots.slice(left.length).forEach(function(d){d.remove();});\n    if(left.length<=1){sec.querySelectorAll(\'.lh-arrow,.lh-dots\').forEach(function(e){e.style.display=\'none\';});}\n    if(changed&&left.length>1){\n      var clone=sec.cloneNode(true);sec.replaceWith(clone);\n      var sl=[].slice.call(clone.querySelectorAll(\'.lh-slide\')),dt=[].slice.call(clone.querySelectorAll(\'.lh-dot\')),cur=0;\n      function show(i){cur=((i%sl.length)+sl.length)%sl.length;sl.forEach(function(s,k){s.classList.toggle(\'is-active\',k===cur);});dt.forEach(function(d,k){d.classList.toggle(\'is-active\',k===cur);});}\n      var prev=clone.querySelector(\'.lh-prev\'),next=clone.querySelector(\'.lh-next\');\n      if(prev)prev.addEventListener(\'click\',function(){show(cur-1);});\n      if(next)next.addEventListener(\'click\',function(){show(cur+1);});\n      dt.forEach(function(d,k){d.addEventListener(\'click\',function(){show(k);});});\n      setInterval(function(){show(cur+1);},5000);\n    }\n  });\n  // single-image heroes with no img left: light background\n  document.querySelectorAll(\'.hero,.svc-hero,.p-hero\').forEach(function(sec){\n    if(sec.querySelector(\'.lh-slide\'))return;\n    if(!sec.querySelector(\'img[src]:not([src=""])\'))sec.classList.add(\'mv-hero-noimg\');\n  });\n}\nfunction run(){cleanCards(document);cleanGallery();cleanHero();}\ndocument.addEventListener(\'error\',function(e){var t=e.target;if(t&&t.tagName===\'IMG\'){t.remove();setTimeout(run,0);}},true);\nif(document.readyState===\'loading\')document.addEventListener(\'DOMContentLoaded\',run);else run();\nvar obs=new MutationObserver(function(muts){var need=false;muts.forEach(function(m){if(m.addedNodes.length)need=true;});if(need){clearTimeout(window.__mvGuardT);window.__mvGuardT=setTimeout(function(){cleanCards(document);},50);}});\nif(document.body)obs.observe(document.body,{childList:true,subtree:true});\n})();\n</script>'
# detail gallery first slide used right-aligned hero banner; card image exists for these
GALLERY_CARD_BASES = [
 "10ft-folding-expandable-house","13ft-folding-expandable-house",
 "15ft-folding-expandable-house-flat","15ft-folding-expandable-house",
 "20ft-folding-expandable-house-flat-a","20ft-folding-expandable-house-flat-b",
 "20ft-folding-expandable-house-flat-pro","20ft-folding-expandable-house",
 "30ft-folding-expandable-house-pro","30ft-folding-expandable-house",
 "40ft-folding-expandable-house-pro","40ft-folding-expandable-house",
 "z-folding-house-a","z-folding-house-a01","z-folding-house-b","z-folding-house-b01",
]
TRAILER_SUB = {
 "flat-pack-houses.html":"4 models \u00b7 10\u201320FT \u00b7 Galvanized Steel Frame \u00b7 MOQ 4 units",
 "garden-storage-houses.html":"4 models \u00b7 10\u201320FT \u00b7 Steel Tile + Tube Frame \u00b7 MOQ 4 units",
 "mobile-office-cabins.html":"4 models \u00b7 10\u201340FT \u00b7 Galvanized Steel Frame \u00b7 MOQ from 1 unit",
 "z-folding-houses.html":"4 models \u00b7 10\u201340FT \u00b7 Galvanized Steel Frame \u00b7 MOQ from 1 unit",
}
stats={"files":0,"layout_css":0,"guard_css":0,"guard_js":0,"gallery":0,"trailer_sub":0}
for p in sorted(ROOT.rglob("*.html")):
    t=p.read_text(errors="ignore"); orig=t
    if 'id="mv-layout-fix-2026-12-15"' in t:
        t=re.sub(r'<style id="mv-layout-fix-2026-12-15">.*?</style>',LAYOUT_CSS,t,flags=re.S)
    elif "</head>" in t:
        t=t.replace("</head>",LAYOUT_CSS+"\n</head>",1); stats["layout_css"]+=1
    if 'id="mv-img-guard-css"' not in t and "</head>" in t:
        t=t.replace("</head>",GUARD_CSS+"\n</head>",1); stats["guard_css"]+=1
    if 'id="mv-img-guard"' not in t and "</body>" in t:
        t=t.replace("</body>",GUARD_JS+"\n</body>",1); stats["guard_js"]+=1
    for base in ([p.stem] if p.parent.name=="products" and p.stem in GALLERY_CARD_BASES else []):
        # only inside fc gallery slides/thumbs: hero src appears there twice; og:image/meta keep hero
        # replace img src occurrences (not meta content=)
        new,n=re.subn(r'(<img[^>]+src="[^"]*?)'+re.escape(base)+r'-hero\.jpg(")',r'\g<1>'+base+r'.jpg\g<2>',t)
        if n: stats["gallery"]+=n; t=new
    if p.name in TRAILER_SUB:
        new,n=re.subn(r'6 models [^<]*dual[^<]*kg',TRAILER_SUB[p.name],t)
        if n: stats["trailer_sub"]+=n; t=new
    if t!=orig:
        p.write_text(t); stats["files"]+=1
print(stats)
