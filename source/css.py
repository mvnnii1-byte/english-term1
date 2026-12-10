CSS = r"""
:root{
 --bg:#0B0F10; --panel:#141C1F; --line:#223034; --ink:#E7F1F1; --muted:#7F9A9A; --accent:#FF6B6B;
 --card:#0F1517;
 --foot-h:46px;
 --en:'JetBrains Mono',ui-monospace,monospace;
 --mono:'JetBrains Mono',ui-monospace,'SF Mono',monospace;
 --ar:'IBM Plex Sans Arabic','Segoe UI',sans-serif;
}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:var(--bg)}
body{color:var(--ink);font-family:var(--en);-webkit-font-smoothing:antialiased;padding-bottom:calc(var(--foot-h) + 16px)}
a{color:inherit}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
.ins{font-family:var(--mono);font-size:11px;line-height:1.6;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
.tgt{font-size:22px;line-height:1.35;font-weight:500;color:var(--ink)}
.sup{font-size:15.5px;line-height:1.65;color:#C9C9C9}
.ar{font-family:var(--ar);font-size:17px;line-height:1.85;direction:rtl;text-align:right;color:var(--ink)}
.ar.sm{font-size:15px;line-height:1.8;color:#C9C9C9}
.num{font-variant-numeric:tabular-nums}

html{scroll-padding-top:96px}
header{position:sticky;top:0;z-index:20;background:#0A0A0A;border-bottom:1px solid var(--line)}
.hbar{display:flex;align-items:baseline;justify-content:space-between;gap:16px;padding:14px 0 10px}
.htitle{font-family:var(--mono);font-size:13px;letter-spacing:.04em}
.htitle .en{display:block;direction:ltr;text-align:right;color:var(--muted);margin-top:3px;font-size:12px}
.hsub{font-family:var(--ar);font-size:12.5px;color:var(--muted);direction:rtl;margin-top:3px}
.hmeta{font-family:var(--mono);font-size:11.5px;color:var(--muted);letter-spacing:.08em;white-space:nowrap}

.spine{position:relative;padding-top:36px}
.spine::before{content:"";position:absolute;top:36px;bottom:40px;right:34px;width:1px;background:var(--line)}
.step{position:relative;padding-right:78px;margin-bottom:60px}
.step>.snum{position:absolute;right:18px;top:0;background:var(--bg);padding:2px 0;font-family:var(--mono);font-size:11.5px;letter-spacing:.1em;color:var(--muted)}
.step>h2{font-family:var(--ar);font-size:17px;font-weight:600;letter-spacing:0;margin:0 0 6px;color:var(--ink)}
.ins.ar2{font-family:var(--ar);font-size:12.5px;letter-spacing:0;text-transform:none;line-height:1.8}
.step>.ins{margin-bottom:20px;display:block}
.block{margin-bottom:32px}
.block-h{display:flex;align-items:baseline;justify-content:space-between;gap:12px;border-bottom:1px solid var(--line);padding-bottom:8px;margin-bottom:14px}

.q{padding:16px 0 18px;border-bottom:1px solid var(--line)}
.q:last-child{border-bottom:0}
.q .meta{display:flex;gap:10px;align-items:baseline;margin-bottom:10px;flex-wrap:wrap}
.q .stem{font-size:18px;line-height:1.55;font-weight:400;direction:ltr;text-align:left;margin:0 0 14px;color:var(--ink);white-space:pre-line}
.opts{display:grid;gap:8px}
.opt{display:flex;align-items:center;gap:12px;width:100%;text-align:left;direction:ltr;
 background:var(--panel);border:1px solid var(--line);border-radius:0;padding:13px 14px;
 font-family:var(--en);font-size:15.5px;color:var(--ink);cursor:pointer;position:relative;min-height:46px}
.opt:hover{border-color:#3A3A3A}
.opt .ltr{width:16px;font-family:var(--mono);font-size:12px;color:var(--muted);flex:none}
.opt.chosen{border:1.5px solid var(--ink)}
.opt.chosen{padding-right:40px}
.opt.chosen::before{content:"×";position:absolute;right:14px;top:50%;transform:translateY(-50%);font-family:var(--mono);font-size:15px;line-height:1;color:#B4B4B4}
.opt.correct{background:var(--accent);border-color:var(--accent);color:#0A0A0A;font-weight:700}
.opt.correct .ltr{color:#0A0A0A}
.opt.correct::after{content:"✓";position:absolute;right:14px;font-weight:700}
.opt.wrong{border:1px solid var(--line);text-decoration:line-through;text-decoration-thickness:1px;color:#6E6E6E}
.opt.wrong .ltr{text-decoration:none}
.opt[disabled]{cursor:default}
.ans{margin-top:14px;border-top:1px solid var(--line);padding-top:0}
.ans .bar{background:var(--accent);color:#0A0A0A;font-size:13.5px;letter-spacing:.02em;padding:9px 12px;display:flex;justify-content:space-between;gap:10px;direction:ltr;align-items:center}
.ans .bar b{font-weight:700}
.ans .bar .verdict{font-family:var(--mono);font-size:11px;letter-spacing:.12em;text-transform:uppercase}
.ans .meaning{font-family:var(--ar);font-size:15.5px;line-height:1.8;direction:rtl;text-align:right;margin-top:12px}
.ans .rule1{font-family:var(--ar);font-size:14.5px;line-height:1.85;margin:12px 0 8px;color:var(--ink);direction:rtl;text-align:right}
.ans .rule1 .rl{font-family:var(--mono);font-size:10px;letter-spacing:.14em;color:var(--muted);display:inline-block;margin-inline-end:8px;vertical-align:1px}
.ans .why{font-family:var(--ar);font-size:15.5px;line-height:1.9;direction:rtl;text-align:right;color:#DCDCDC}
.ans .where{font-family:var(--mono);font-size:11px;color:var(--muted);margin-top:8px;direction:ltr;text-align:left;letter-spacing:.04em}
.ans .more{display:none;margin-top:12px;border-inline-start:2px solid var(--accent);padding-inline-start:12px}
.ans.open .more{display:block}
.btn-step{margin-top:10px;background:none;border:1px solid var(--line);color:var(--ink);padding:7px 12px;font-family:var(--ar);font-size:12.5px;cursor:pointer}
.btn-step:hover{border-color:var(--ink)}

.vlist{margin-top:6px;border:1px dashed var(--line);border-radius:2px;background:var(--card);padding:2px 16px}
.vw{background:transparent;border:0;border-bottom:1px solid var(--line);padding:16px 0;margin:0;direction:ltr;text-align:left}
.vw .vtop{display:flex;align-items:baseline;gap:9px;direction:ltr;flex-wrap:wrap}
.vw .w{font-family:var(--mono);font-size:25px;font-weight:700;line-height:1.15;letter-spacing:-.01em;color:var(--ink)}
.vw .pos{font-family:var(--mono);font-size:12px;color:var(--muted)}
.vw .src{font-family:var(--ar);font-size:10.5px;color:var(--muted);border:1px solid var(--line);border-radius:999px;padding:2px 8px;flex:none}
.vw .ipa{font-family:var(--mono);font-size:13.5px;color:var(--muted);margin-top:4px;direction:ltr;text-align:left}
.vw .armean{display:flex;align-items:baseline;gap:8px;margin-top:7px}
.vw .arv{font-family:var(--ar);font-size:19px;font-weight:600;line-height:1.6;color:var(--ink);direction:rtl;text-align:right}
.vw .ex{font-family:var(--mono);font-size:13.5px;line-height:1.55;color:var(--ink);direction:ltr;text-align:left;margin-top:9px;padding:0;border:0;display:block}
.vw .coll{margin-top:9px;direction:ltr;text-align:left;font-family:var(--mono);font-size:12px;line-height:1.6;color:var(--muted)}

.bpart{margin-bottom:26px}
.bp{font-size:15px;line-height:1.85;margin:0 0 10px;color:#C9C9C9;unicode-bidi:plaintext;text-align:start}
.bp.bul{padding-inline-start:14px}
.bp.callout{border-inline-start:2px solid var(--line);padding-inline-start:12px;color:var(--ink)}
.bp.xbad{color:#C9A0A0}
.bp.xgood{color:#A8C0B0}
.bh4{unicode-bidi:plaintext;font-family:var(--mono);font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin:18px 0 8px}
.tblwrap{overflow-x:auto;margin:8px 0 16px}
.tbl{width:100%;border-collapse:collapse;font-size:13.5px}
.tbl th{font-family:var(--mono);font-size:10.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);font-weight:400;text-align:start}
.tbl th,.tbl td{border-bottom:1px solid var(--line);padding:7px 10px;vertical-align:top;unicode-bidi:plaintext;text-align:start}
.player{display:flex;align-items:center;gap:10px;flex-wrap:wrap;border:1px solid var(--line);background:var(--card);padding:12px 14px;margin:0 0 14px}
.pbtn{font-family:var(--mono);font-size:12.5px;letter-spacing:.04em;background:var(--accent);color:#0A0A0A;border:0;padding:9px 14px;cursor:pointer;font-weight:700}
.pspeeds{display:flex;gap:4px}
.pspeeds button{font-family:var(--mono);font-size:11.5px;background:transparent;border:1px solid var(--line);color:var(--muted);padding:6px 9px;cursor:pointer}
.pspeeds button.on{border-color:var(--ink);color:var(--ink)}
.pnote{font-family:var(--ar);font-size:11.5px;color:var(--muted)}
.qgroup{margin:20px 0 6px}
.qg-h{display:flex;align-items:baseline;justify-content:space-between;gap:12px;border-bottom:1px solid var(--line);padding-bottom:7px;margin-bottom:10px}

.ex{margin:10px 0 0;padding-inline-start:14px;border-inline-start:1px solid var(--line);display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:16px;align-items:baseline}
.ex .s{font-size:15px;line-height:1.55;direction:ltr;text-align:left;color:var(--ink)}
.ex .n{font-family:var(--ar);font-size:13.5px;line-height:1.8;color:var(--muted);direction:rtl;text-align:right;margin:0}

.passage{border:1px solid var(--line);background:var(--panel);padding:18px;margin-bottom:14px}
.passage p{font-size:16px;line-height:1.7;margin:0 0 12px;max-width:66ch;color:#DCDCDC}
.passage p:last-child{margin-bottom:0}
.facts{list-style:none;padding:0;margin:0}
.facts li{font-family:var(--ar);font-size:14.5px;line-height:1.85;direction:rtl;text-align:right;padding:8px 0;border-bottom:1px solid var(--line);color:#DCDCDC}

/* bottom bar */
.foot{position:fixed;left:0;right:0;bottom:0;z-index:30;background:var(--bg);border-top:1px solid var(--line)}
.fbar{height:2px;background:var(--line);position:relative}
.fbar i{position:absolute;inset-inline-start:0;top:0;height:2px;background:var(--accent);display:block;width:0}
.frow{display:flex;justify-content:space-between;align-items:center;gap:14px;padding:10px 20px;max-width:1120px;margin:0 auto}
.fstat{display:flex;align-items:baseline;gap:7px}
.fstat .k{font-family:var(--ar);font-size:11.5px;color:var(--muted)}
.fstat .v{font-family:var(--mono);font-size:13px;color:var(--ink);font-variant-numeric:tabular-nums}
.fstat .v.acc{color:var(--accent)}

@media (max-width:720px){
 html{scroll-padding-top:124px}
 .wrap{padding:0 16px}
 .tgt{font-size:20px}
 .q .stem{font-size:17px}
 .vw{padding:14px 0}
 .vlist{padding:2px 12px}
 .vw .w{font-size:22px}
 .vw .arv{font-size:18px}
 .ex{grid-template-columns:1fr;gap:2px;border-inline-start:0;padding-inline-start:0}
 .ex .n{margin-top:3px}
 .htitle{font-size:12px;line-height:1.6}

 .step{padding-right:44px;margin-bottom:44px}
 .spine::before{right:18px}
 .step>.snum{right:4px;font-size:10.5px}
 .passage{padding:14px}
 .passage p{font-size:15.5px}
 .frow{padding:9px 16px;gap:10px}
 .fstat .k{font-size:10.5px}
 .fstat .v{font-size:12px}
 .hbar{flex-wrap:wrap;gap:6px}

 .tblwrap{overflow-x:visible;margin:10px 0 18px}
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
@media print{.opt{cursor:default}header,.foot{position:static}}
"""
