CSS = r"""
:root{
 --bg:#0B0B0B; --panel:#141414; --card:#0F0F0F; --line:#2B2B2B; --line2:#414141;
 --ink:#EDEDED; --muted:#9A9A9A; --dim:#7A7A7A;
 --foot-h:58px;
 --disp:'Space Grotesk','IBM Plex Sans Arabic',system-ui,sans-serif;
 --ar:'IBM Plex Sans Arabic',system-ui,sans-serif;
 --mono:'JetBrains Mono',ui-monospace,'SF Mono',monospace;
}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:var(--bg)}
body{color:var(--ink);font-family:var(--disp);-webkit-font-smoothing:antialiased;padding-bottom:calc(var(--foot-h) + 22px)}
a{color:inherit;text-decoration:none}
button{font-family:inherit}
.wrap{max-width:min(96vw,1560px);margin:0 auto;padding:0 18px}
.lab{font-family:var(--ar);font-size:11.5px;color:var(--muted)}
.lab.big{font-size:12px;color:var(--ink)}
.num{font-family:var(--mono);font-variant-numeric:tabular-nums;direction:ltr;unicode-bidi:isolate}
.ar{font-family:var(--ar);direction:rtl;text-align:right}

/* ---------- top bar ---------- */
.topbar{position:sticky;top:0;z-index:40;background:var(--bg);border-bottom:1px solid var(--line)}
.tbin{display:flex;align-items:center;gap:10px;height:54px;max-width:min(96vw,1560px);margin:0 auto;padding:0 14px}
.tbtn{width:34px;height:34px;display:grid;place-items:center;border:1px solid var(--line);background:transparent;color:var(--ink);cursor:pointer;flex:none;font-family:var(--mono);font-size:14px;line-height:1}
.tbtn:active{border-color:var(--ink)}
.ttl{flex:1;min-width:0;text-align:center;font-family:var(--ar);font-size:14px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ttl small{display:block;font-family:var(--mono);font-size:9px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);font-weight:400;margin-top:2px}

/* ---------- section menu ---------- */
.menu{position:fixed;inset:0;z-index:60;background:rgba(0,0,0,.72);display:none}
.menu.open{display:block}
.sheet{background:var(--bg);border-bottom:1px solid var(--line2);padding:16px 18px 12px;min-height:100vh;max-width:640px;margin-inline:auto;overflow:auto;box-sizing:border-box}
.sheet .sh-h{display:flex;justify-content:space-between;align-items:center;margin-bottom:6px}
.sheet h3{font-family:var(--ar);font-size:15px;font-weight:600;margin:0}
.mrow{display:flex;align-items:center;gap:10px;padding:13px 0;border-top:1px solid var(--line)}
.mrow .idx{font-family:var(--mono);font-size:10px;color:var(--dim);width:18px}
.mrow .nm{font-family:var(--ar);font-size:14.5px;flex:1}
.mrow .pv{font-family:var(--mono);font-size:11px;color:var(--muted)}
.mrow .ck,.srow .ck{font-family:var(--mono);font-size:11px;color:var(--ink);margin-inline-start:6px}
.mrow .bar{width:52px;flex:none}
.mrow.cur .nm{font-weight:600}
.mrow.cur .nm::before{content:"";display:inline-block;width:5px;height:5px;background:var(--ink);margin-inline-end:8px;vertical-align:middle}
.mfoot{display:flex;justify-content:space-between;gap:10px;border-top:1px solid var(--line);margin-top:4px;padding-top:12px}
.mfoot a{font-family:var(--ar);font-size:13px;color:var(--muted)}
.mfoot a:active{color:var(--ink)}
.sheet .x{width:30px;height:30px;display:grid;place-items:center;border:1px solid var(--line);background:transparent;color:var(--muted);cursor:pointer;font-family:var(--mono);font-size:12px}

/* ---------- progress ---------- */
.bar{height:2px;background:var(--line);position:relative;overflow:hidden;display:block}
.bar i{position:absolute;inset-inline-start:0;top:0;height:100%;background:var(--ink);display:block;width:0}

/* ---------- dashboard ---------- */
.dwrap{max-width:min(96vw,1560px);margin:0 auto;padding:24px 0 30px}
/* a card in a unit page keeps its own height instead of stretching to the picture beside it */
@media (min-width:1200px){.dwrap.u{align-items:start}}
.chgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 22px}
@media (min-width:1400px){.chgrid{grid-template-columns:repeat(5,minmax(0,1fr))}}
.chgrid > .kcard{margin:0}
@media (min-width:1080px){.dhead h1{font-size:26px}.accnum{font-size:54px}}
@media (min-width:1200px){.dwrap{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:22px;align-items:stretch}.dwrap > .lab,.dwrap > .dhead,.dwrap > .acc,.dwrap > .ktot,.dwrap > .dnote,.dwrap > .chgrid{grid-column:1/-1}.dwrap > .kcard{margin:10px 0}}
.dhead h1{font-family:var(--ar);font-size:22px;font-weight:600;margin:10px 0 4px;line-height:1.4}
.dsub{font-family:var(--ar);font-size:12px;color:var(--muted)}
.acc{display:flex;align-items:flex-end;gap:12px;margin:22px 0 6px}
.accnum{font-family:var(--mono);font-size:46px;line-height:.88;font-weight:500;letter-spacing:-.02em}
.accnum.zero{color:var(--muted);font-weight:400}
.acc2{margin-inline-start:16px;font-family:var(--ar);font-size:11.5px;color:var(--muted);padding-bottom:5px;text-align:left;line-height:1.5}
.acc2 b{display:block;font-family:var(--mono);font-size:16px;font-weight:500;color:var(--ink);text-align:left}
.acclab{font-family:var(--ar);font-size:12px;color:var(--muted);padding-bottom:5px;line-height:1.6}
.kcard{border:1px solid var(--line);background:var(--card);padding:16px 14px 14px;margin:18px 0 12px}
.kcard.off{border-style:dashed;background:transparent}
.kh{display:flex;justify-content:space-between;align-items:baseline;gap:10px}
.kt{font-family:var(--ar);font-size:15px;font-weight:600}
.kp{font-family:var(--ar);font-size:12px;color:var(--muted)}
.ke{font-size:13.5px;color:var(--muted);direction:ltr;text-align:right;margin-top:3px;line-height:1.4}
.ka{font-family:var(--ar);font-size:13px;color:var(--muted);margin-top:4px}
.kbar{margin:12px 0 4px}
.srow{display:flex;align-items:center;gap:9px;padding:11px 0;border-top:1px solid var(--line)}
.srow .n{font-family:var(--mono);font-size:10px;color:var(--dim);width:16px;flex:none}
.srow .t{font-family:var(--ar);font-size:13.5px;flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.srow .bar{width:56px;flex:none}
.srow .p{font-family:var(--mono);font-size:11px;color:var(--muted);width:34px;text-align:end;flex:none}

.srow .go{font-family:var(--ar);font-size:12px;color:var(--ink);border:1px solid var(--line2);padding:5px 10px;flex:none}
.kmeta{display:flex;gap:18px;border-top:1px solid var(--line);padding-top:12px;margin-top:6px;flex-wrap:wrap}
.kmeta>div{display:flex;gap:6px;align-items:baseline}
.kmeta .k{font-family:var(--ar);font-size:11px;color:var(--muted)}
.kmeta .v{font-family:var(--mono);font-size:12.5px}
.btn{display:flex;align-items:center;justify-content:center;width:100%;background:var(--ink);color:#0B0B0B;border:0;padding:14px;font-family:var(--ar);font-size:14.5px;font-weight:600;margin-top:14px;cursor:pointer}
.btn.ghost{background:transparent;color:var(--ink);border:1px solid var(--line2)}
.btn.sm{padding:10px;font-size:13px;margin-top:10px}
.dnote{font-family:var(--ar);font-size:11.5px;color:var(--dim);line-height:1.9;margin-top:18px}

/* ---------- lesson page ---------- */
.lhead{padding:26px 0 8px}
.narrow{max-width:760px}
.lhead h1{font-family:var(--disp);font-size:22px;font-weight:600;margin:10px 0 4px;direction:ltr;text-align:right;letter-spacing:-.01em}
.lhead .le{direction:ltr;text-align:left;font-size:15px;color:var(--muted);margin-bottom:2px}
.lhead .la{font-family:var(--ar);font-size:12px;color:var(--muted)}
.lrow{display:flex;align-items:center;gap:12px;padding:16px 0;border-top:1px solid var(--line)}
.lrow .n{font-family:var(--mono);font-size:10.5px;color:var(--dim);width:16px;flex:none;align-self:flex-start;padding-top:3px}
.lrow .mid{flex:1;min-width:0}
.lrow .t{font-family:var(--ar);font-size:15px;margin-bottom:9px}
.lrow .t small{font-family:var(--ar);font-size:10.5px;color:var(--muted);margin-inline-start:7px}
.lrow .brow{display:flex;align-items:center;gap:9px}
.lrow .brow .bar{flex:1}
.lrow .p{font-family:var(--mono);font-size:11px;color:var(--muted);flex:none;width:34px;text-align:end}
.lrow .go{font-family:var(--ar);font-size:12.5px;border:1px solid var(--line2);padding:9px 13px;flex:none;color:var(--ink);min-width:58px;text-align:center}
.lrow.done .go{border-color:var(--line);color:var(--muted)}
.lrow.done .t small::after{content:" ✓";font-family:var(--mono);font-size:11px;color:var(--ink)}
.donebar{margin:22px 0 0;border:1px solid var(--line2);padding:16px 14px;text-align:center}
.lfoot{margin-top:26px}
.bigbtn{display:block;text-align:center;background:var(--ink);color:#0B0B0B;font-family:var(--ar);font-size:14.5px;font-weight:600;padding:15px 12px}
.lrem{font-family:var(--ar);font-size:11.5px;color:var(--muted);text-align:center;margin-top:10px}
.donebar .dl{font-family:var(--ar);font-size:15px;font-weight:600;margin-bottom:4px}
.donebar .ds{font-family:var(--ar);font-size:12px;color:var(--muted)}

/* ---------- section page ---------- */
.shead{padding:22px 0 6px;border-bottom:1px solid var(--line);margin-bottom:6px}
.shead h1{font-family:var(--ar);font-size:21px;font-weight:600;margin:8px 0 4px}
.shead .ssub{font-family:var(--ar);font-size:12px;color:var(--muted);line-height:1.85;margin-bottom:14px}
.secfoot{position:fixed;left:0;right:0;bottom:0;z-index:40;background:var(--bg);border-top:1px solid var(--line)}
.sfin{max-width:min(96vw,1560px);margin:0 auto;padding:10px 16px;display:flex;align-items:center;gap:12px}
.sfin .bar{flex:1}
.sfin .pct{font-family:var(--mono);font-size:12px;color:var(--muted);flex:none}
.sdone{background:var(--ink);color:#0B0B0B;border:0;padding:11px 16px;font-family:var(--ar);font-size:13.5px;font-weight:600;cursor:pointer;flex:none}
.sdone.off{background:transparent;color:var(--muted);border:1px solid var(--line);cursor:default}

/* ---------- book text ---------- */
.bpart{margin:18px 0 26px}
.block-h{display:flex;align-items:baseline;justify-content:space-between;gap:12px;border-bottom:1px solid var(--line);padding-bottom:8px;margin-bottom:14px}
.ins{font-family:var(--ar);font-size:11.5px;line-height:1.7;color:var(--muted)}
.block-h .ins:not([dir="ltr"]){flex:none;white-space:nowrap}
.block-h .ins[dir="ltr"]{white-space:nowrap}
.ins[dir="ltr"]{font-family:var(--mono);font-size:10.5px;line-height:1.6;letter-spacing:.12em;text-transform:uppercase}
.ins.ar2{font-family:var(--ar);font-size:12.5px;line-height:1.8}
.bp{font-size:15.5px;line-height:1.85;margin:0 0 11px;max-width:72ch;color:#E0E0E0;unicode-bidi:plaintext;text-align:start}
.bp.bul{padding-inline-start:14px}
.bp.callout{border-inline-start:2px solid var(--line2);padding-inline-start:12px;color:var(--ink)}
.bp.xbad{color:#D2D2D2}
.bp.xgood{color:#E6E6E6}
.bh4{unicode-bidi:plaintext;font-family:var(--mono);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin:20px 0 8px}
.tblwrap{overflow-x:auto;margin:8px 0 18px}
.tbl{width:100%;border-collapse:collapse;font-size:13.5px}
.tbl th{font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);font-weight:400;text-align:start}
.tbl th,.tbl td{border-bottom:1px solid var(--line);padding:8px 10px;vertical-align:top;unicode-bidi:plaintext;text-align:start}

.gtblwrap{overflow-x:auto;border:1px solid var(--line);margin:12px 0 18px}
.gtbl{width:100%;border-collapse:collapse;font-size:13px;direction:ltr;min-width:0}
.gtbl th,.gtbl td{min-width:92px}
.gtbl th{font-family:var(--mono);font-size:10px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);text-align:left;padding:9px 10px;border-bottom:1px solid var(--line2);white-space:nowrap;font-weight:400}
.gtbl td{padding:9px 10px;border-bottom:1px solid var(--line);vertical-align:top;line-height:1.6;color:#E0E0E0;direction:ltr;text-align:left}
.gtbl tr:last-child td{border-bottom:0}

/* ---------- vocabulary ---------- */
.vlist{margin-top:6px;border:1px solid var(--line);padding:2px 16px}
.vw{position:relative;border-bottom:1px solid var(--line);padding:16px 0;margin:0;direction:ltr;text-align:left}
.vw:last-child{border-bottom:0}
.vw .vtop{display:flex;align-items:baseline;gap:9px;flex-wrap:wrap}
.vw .w{font-size:24px;font-weight:600;line-height:1.2;letter-spacing:-.01em;color:var(--ink);cursor:pointer;-webkit-tap-highlight-color:transparent}
.vw .pos{font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}
.vw .src{font-family:var(--ar);font-size:10px;color:var(--muted);border:1px solid var(--line);padding:1px 7px;flex:none}
.vw .ipa{font-family:var(--mono);font-size:12px;color:var(--muted);margin-top:5px;direction:ltr;text-align:left}
.vw .armean{display:flex;align-items:baseline;gap:8px;margin-top:7px}
.vw .arv{font-family:var(--ar);font-size:18px;font-weight:600;line-height:1.6;color:var(--ink);direction:rtl;text-align:right}
.vw .ex{font-size:14px;line-height:1.55;color:#E2E2E2;direction:ltr;text-align:left;margin-top:9px}
.vw .coll{margin-top:9px;direction:ltr;text-align:left;font-family:var(--mono);font-size:11.5px;line-height:1.6;color:var(--muted)}
.vw.rec .w{opacity:.5}
.vw .known{display:none;font-family:var(--ar);font-size:10.5px;line-height:1.6;color:var(--muted);border:1px solid var(--line);padding:0 7px;margin-inline-start:auto;align-self:center;flex:none}
.vw.rec .known{display:inline-block}

.vw .dfn{font-size:13px;line-height:1.55;color:var(--muted);margin-top:6px;direction:ltr;text-align:left}
.qopen .rev{margin-top:2px}
.q.qhl{outline:2px solid var(--ink);outline-offset:4px}
.qopen .ans{display:none;margin-top:12px}
.qopen.revealed .ans{display:block}
.self{display:flex;align-items:center;gap:8px;margin-top:10px;flex-wrap:wrap}
.btn-step.on{border-color:var(--ink);color:var(--ink);font-weight:600}

.steps{margin:6px 0 0}
.step{display:flex;gap:12px;padding:9px 0;border-bottom:1px solid var(--line);direction:ltr;text-align:left}
.step:last-child{border-bottom:0}
.step .sn{flex:none;width:152px;font-family:var(--mono);font-size:10.5px;line-height:1.9;color:var(--muted);letter-spacing:.03em}
.step .st{font-size:15px;line-height:1.7;color:#E0E0E0}
.lbls{font-family:var(--mono);font-size:10.5px;color:var(--muted);letter-spacing:.03em;margin-top:8px;direction:ltr;text-align:left}

.tbar{position:sticky;top:54px;z-index:30;background:var(--bg);border-bottom:1px solid var(--line);display:flex;flex-wrap:wrap;gap:5px;padding:7px 0}
.tbar a{font-family:var(--mono);font-size:11px;border:1px solid var(--line);padding:4px 8px;color:var(--ink);display:inline-flex;gap:6px;align-items:center;flex:none}
.tbar a .n{color:var(--muted);font-size:10px}
.tb{scroll-margin-top:112px}
.noar{font-family:var(--ar);font-size:11px;color:var(--dim);margin-top:6px;direction:rtl;text-align:left}

/* ---------- questions ---------- */
.qgroup{margin:22px 0 6px}
.qg-intro{font-size:13px;line-height:1.55;color:#A6A6A6;margin:2px 0 10px;max-width:72ch}
.qg-h{display:flex;align-items:baseline;justify-content:space-between;gap:12px;border-bottom:1px solid var(--line);padding-bottom:7px;margin-bottom:4px}
.q{padding:16px 0 18px;border-bottom:1px solid var(--line)}
.q:last-child{border-bottom:0}
.q .meta{display:flex;gap:10px;align-items:baseline;margin-bottom:10px;flex-wrap:wrap}
.q .stem{font-size:17.5px;line-height:1.5;font-weight:400;direction:ltr;text-align:left;margin:0 0 14px;color:var(--ink)}
.opts{display:grid;gap:8px}
.opt{display:flex;align-items:center;gap:12px;width:100%;text-align:left;direction:ltr;
 background:var(--panel);border:1px solid var(--line);border-radius:0;padding:13px 14px;
 font-family:var(--disp);font-size:15.5px;color:var(--ink);cursor:pointer;position:relative;min-height:46px}
.opt .ltr{width:16px;font-family:var(--mono);font-size:12px;color:var(--muted);flex:none}
.opt.chosen{border:1px solid var(--line2);padding-right:38px}
.opt.chosen::before{content:"×";position:absolute;right:13px;top:50%;transform:translateY(-50%);font-family:var(--mono);font-size:15px;line-height:1;color:var(--muted)}
.opt.correct{background:var(--ink);border-color:var(--ink);color:#0B0B0B;font-weight:600}
.opt.correct .ltr{color:#0B0B0B}
.opt.correct::after{content:"✓";position:absolute;right:13px;top:50%;transform:translateY(-50%);font-weight:700}
.opt.wrong{border:2px solid var(--line2);text-decoration:line-through;text-decoration-thickness:1px;color:var(--dim);padding-right:38px}
.opt.wrong .ltr{text-decoration:none}
.opt.wrong:not(.chosen)::after{content:"\00d7";position:absolute;right:13px;top:50%;transform:translateY(-50%);font-family:var(--mono);font-size:16px;line-height:1;font-weight:700;color:var(--ink)}
.opt[disabled]{cursor:default}
.ans{margin-top:14px;border-top:1px solid var(--line);padding-top:0}
.ans .bar{background:var(--ink);color:#0B0B0B;font-size:13px;letter-spacing:.01em;padding:9px 12px;display:flex;justify-content:space-between;gap:10px;direction:ltr;align-items:flex-start;margin-top:12px;height:auto;overflow:visible;white-space:normal;overflow-wrap:anywhere}
.ans .bar b{font-weight:700}
.ans .bar .verdict{font-family:var(--mono);font-size:10.5px;letter-spacing:.1em;text-transform:uppercase}
.ans .meaning{font-family:var(--ar);font-size:15px;line-height:1.8;direction:rtl;text-align:right;margin-top:12px}
.ans .rule1{font-family:var(--ar);font-size:14px;line-height:1.85;margin:12px 0 8px;color:var(--ink);direction:rtl;text-align:right}
.ans .rule1 .rl{font-family:var(--mono);font-size:9.5px;letter-spacing:.14em;color:var(--muted);display:inline-block;margin-inline-end:8px;vertical-align:1px}
.ans .why{font-family:var(--ar);font-size:15px;line-height:1.9;direction:ltr;unicode-bidi:plaintext;text-align:start;color:#E2E2E2}
.ans .where{font-family:var(--ar);font-size:11.5px;color:var(--muted);margin-top:8px;unicode-bidi:plaintext;text-align:start}
.ans .more{display:none;margin-top:12px;border-inline-start:2px solid var(--line2);padding-inline-start:12px}
.ans.open .more{display:block}
.btn-step{margin-top:10px;background:none;border:1px solid var(--line2);color:var(--ink);padding:7px 12px;font-family:var(--ar);font-size:12.5px;cursor:pointer}

/* ---------- listening ---------- */
.player{display:flex;align-items:center;gap:10px;flex-wrap:wrap;border:1px solid var(--line);background:var(--card);padding:12px 14px;margin:0 0 14px}
.pbtn{font-family:var(--ar);font-size:13px;letter-spacing:0;background:var(--ink);color:#0B0B0B;border:0;padding:10px 15px;cursor:pointer;font-weight:600}
.pspeeds{display:flex;gap:4px}
.pspeeds button{font-family:var(--mono);font-size:11px;background:transparent;border:1px solid var(--line);color:var(--muted);padding:6px 9px;cursor:pointer}
.pspeeds button.on{border-color:var(--ink);color:var(--ink)}
.pnote{font-family:var(--ar);font-size:11px;color:var(--muted)}
.passage{border:1px solid var(--line);background:var(--panel);padding:18px;margin-bottom:14px;width:fit-content;max-width:100%}
.passage p{font-size:16px;line-height:1.72;margin:0 0 12px;max-width:72ch;color:#E4E4E4}
.passage p:last-child{margin-bottom:0}

@media (max-width:720px){
 .wrap{padding:0 16px}
 .dhead h1{font-size:20px}
 .accnum{font-size:40px}
 .lhead h1{font-size:20px}
 .shead h1{font-size:19px}
 .q .stem{font-size:16.5px}
 .vw .w{font-size:22px}
 .block-h{flex-direction:column-reverse;align-items:flex-end;gap:3px}
 .block-h .ins[dir="ltr"]{white-space:normal;text-align:right}
 .vw .arv{font-size:17px}
 .vlist{padding:2px 12px}
 .passage{padding:14px}
 .passage p{font-size:15.5px}
 .tblwrap{overflow-x:visible}
 .tbl{font-size:15px}
 .tbl thead{display:none}
 .tbl,.tbl tbody,.tbl tr,.tbl td{display:block;width:auto}
 .tbl tr{padding:12px 0;border-bottom:1px solid var(--line)}
 .tbl tr:first-child{padding-top:2px}
 .tbl tr:last-child{border-bottom:0;padding-bottom:0}
 .tbl td{border:0;padding:0;line-height:1.55}
 .tbl td+td{margin-top:7px}
 .tbl td[data-l]:not([data-l=""])::before{content:attr(data-l);display:block;font-family:var(--mono);font-size:9.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin-bottom:2px}
}
@media print{.topbar,.secfoot,.menu{display:none}}

.fnlist{margin:18px 0 4px;border:1px solid #262626;background:#101010}
.fnh{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:9px 12px;border-bottom:1px solid #262626;font:500 10px/1 "JetBrains Mono",monospace;letter-spacing:.14em;color:#9A9A9A}
.fnh-ar{font-family:"IBM Plex Sans Arabic",sans-serif;letter-spacing:0;font-size:11px}
.fnr{display:grid;grid-template-columns:20px 1fr auto;gap:10px;align-items:baseline;padding:8px 12px;border-bottom:1px solid #1B1B1B}
.fnr:last-child{border-bottom:0}
.fnn{font:500 10px/1.6 "JetBrains Mono",monospace;color:#7C7C7C}
.fnt{font:400 14px/1.55 "Space Grotesk",sans-serif;color:#EDEDED}
.fng{font-family:"IBM Plex Sans Arabic",sans-serif;font-size:13px;line-height:1.7;color:#B4B4B4;text-align:right}

.klabel{font-family:var(--mono);font-size:10px;letter-spacing:.16em;color:var(--muted);text-transform:uppercase;margin:16px 0 6px}
.klabel+.bp{margin-top:0}
.fnnone{font-size:11.5px;color:#6E6E6E}
.hide{display:none!important}
.tgl{display:block;width:100%;text-align:center;margin:0 0 12px}
@media (max-width:767px){
 .gtblwrap{overflow-x:visible;border:0;margin:12px 0 18px}
 .gtbl{display:block;font-size:14px}
 .gtbl thead{display:none}
 .gtbl tbody,.gtbl tr{display:block}
 .gtbl tr{border:1px solid var(--line);background:var(--card);margin:0 0 10px}
 .gtbl td{display:block;min-width:0;padding:9px 13px;border:0;border-bottom:1px solid #1B1B1B;line-height:1.55}
 .gtbl td:first-child{padding-top:12px;color:#EDEDED;font-weight:500;border-bottom:1px solid var(--line2)}
 .gtbl td:last-child{border-bottom:0;padding-bottom:12px}
 .gtbl td[data-l]:not([data-l=""])::before{content:attr(data-l);display:block;font-family:var(--mono);font-size:9.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin-bottom:3px}
 .tblwrap{overflow-x:visible}
 .tbl,.tbl tbody,.tbl tr,.tbl td{display:block;width:auto}
 .tbl thead{display:none}
 .tbl tr{padding:12px 0;border-bottom:1px solid var(--line)}
 .tbl td{border:0;padding:0;line-height:1.55}
 .tbl td+td{margin-top:7px}
 .tbl td[data-l]:not([data-l=""])::before{content:attr(data-l);display:block;font-family:var(--mono);font-size:9.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin-bottom:2px}
}

.ar{unicode-bidi:isolate;direction:rtl;font-family:var(--ar);font-size:1.02em;line-height:1.95}
.bp.arp{direction:rtl;text-align:right}
.blist{list-style:none;margin:10px 0 16px;padding:0;direction:ltr}
.blist li{position:relative;padding-inline-start:18px;margin:0 0 10px;font-size:16px;line-height:1.7;color:#E4E4E4;unicode-bidi:plaintext;text-align:start}
.blist li::before{content:"\2022";position:absolute;inset-inline-start:0;color:var(--muted)}
.blist li.arp{direction:rtl;text-align:right}
@media (max-width:767px){.blist li{font-size:15.5px}}

.fig{display:table;margin:0 0 20px;max-width:100%}
.fig img{width:auto;max-width:100%;height:auto;max-height:72vh;object-fit:contain;margin-inline:auto;display:block;border:1px solid var(--line);filter:grayscale(1) contrast(1.04)}
.fig figcaption{font-size:9.5px;line-height:1.4;color:#6E6E6E;margin-top:5px;white-space:normal;overflow-wrap:anywhere;max-width:100%}
.fig figcaption a{color:#9A9A9A;text-decoration:none;border-bottom:1px solid #2A2A2A}
.figp img{max-height:none}
.figd img{height:auto;object-fit:contain;background:var(--card)}
@media (max-width:767px){.fig img{height:150px}.figp img{height:180px}}

.tbar a.wide{font-family:var(--en);font-size:10.5px;letter-spacing:0;text-transform:none;padding:4px 9px}
.coll2{font-family:var(--en);font-size:13px;color:#B4B4B4;margin-inline-start:8px}

.tb{scroll-margin-top:132px}

.mtblwrap{margin:14px 0 18px;overflow-x:auto}
table.mtbl{width:100%;border-collapse:collapse;font-size:15px}
table.mtbl th{font-family:var(--mono);font-size:9.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);font-weight:400;text-align:left;padding:0 8px 7px 0;border-bottom:1px solid var(--line2)}
table.mtbl td{padding:8px 8px 8px 0;border-bottom:1px solid var(--line);vertical-align:top;line-height:1.45}
table.mtbl td.mn{width:2.4em;font-family:var(--mono);font-size:11px;color:var(--muted);font-variant-numeric:tabular-nums;white-space:nowrap}
table.mtbl td.mw{font-family:var(--disp);color:var(--ink)}
table.mtbl td.mg{width:44%;text-align:right;font-family:var(--ar);color:var(--ink)}
table.mtbl tr:last-child td{border-bottom:0}

@media (min-width:900px){
 .wrap > .shead{text-align:left}
 .wrap.withfig{display:grid;grid-template-columns:minmax(0,34%) minmax(0,1fr);column-gap:38px;max-width:min(96vw,1560px);align-items:start}
 .wrap.withfig > *{grid-column:2;min-width:0}
 .wrap.withfig > .shead{grid-column:1/-1;text-align:left}
 .wrap.withfig > .fig{grid-column:1;grid-row:2 / span 60;position:sticky;top:74px;margin:0;align-self:start;display:flex;flex-direction:column;justify-content:flex-start}
 .wrap.withfig > .fig img{width:100%;height:auto;max-height:74vh;object-fit:contain}
 .wrap.withfig > .fig.figd img{object-fit:contain}
 .qg-h{flex-direction:row-reverse}
}
.fig.figd img{height:auto;max-height:none;object-fit:contain}
@media (max-width:767px){.fig.figd img{height:auto;max-height:none;object-fit:contain}}

/* ---------- story page ---------- */
.stli{display:flex;gap:12px;padding:11px 0;border-top:1px solid var(--line)}
.stli:first-child{border-top:0;padding-top:0}
.stli .n{font-family:var(--mono);font-size:10.5px;color:var(--dim);width:18px;flex:none;padding-top:2px;font-variant-numeric:tabular-nums}
.stli .stx{min-width:0;flex:1 1 auto;direction:ltr;text-align:left}
.stli .stx b{display:block;font-family:var(--disp);font-size:15px;font-weight:600;margin-bottom:4px;color:var(--ink);text-align:left}
.stli .stx p{margin:0;font-size:14.5px;line-height:1.62;color:#D2D2D2;max-width:72ch}
.figopen{margin:0 0 18px}
.figopen img{width:100%;height:auto;max-height:54vh;object-fit:contain;display:block;border:1px solid var(--line);background:var(--panel)}
.figb{margin:14px 0}
.figb img{width:100%;height:auto;display:block;margin:0 auto;border:1px solid var(--line);background:var(--panel)}
.figopen figcaption,.figb figcaption{font-size:9.5px;line-height:1.4;color:#6E6E6E;margin-top:5px;white-space:normal;overflow-wrap:anywhere;max-width:100%}
.stli .stx b .war{font-family:var(--ar);font-weight:400;font-size:13.5px;color:#C9C9C9;margin-inline-start:8px}
.stli .stx p.wex{color:#A6A6A6;font-style:italic}
.stli .stx .wder{font-size:12.5px;color:#9A9A9A;margin-top:5px}
.stli .stx .wder .wl{font-family:var(--ar);color:var(--muted);margin-inline-end:6px}
.stli .stx .anch{display:block;font-family:var(--mono);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin-bottom:4px}
@media (max-width:760px){.stli .stx p{font-size:14px}}
/* ---------- wide screens: use the width ---------- */
table{width:100%}
@media (max-width:767px){table{display:block;overflow-x:auto;-webkit-overflow-scrolling:touch}}
/* ---------- wide-screen refinements ---------- */
.fig.figopen,.fig.figd,.fig.figp{display:block;width:100%;max-width:1200px;margin:0 0 22px}
.fig.figopen img,.fig.figd img,.fig.figp img{width:100%;max-width:1200px;margin:0}
.stli{max-width:820px;margin-inline:auto}
@media (min-width:1200px){.bpart .stli{max-width:none;margin-inline:0}}
@media (min-width:900px){.wrap.withfig > .fig{justify-content:flex-start}}
@media (min-width:1200px){.wrap.withfig{display:block}.wrap.withfig > .fig{position:static;grid-row:auto;display:block;width:100%;max-width:1200px;margin:0 0 24px;align-self:auto}.wrap.withfig > .fig img{max-height:none;width:100%;max-width:1200px;margin:0}}
@media (min-width:1200px){body[data-page="today"] .dwrap{align-items:stretch}body[data-page="today"] .dwrap > #qotd,body[data-page="today"] .dwrap > .dnote{grid-column:1/-1}body[data-page="today"] #qotdbox{max-width:860px;margin-inline:auto}}
.fig.figopen{width:100%;max-width:1200px}
.fig.figopen img{width:100%;max-width:1200px;height:auto;max-height:none;object-fit:fill;margin:0}
.fig.figopen figcaption{max-width:1200px}
@media (min-width:1440px){
 .bp,.passage p{font-size:19px;line-height:1.8;max-width:82ch}
 .stli .stx p,.sup,.blist li{font-size:16.5px}
 .stli .stx b{font-size:16px}
 table{font-size:14.5px}
 .kt{font-size:16px}.ka{font-size:14.5px}.ke{font-size:14.5px}
 .lrow .t{font-size:16px}.srow .t{font-size:14.5px}
 .btn{font-size:15.5px}
}
"""
