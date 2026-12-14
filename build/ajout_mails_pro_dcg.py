# -*- coding: utf-8 -*-
"""Active l'onglet « Mails pro » côté DCG : les mails sont rangés en UE 13 (Communication professionnelle),
ou, si l'UE 13 est dispensée, dans l'UE la plus proche (UE 10 comptabilité, UE 4 fiscal, UE 3 social).
Usage : python3 build/ajout_mails_pro_dcg.py build/source.html"""
import sys
path = sys.argv[1]; s = open(path, encoding="utf-8").read()
if "function mlCat(" in s: sys.exit("déjà appliqué")
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
rep('|| t[0] === "sql") : T;', '|| t[0] === "sql" || t[0] === "mails") : T;')
rep("let ML = null; // mail en cours\n", """let ML = null; // mail en cours
const ML_DCG = { p1: "d10", p2: "d10", p3: "d4", p4: "d3" };
function mlCat(m) { if (!IS_DCG) return m.cat; const c = CAT.d13 ? "d13" : ML_DCG[m.cat]; return CAT[c] ? c : ""; }
const mlLab = m => { const c = mlCat(m); return CAT[c] ? CAT[c] : { code: "Mail pro", name: "Communication professionnelle" }; };
""")
rep('return `<button class="ex-card" style="${hueStyle(m.cat)}" data-act="exMail" data-mid="${m.id}"><span class="mini">${h(CAT[m.cat].code)}</span>',
    'return `<button class="ex-card" style="${hueStyle(mlCat(m))}" data-act="exMail" data-mid="${m.id}"><span class="mini">${h(mlLab(m).code)}</span>')
rep('${MAILS.filter(m => CAT[m.cat]).map(mlCard).join("")}', '${MAILS.filter(m => IS_DCG || CAT[m.cat]).map(mlCard).join("")}')
rep('<span class="progress-text">Mail pro</span><span class="ep">${h(CAT[m.cat].code)} · ${h(CAT[m.cat].name)}</span>',
    '<span class="progress-text">Mail pro</span><span class="ep">${h(mlLab(m).code)} · ${h(mlLab(m).name)}</span>')
rep('case "exMail": { const m = MAILBY[b.dataset.mid]; if (m && lockedCat(m.cat))', 'case "exMail": { const m = MAILBY[b.dataset.mid]; if (m && lockedCat(mlCat(m)))')
rep('if (m && lockedCat(mlCat(m))) { lockSheet(m.cat); break; }', 'if (m && lockedCat(mlCat(m))) { lockSheet(mlCat(m)); break; }')
rep('const m = MAILBY[ML.id]; wlog("x", m.cat);', 'const m = MAILBY[ML.id]; wlog("x", mlCat(m));')
open(path, "w", encoding="utf-8").write(s); print("ok")
