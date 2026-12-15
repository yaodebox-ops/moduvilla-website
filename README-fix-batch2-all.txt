第二批修复包（白边图+排版）2026-12-15，未上传
内容：27张A类白边图同名覆盖 + 首页4张卡新图 + fix_home_card_fill.py
     + fix_layout_audit_2026_12_15.py（工程机械两列/无图横幅降高/16画廊换卡图/拖车副标题/守卫）
     + fix_batch2_layout_2026_12_15.py（手机横幅压字/技术中心按钮孤行/灰占位隐藏/横滑提示/对比表/详情小卡孤行）
Codespace仓库根目录一次执行：
unzip -o fix-batch2-2026-12-15.zip
python3 fix_home_card_fill.py
python3 fix_layout_audit_2026_12_15.py
python3 fix_batch2_layout_2026_12_15.py
rm -f fix-batch2-2026-12-15.zip fix_home_card_fill.py fix_layout_audit_2026_12_15.py fix_batch2_layout_2026_12_15.py README-fix-batch2.txt README-fix-batch2-layout.txt README-fix-batch2-all.txt
git add -A && git commit -m "Fix batch2 white bars and layout" && git push
上线后亲眼核查：手机首页英/德/阿横幅、技术中心桌面、凉棚评价+视频区、首页4卡白边、任一详情手机Other Models。
