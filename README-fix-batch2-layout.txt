Batch 2 layout fix 2026-12-15 (orphan rows / mobile overlap / grey placeholders / scroll hints)
============================================================================================
This package MERGES the earlier un-uploaded layout-audit-fix-2026-12-15.zip
with the new batch-2 layout fixes. Run BOTH scripts, in this order, in one go.
Order matters only for tidiness: batch-2 CSS is injected after the audit CSS
so it wins where they overlap; neither script undoes the other, and both are
idempotent (second run changes 0 files). If the audit fix was already pushed
separately, running it again here is harmless (0 changes).

What the audit script does (fix_layout_audit_2026_12_15.py):
  machinery category cards back to 2-column grid; no-image landing hero
  650px -> 480px; 16 detail galleries swap hero banner for centred card
  image; trailer-residual subtitle corrected; missing img-guard injected.

What batch 2 does (fix_batch2_layout_2026_12_15.py), all 6 languages,
CSS/JS injection only, no copy changes, no links/products removed:
  1. Mobile homepage hero (<=820px): text flows from top, bottom band
     reserved for buttons+dots, arrows moved to bottom corners.
     VIEW PRODUCTS no longer covers the OEM/ODM points line.
  2. Technology center: cards equal height + button pinned to bottom
     (was 40px/23px misalignment); certificates 8 = 4+4 (was 6+2;
     tablet 2 columns, phone unchanged); installation documents
     4 in one row (was 3+1; tablet 2+2). Installation videos keep 3-across.
  3. Homepage service philosophy 5 in one row on desktop (was 3+2,
     centred 3+2 below 1280px); review grids (7 = 4+3) and blog grids
     switch to flex-wrap so the last row is centred, card width unchanged.
  4. Grey "Video coming soon" placeholder cards hidden at runtime
     (structure check: visible coming-soon overlay + no real video/image,
     language-independent). Cards with real media are never hidden.
     If a whole video section has no real video left, the section is
     hidden too. NOTE: this currently hides the entire video section on
     outdoor-pergolas (12/12 placeholders), factory-kitchen-workshop and
     factory-pergola-workshop (4/4 each) until real videos are added;
     moduvilla-houses keeps 7 real videos, covecore-outdoor keeps 6,
     factory-house-workshop and online-showroom keep all of theirs.
     Adding a real <video> to a card later makes it reappear automatically.
  5. Horizontal scrollers (models/videos) fade at the trailing edge as a
     swipe hint (mask only, clicks unaffected; fade turns off at the end).
     Homepage marquees fade at both edges. RTL mirrored.
  6. Brand comparison table on mobile: first column sticky while swiping;
     existing translated swipe hint gets a leading icon. (Table is 4
     columns, min-width 680px; hint already existed on the page.)
  7. Detail pages mobile/tablet: 5 small cards in 2 columns (2+2+1) -
     the lone last card is centred at the same size. Even counts untouched.

Not in this package (separate scheduling): detail gallery frame enlargement,
spec-table merge, footer restructure, missing hero images (waiting for
real photos), landing card row-height differences, Explore More pills.

Run in Codespace repo root (one go):
  unzip -o fix-batch2-layout.zip
  python3 fix_layout_audit_2026_12_15.py
  python3 fix_batch2_layout_2026_12_15.py
  rm -f fix-batch2-layout.zip fix_layout_audit_2026_12_15.py fix_batch2_layout_2026_12_15.py README-fix-batch2-layout.txt
  git add -A && git commit -m "Fix batch2 layout: mobile hero overlap, orphan rows, placeholder videos, scroll hints" && git push

Both scripts print stats; batch 2 also prints coverage (pages containing
each block). Expected on the full repo: files = every HTML page (CSS+JS
injected site-wide, selectors only act where the block exists).
Re-running either script must print files=0.

Tested locally on live copies of 13 pages (EN/DE/AR home, technology
center, outdoor-pergolas, blog, 3 brand pages, 3 factory workshops,
online showroom, 1 detail): audit run files=13, batch2 run files=13
css=13 js=13, batch2 second run files=0. Placeholder JS executed in
jsdom: pergolas 12/12 hidden + section hidden; houses 7/12 kept;
covecore 6/10 kept; factory kitchen/pergola sections hidden;
factory house + showroom all kept; 0 real-media cards wrongly hidden.
Sandbox Chrome cannot start here (WebGL domain policy), so no screenshot
geometry check was possible; CSS was verified against the live markup
structure and breakpoints. Please eyeball after push: mobile homepage
(EN+DE+AR), technology-center desktop, outdoor-pergolas reviews +
(no) video section, moduvilla-houses mobile comparison table,
one detail page on mobile (Other Models last card centred).
