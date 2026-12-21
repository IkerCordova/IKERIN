/* ---------- Año 18: plan de contenido en cola (sin atrasos) ---------- */
const A18_P = __PIECES__;
const A18_R = __RESERVA__;
const A18_CIERRE = __CIERRE__;
const A18_F0 = __F0__;
const A18_F0X = __F0X__;
const A18_YT = __YT__;
const A18_NQ = __NQ__, A18_NP = __NP__;
const A18_SETS = __SETS__;
const A18_LANE = { L:{ wd:1, n:"Lunes", c:"Lun", p:"Construir negocios" }, M:{ wd:3, n:"Miércoles", c:"Mié", p:"Tienda o cuerpo" }, D:{ wd:0, n:"Domingo", c:"Dom", p:"Semana XX · Año 18" } };
const A18_DEF = "2026-12-21";
const a18S = () => (S.perfil || {}).a18 || {};
const a18Hechos = () => { const h = Object.assign({}, a18S().hechos || {}); Object.keys(h).forEach(k => { if (/^\d+$/.test(k)) { h["p" + k] = h[k]; delete h[k]; } }); return h; };
const a18H = a18Hechos;
const a18Add = (iso, n) => { const [y, m, d] = iso.split("-").map(Number); return new Date(Date.UTC(y, m - 1, d + n)).toISOString().slice(0, 10); };
const a18Wd = iso => { const [y, m, d] = iso.split("-").map(Number); return new Date(Date.UTC(y, m - 1, d)).getUTCDay(); };
const a18NextWd = (iso, wd) => a18Add(iso, (wd - a18Wd(iso) + 7) % 7);
const a18Lbl = iso => { const s = fmtShort(iso); return `${["Dom","Lun","Mar","Mié","Jue","Vie","Sáb"][a18Wd(iso)]} ${s}`; };
const a18LastSun = iso => a18Wd(iso) === 0 && a18Add(iso, 7).slice(0, 7) !== iso.slice(0, 7);
const a18MonthName = iso => ["enero","febrero","marzo","abril","mayo","junio","julio","agosto","septiembre","octubre","noviembre","diciembre"][+iso.slice(5, 7) - 1];
const a18Start = () => a18S().inicio || null;
const a18Base = () => a18Start() || a18NextWd(a18Add(today(), 1), 1);
const a18Day = (iso = today()) => isoDiff(a18Base(), iso) + 1;
const A18_END_OF = () => a18Add(a18Base(), 364);
const a18Open = new Set();
const a18Ph = s => esc(s || "").replace(/\[([^\]]*)\]/g, '<mark class="ph">[$1]</mark>');

/* ---- piezas: base, reserva, propias y cierres ---- */
function a18Cierre(iso){
  const st = a18Base(); let first = null;
  for (let d = a18NextWd(st, 0); d <= a18Add(st, 120); d = a18Add(d, 7)) if (a18LastSun(d) && isoDiff(st, d) >= 21) { first = d; break; }
  if (!first || iso < first) return null;
  const n = (+iso.slice(0, 4) * 12 + +iso.slice(5, 7)) - (+first.slice(0, 4) * 12 + +first.slice(5, 7)) + 1;
  const yt = A18_YT[Math.min(n, 12) - 1];
  return Object.assign({}, A18_CIERRE, { id:"c-" + iso.slice(0, 7), n, tit:`Mes ${n} de 12 · ${a18MonthName(iso)}`, yt,
    v:A18_CIERRE.v.map(v => v.map(x => typeof x === "string" ? x.replace(/\[n\]/g, n) : x)), port:A18_CIERRE.port.replace("[n]", n) });
}
function a18All(){
  const st = a18S(), m = {};
  A18_P.forEach(p => m[p.id] = p); A18_R.forEach(p => m[p.id] = Object.assign({ res:true }, p));
  (st.extra || []).forEach(p => m[p.id] = Object.assign({ own:true, obj:"", prod:p.lane === "D" ? "De cine" : "Crudo cuidado", set:p.lane === "D" ? "cine" : "camara", dur:"30–60 s", loop:["", ""], esc:[], broll:"", cta:"", cap:"", tags:"", hist:[], port:"", prueba:"" }, p));
  return m;
}
function a18Order(){
  const st = a18S(), o = st.orden || {}, all = a18All(), out = {};
  ["L","M","D"].forEach(l => {
    const def = A18_P.filter(p => p.lane === l).map(p => p.id);
    let ids = (o[l] || def).filter(id => all[id]);
    def.forEach(id => { if (!ids.includes(id) && !(st.fuera || {})[id]) ids.push(id); });
    out[l] = ids.filter(id => !(st.fuera || {})[id]);
  });
  return out;
}
/* Cola: lo pendiente va a la siguiente cita de su día. Nada queda atrás. */
function a18Plan(){
  const h = a18Hechos(), all = a18All(), ord = a18Order(), base = a18Base(), from = today() > base ? today() : base;
  const slots = [];
  ["L","M","D"].forEach(l => {
    const q = ord[l].filter(id => !h[id]); let d = a18NextWd(from, A18_LANE[l].wd), guard = 0;
    while ((q.length || (l === "D" && guard < 4)) && guard < 80) {
      guard++;
      if (l === "D" && a18LastSun(d)) { const c = a18Cierre(d); if (c && !h[c.id]) { slots.push({ d, l, p:c }); d = a18Add(d, 7); continue; } }
      if (!q.length) break;
      slots.push({ d, l, p:all[q.shift()] }); d = a18Add(d, 7);
    }
  });
  slots.sort((a, b) => a.d.localeCompare(b.d) || "LMD".indexOf(a.l) - "LMD".indexOf(b.l));
  const done = Object.keys(h).map(id => ({ id, d:h[id], p:all[id] || (id.startsWith("c-") ? Object.assign({}, A18_CIERRE, { id, tit:"Cierre de " + a18MonthName(id.slice(2) + "-01") }) : null) })).filter(x => x.p).sort((a, b) => b.d.localeCompare(a.d));
  return { slots, done };
}
const a18Today = () => { const x = a18Plan().slots.find(s => s.d === today()); return x ? { s:`${x.p.serie}: ${x.p.tit}`, l:a18Lbl(x.d), x } : null; };
const a18Next = () => { const x = a18Plan().slots.find(s => s.d > today()); return x ? { s:`${x.p.serie}: ${x.p.tit}`, l:a18Lbl(x.d), x } : null; };
const a18Var = p => { const k = (a18S().var || {})[p.id]; return p.v.find(v => v[0] === k) || p.v[0]; };
const a18Edit = p => (a18S().edit || {})[p.id] || {};
async function a18Save(patch){ await savePerfil({ a18:Object.assign({}, a18S(), patch) }); }

/* ---- barra del año y héroe ---- */
function a18YearHTML(){
  const st = a18Start(), d = a18Day(), end = A18_END_OF();
  if (!st) return `<div class="yb"><div class="yb-top"><span class="yb-rec"></span><span class="num">AÑO 18 · DÍA 000 / 365</span><span class="num yb-r">Arrancas cuando tus perfiles estén listos</span></div><div class="yb-bar"><i style="width:0%"></i></div></div>`;
  if (d < 1) return `<div class="yb"><div class="yb-top"><span class="yb-rec"></span><span class="num">AÑO 18 · ARRANCA EL ${esc(a18Lbl(st).toUpperCase())}</span><span class="num yb-r">Falta${1 - d === 1 ? "" : "n"} ${1 - d} día${1 - d === 1 ? "" : "s"}</span></div><div class="yb-bar"><i style="width:0%"></i></div></div>`;
  const dd = Math.min(d, 365), pct = Math.min(100, dd / 365 * 100), left = isoDiff(today(), end);
  return `<div class="yb"><div class="yb-top"><span class="yb-rec"></span><span class="num">AÑO 18 · DÍA ${String(dd).padStart(3, "0")} / 365</span><span class="num yb-r">${left > 0 ? `Faltan ${left} días` : "Final de temporada"}</span></div><div class="yb-bar" role="progressbar" aria-label="Avance del año" aria-valuenow="${Math.round(pct)}" aria-valuemin="0" aria-valuemax="100"><i style="width:${pct.toFixed(1)}%"></i></div></div>`;
}
function a18F0Prog(){ const f = a18S().f0 || {}, ids = A18_F0.flatMap(g => g[1].map(x => x[0])); return { n:ids.filter(id => f[id] || (id === "inicio" && a18Start())).length, t:ids.length }; }
function a18TodayTask(){
  const wd = a18Wd(today()), pl = a18Plan(), nx = l => pl.slots.find(s => s.l === l && s.d >= today());
  const f = a18F0Prog();
  if (!a18Start()) return { k:"Hoy", t:`Crea tus perfiles: llevas ${f.n} de ${f.t} pasos.`, go:"#a18F0" };
  const td = pl.slots.find(s => s.d === today());
  if (td) return { k:"Hoy publicas · 8 PM", t:`${td.p.serie}: ${td.p.tit}`, slot:td };
  if (wd === 6) { const a = nx("L"), b = nx("M"); return { k:"Hoy grabas en lote", t:[a, b].filter(Boolean).map(s => `${A18_LANE[s.l].c}: ${s.p.tit}`).join(" · ") + " · y tomas de recurso" }; }
  if (wd === 4) return { k:"Hoy", t:"Revisa y ajusta los guiones de la semana que viene (30 min)." };
  const n = pl.slots.find(s => s.d > today());
  return { k:"Hoy", t:`Historias del día. Edita lo que sale el ${n ? a18Lbl(n.d) : "próximo día"}.` };
}
function a18CitaHTML(s, label, withPub){
  const v = a18Var(s.p), e = a18Edit(s.p);
  return `<div class="a18-next"><small>${esc(label)} · ${esc(a18Lbl(s.d))} · 8 PM · ${esc(A18_LANE[s.l].n)}</small><b>${esc(s.p.serie)}: ${esc(s.p.tit)}</b><p>“${a18Ph(e.g || v[1])}”</p><div class="cal-m"><span class="tag">${esc(s.p.obj || "Propia")}</span><span class="tag ${s.p.prod === "De cine" ? "cine" : ""}">${esc(s.p.prod)}</span></div><div class="row" style="margin-top:10px">${withPub ? `<button class="btn small" type="button" data-a18pub="${esc(s.p.id)}">Ya lo publiqué</button>` : ""}<button class="btn small ghost" type="button" data-a18open="${esc(s.p.id)}">Ver guion</button></div></div>`;
}
function a18HomeHTML(){
  const pl = a18Plan(), td = pl.slots.find(s => s.d === today()), nx = pl.slots.find(s => s.d > today()), f = a18F0Prog(), task = a18TodayTask();
  const head = `<div class="card-head"><h2>Año 18</h2><button class="btn small ghost" data-go="contenido">Ver tu plan</button></div>${a18YearHTML()}`;
  if (!a18Start()) return head + `<div class="a18-next"><small>Paso 1 de 4 · antes de publicar</small><b>Crea tus perfiles</b><p>${f.n} de ${f.t} pasos listos. Tu plan arranca el lunes que elijas al terminar.</p><div class="f0-bar"><i style="width:${(f.n / f.t * 100).toFixed(0)}%"></i></div><div class="row" style="margin-top:10px"><button class="btn small" data-go="contenido">Seguir con tus perfiles</button></div></div>`;
  return head + `<p class="a18-task"><b>${esc(task.k)}:</b> ${esc(task.t)}</p>${td ? a18CitaHTML(td, "Hoy toca", true) : ""}${nx ? a18CitaHTML(nx, td ? "Después" : "Tu siguiente cita", false) : ""}`;
}
function a18PlanHeroHTML(){
  const pl = a18Plan(), h = a18Hechos(), f = a18F0Prog(), task = a18TodayTask(), nx = pl.slots[0];
  const steps = [["Perfiles", f.n >= f.t - 1 ? "ok" : "on", `${f.n}/${f.t}`], ["Colchón", (a18S().f0 || {}).colchon ? "ok" : a18Start() ? "on" : "", "3 grabados"], ["Arranque", a18Start() ? "ok" : "", a18Start() ? a18Lbl(a18Start()) : "tu lunes"], ["Ritmo", Object.keys(h).length ? "on" : "", `${Object.keys(h).length} publicados`]];
  return `${a18YearHTML()}<ol class="a18-steps">${steps.map((s, i) => `<li class="${s[1]}"><span class="num">${i + 1}</span><b>${s[0]}</b><small>${esc(s[2])}</small></li>`).join("")}</ol>
  <div class="stats a18-stats"><div class="stat"><b>3</b><span>reels por semana · lun, mié y dom a las 8 PM</span></div><div class="stat"><b>${Object.keys(h).length}</b><span>publicados · ${pl.slots.length} en tu cola</span></div><div class="stat"><b>Diario</b><span>historias, crudas y sin editar</span></div><div class="stat"><b>1</b><span>video largo al mes en YouTube</span></div></div>
  <p class="a18-task"><b>${esc(task.k)}:</b> ${esc(task.t)}</p>${task.slot ? a18CitaHTML(task.slot, "Hoy toca", true) : nx && a18Start() ? a18CitaHTML(nx, "Tu siguiente cita", false) : ""}`;
}

/* ---- Fase 0 ---- */
function a18F0HTML(){
  const f = a18S().f0 || {}, pr = a18F0Prog(), st = a18Start();
  const mondays = []; let m = a18NextWd(today(), 1); for (let i = 0; i < 5; i++) { mondays.push(m); m = a18Add(m, 7); }
  return `<div class="f0-top"><b class="num">${pr.n}/${pr.t}</b><div class="f0-bar"><i style="width:${(pr.n / pr.t * 100).toFixed(0)}%"></i></div><span class="note">${pr.n >= pr.t ? "Perfiles listos" : "Hazlo en orden: cada paso usa el anterior"}</span></div>` +
    A18_F0.map(([g, items], gi) => `<div class="f0-g"><h3 class="a-h3"><span class="num">${String(gi + 1).padStart(2, "0")}</span> ${esc(g)}</h3>${items.map(([id, t, d]) => id === "inicio" ? `<div class="f0-i ${st ? "ok" : ""}"><div class="f0-ck"><span class="f0-c">${st ? "✓" : ""}</span><b>${esc(t)}</b></div><div class="f0-dd"><p>${d}</p><div class="f0-start"><label class="sr-only" for="a18Ini">Lunes de arranque</label><select id="a18Ini">${mondays.map(x => `<option value="${x}" ${x === st ? "selected" : ""}>${esc(a18Lbl(x))}</option>`).join("")}${st && !mondays.includes(st) ? `<option value="${st}" selected>${esc(a18Lbl(st))}</option>` : ""}</select><button class="btn small" type="button" data-a18ini>${st ? "Cambiar fecha" : "Arrancar ese lunes"}</button>${st ? `<span class="note">Arrancas el ${esc(a18Lbl(st))}. Día 1 de 365.</span>` : ""}</div></div></div>` :
      `<div class="f0-i ${f[id] ? "ok" : ""}"><label class="f0-ck"><input type="checkbox" data-f0="${id}" ${f[id] ? "checked" : ""}><span class="f0-c" aria-hidden="true">${f[id] ? "✓" : ""}</span><b>${esc(t)}</b></label><div class="f0-dd"><p>${d}</p>${A18_F0X[id] || ""}</div></div>`).join("")}</div>`).join("");
}

/* ---- tarjeta de guion ---- */
function a18ScriptHTML(p, ctx){
  const v = a18Var(p), e = a18Edit(p), set = A18_SETS[p.set] || A18_SETS.camara;
  const tabs = p.v.length > 1 ? `<div class="vtabs" role="radiogroup" aria-label="Variante">${p.v.map(x => `<label class="vt ${x[0] === v[0] ? "on" : ""}"><input type="radio" name="v-${esc(p.id)}" data-a18var="${esc(p.id)}" value="${x[0]}" ${x[0] === v[0] ? "checked" : ""}><span>Versión ${x[0]}</span></label>`).join("")}</div>` : "";
  const txt = [`${p.serie}: ${p.tit}`, `GANCHO: ${e.g || v[1]}`, `TEXTO EN PANTALLA: ${v[2]}`, `PRIMERA IMAGEN: ${v[3]}`, ...(p.esc || []).map((x, i) => `${i + 1}. ${x}`), `CIERRE: ${p.cta}`].join("\n");
  return `${tabs}<div class="gs">
  <div class="gs-hook"><small>Gancho · 0 a 3 s</small><p class="gs-say">“${a18Ph(e.g || v[1])}”</p><div class="gs-hm"><span><i>Texto en pantalla</i>${a18Ph(v[2])}</span><span><i>Primera imagen</i>${a18Ph(v[3])}</span></div></div>
  ${p.loop && p.loop[0] ? `<div class="gs-loop"><span><i>Bucle que abres</i>${a18Ph(p.loop[0])}</span><span><i>Dónde lo cierras</i>${a18Ph(p.loop[1])}</span></div>` : ""}
  ${(p.esc || []).length ? `<div class="gs-b"><small>Escenas en orden</small><ol class="gs-esc">${p.esc.map(x => { const i = x.indexOf(" · "); return i > 0 ? `<li><b>${esc(x.slice(0, i))}</b>${a18Ph(x.slice(i + 3))}</li>` : `<li>${a18Ph(x)}</li>`; }).join("")}</ol></div>` : ""}
  <dl class="gs-dl">${p.broll ? `<div><dt>Tomas de recurso</dt><dd>${a18Ph(p.broll)}</dd></div>` : ""}${p.cta ? `<div><dt>Cierre</dt><dd>${a18Ph(p.cta)}</dd></div>` : ""}<div><dt>Set</dt><dd><button class="lnk" type="button" data-go="grabar" data-set="${esc(p.set || "camara")}">${esc(set)}</button> · ${esc(p.prod || "")} · ${esc(p.dur || "")}</dd></div>${p.port ? `<div><dt>Portada</dt><dd>${a18Ph(p.port)}</dd></div>` : ""}${p.prueba ? `<div><dt>Prueba real</dt><dd>${a18Ph(p.prueba)}</dd></div>` : ""}</dl>
  ${(p.hist || []).length ? `<div class="gs-b"><small>Historias de ese día</small><ul class="bullets">${p.hist.map(x => `<li>${a18Ph(x)}</li>`).join("")}</ul></div>` : ""}
  ${p.cap ? `<div class="gs-cap"><small>Descripción</small><p>${a18Ph(p.cap)} <span class="note">${esc(p.tags || "")}</span></p><button class="btn small ghost" type="button" data-copy="${esc(p.cap + " " + (p.tags || ""))}">Copiar descripción</button> <button class="btn small ghost" type="button" data-copy="${esc(txt)}">Copiar guion</button></div>` : ""}
  ${p.yt ? `<div class="gs-b gs-yt"><small>YouTube el mismo día · ${esc(p.yt[0])}</small><p><b>Títulos para probar:</b> ${p.yt[3].map(t => `“${a18Ph(t)}”`).join(" o ")}</p><p><b>Miniatura:</b> ${a18Ph(p.yt[4])}</p><button class="lnk" type="button" data-a18scroll="#a18YT">Ver la estructura del video largo</button></div>` : ""}
  <div class="gs-edit"><label><small>Tu versión del gancho (si la cambias, la app usa la tuya)</small><textarea rows="2" data-a18edit="${esc(p.id)}" data-f="g" placeholder="${esc(v[1])}">${esc(e.g || "")}</textarea></label><label><small>Notas</small><textarea rows="2" data-a18edit="${esc(p.id)}" data-f="n" placeholder="Lo que cambió, tomas que se te ocurrieron…">${esc(e.n || "")}</textarea></label></div>
  </div>`;
}
function a18RowHTML(s, i, pl){
  const p = s.p, v = a18Var(p), e = a18Edit(p), isT = s.d === today(), isN = !isT && pl.slots.findIndex(x => x.d > today()) === i;
  const ord = a18Order()[s.l], pend = ord.filter(id => !a18Hechos()[id]), pos = pend.indexOf(p.id), isC = p.id.startsWith("c-");
  const key = "q-" + p.id;
  return `<details class="q-r ${isT ? "hoy" : ""}" data-key="${key}" ${a18Open.has(key) ? "open" : ""}><summary><span class="q-d num">${esc(a18Lbl(s.d))}</span><span class="q-b"><span class="q-s">${esc(p.serie)} · ${esc(p.tit)}</span><span class="q-g">“${a18Ph(e.g || v[1])}”</span><span class="cal-m"><span class="tag">${esc(A18_LANE[s.l].p)}</span>${p.obj ? `<span class="tag">${esc(p.obj)}</span>` : ""}<span class="tag ${p.prod === "De cine" ? "cine" : ""}">${esc(p.prod || "")}</span>${isT ? `<span class="tag hoy">Hoy · 8 PM</span>` : isN ? `<span class="tag hoy">Siguiente</span>` : ""}${p.own ? `<span class="tag">Tuya</span>` : ""}</span></span></summary>
  <div class="q-body"><div class="q-act"><button class="btn small" type="button" data-a18pub="${esc(p.id)}">Ya lo publiqué</button>${isC ? "" : `<button class="btn small ghost" type="button" data-a18mv="${esc(p.id)}" data-dir="-1" ${pos <= 0 ? "disabled" : ""}>Antes</button><button class="btn small ghost" type="button" data-a18mv="${esc(p.id)}" data-dir="1" ${pos < 0 || pos >= pend.length - 1 ? "disabled" : ""}>Después</button><button class="btn small ghost" type="button" data-a18out="${esc(p.id)}">Sacar de la cola</button>`}</div>${a18ScriptHTML(p)}</div></details>`;
}
function a18CalHTML(){
  const pl = a18Plan();
  if (!pl.slots.length) return `<p class="note">Tu cola está vacía. Mete piezas de la reserva o agrega una tuya.</p>`;
  const weeks = []; pl.slots.forEach((s, i) => { const wk = Math.max(0, Math.floor(isoDiff(a18Base(), s.d) / 7)); (weeks[wk] = weeks[wk] || []).push([s, i]); });
  return weeks.filter(Boolean).map(w => { const d0 = w[0][0].d, wn = Math.floor(isoDiff(a18Base(), d0) / 7) + 1;
    return `<div class="card cal-w"><div class="card-head"><h2>Semana ${String(Math.max(wn, 1)).padStart(2, "0")}</h2><span class="note num">${esc(a18Lbl(w[0][0].d))} – ${esc(a18Lbl(w[w.length - 1][0].d))}${a18Start() ? "" : " · fechas tentativas"}</span></div>${w.map(([s, i]) => a18RowHTML(s, i, pl)).join("")}</div>`; }).join("");
}
function a18DoneHTML(){
  const d = a18Plan().done;
  if (!d.length) return `<p class="note">Aquí aparece cada pieza que publiques, con su fecha.</p>`;
  return `<ol class="done-l">${d.map(x => `<li><span class="num">${esc(a18Lbl(x.d))}</span><span>${esc(x.p.serie)} · ${esc(x.p.tit)}</span><button class="btn small ghost" type="button" data-a18undo="${esc(x.id)}">Deshacer</button></li>`).join("")}</ol>`;
}
function a18ResHTML(){
  const st = a18S(), ord = a18Order(), inQ = new Set([...ord.L, ...ord.M, ...ord.D]), all = a18All(), h = a18Hechos();
  const list = Object.values(all).filter(p => !inQ.has(p.id) && !h[p.id]);
  const row = p => { const key = "r-" + p.id; return `<details class="q-r res" data-key="${key}" ${a18Open.has(key) ? "open" : ""}><summary><span class="q-d num">${esc(A18_LANE[p.lane].c)}</span><span class="q-b"><span class="q-s">${esc(p.serie)} · ${esc(p.tit)}</span><span class="q-g">“${a18Ph(a18Var(p)[1])}”</span></span></summary><div class="q-body"><div class="q-act"><button class="btn small" type="button" data-a18in="${esc(p.id)}" data-pos="0">A la cola: siguiente</button><button class="btn small ghost" type="button" data-a18in="${esc(p.id)}" data-pos="1">A la cola: al final</button>${p.own ? `<button class="btn small ghost" type="button" data-a18del="${esc(p.id)}">Borrar</button>` : ""}</div>${a18ScriptHTML(p)}</div></details>`; };
  return (list.length ? list.map(row).join("") : `<p class="note">Todo está en tu cola.</p>`) +
    `<div class="card own-f"><h3 class="a-h3">Agrega una pieza tuya</h3><p class="note">Para una parte 2, algo que te pasó esta semana o una tendencia que pasó el filtro.</p><div class="own-g"><label><small>Día</small><select id="ownLane"><option value="L">Lunes · negocios</option><option value="M">Miércoles · tienda o cuerpo</option><option value="D">Domingo · Semana XX</option></select></label><label><small>Serie</small><input id="ownSerie" type="text" maxlength="40" placeholder="Parte 2, Demo gratis…"></label><label class="w"><small>Gancho, como lo dirías</small><textarea id="ownHook" rows="2" maxlength="300" placeholder="La primera frase del video"></textarea></label><label class="w"><small>Escenas, una por línea (opcional)</small><textarea id="ownEsc" rows="3" maxlength="900"></textarea></label></div><button class="btn small" type="button" data-a18own>Agregar a la cola</button></div>`;
}
function a18YTHTML(){
  const base = a18Base(), h = a18Hechos(); const dates = []; let d = a18NextWd(base, 0);
  while (dates.length < 12 && isoDiff(base, d) < 420) { if (a18LastSun(d) && isoDiff(base, d) >= 21) dates.push(d); d = a18Add(d, 7); }
  return `<ol class="yt-l">${A18_YT.map((y, i) => { const dt = dates[i], id = dt ? "c-" + dt.slice(0, 7) : ""; return `<li class="${id && h[id] ? "ok" : ""}"><span class="num">${esc(y[0])}</span><div><b>${dt ? esc(a18Lbl(dt)) + " · " + esc(a18MonthName(dt)) : ""}</b><p>${a18Ph(y[2])}</p><p class="note">${y[3].map(t => `“${a18Ph(t)}”`).join(" · ")}</p><p class="note">Miniatura: ${a18Ph(y[4])}</p></div>${id && h[id] ? `<span class="tag hoy">Publicado</span>` : ""}</li>`; }).join("")}</ol>`;
}
function a18NichoHTML(){
  const n = a18S().nicho || {};
  const score = k => A18_NQ.filter(([q]) => (n[k] || {})[q]).length;
  const legend = `<ul class="bullets">${A18_NQ.map(([q, s2, l]) => `<li><b>${esc(s2)}:</b> ${esc(l)}</li>`).join("")}</ul>`;
  return legend + `<div class="a-tw"><table class="a-t nicho"><thead><tr><th>Pilar</th>${A18_NQ.map(([q, t]) => `<th>${esc(t)}</th>`).join("")}<th>Total</th></tr></thead><tbody>${A18_NP.map(([k, t]) => `<tr><td>${esc(t)}</td>${A18_NQ.map(([q, lab, long]) => `<td><label class="nc"><input type="checkbox" data-nicho="${k}" data-q="${q}" ${(n[k] || {})[q] ? "checked" : ""} aria-label="${esc(t)}: ${esc(lab)}"><span></span></label></td>`).join("")}<td class="num"><b>${score(k)}/4</b></td></tr>`).join("")}</tbody></table></div>` +
    (() => { const top = A18_NP.filter(([k]) => score(k) === 4); return top.length ? `<p class="a-p"><b>Tu intersección hoy:</b> ${top.map(x => esc(x[1])).join(" · ")}. Si se repite el próximo mes, ese pilar toma el lunes y el miércoles.</p>` : `<p class="note">Marca lo que sea cierto hoy, no lo que quisieras. Se revisa el último domingo de cada mes.</p>`; })();
}
function renderA18(){
  const set = (id, html) => { const el = $(id); if (el && !el.contains(document.activeElement)) el.innerHTML = html; };
  set("#a18YearHero", a18YearHTML()); set("#a18PlanHero", a18PlanHeroHTML()); set("#a18F0", a18F0HTML());
  set("#a18Cal", a18CalHTML()); set("#a18Done", a18DoneHTML()); set("#a18Res", a18ResHTML()); set("#a18YTl", a18YTHTML()); set("#a18Nicho", a18NichoHTML());
}
document.addEventListener("toggle", e => { const d = e.target; if (d.matches && d.matches("details[data-key]")) { if (d.open) a18Open.add(d.dataset.key); else a18Open.delete(d.dataset.key); } }, true);
document.addEventListener("change", async e => {
  const t = e.target; if (!t.matches) return;
  if (t.matches("[data-f0]")) { const f = Object.assign({}, a18S().f0 || {}); if (t.checked) f[t.dataset.f0] = true; else delete f[t.dataset.f0]; await a18Save({ f0:f }); }
  else if (t.matches("[data-a18var]")) { const v = Object.assign({}, a18S().var || {}); v[t.dataset.a18var] = t.value; await a18Save({ var:v }); }
  else if (t.matches("[data-a18edit]")) { const ed = Object.assign({}, a18S().edit || {}), id = t.dataset.a18edit, cur = Object.assign({}, ed[id] || {}); cur[t.dataset.f] = t.value.trim(); if (!cur[t.dataset.f]) delete cur[t.dataset.f]; ed[id] = cur; await a18Save({ edit:ed }); toast("Guardado"); }
  else if (t.matches("[data-nicho]")) { const n = JSON.parse(JSON.stringify(a18S().nicho || {})); n[t.dataset.nicho] = n[t.dataset.nicho] || {}; if (t.checked) n[t.dataset.nicho][t.dataset.q] = true; else delete n[t.dataset.nicho][t.dataset.q]; await a18Save({ nicho:n }); }
});
document.addEventListener("click", async e => {
  const c = sel => e.target.closest && e.target.closest(sel);
  let b;
  if ((b = c("[data-a18pub]"))) { const h = Object.assign({}, a18S().hechos || {}); h[b.dataset.a18pub] = today(); await a18Save({ hechos:h }); toast("Publicado · +10 XP. Todavía no. Pero voy."); }
  else if ((b = c("[data-a18undo]"))) { const h = Object.assign({}, a18S().hechos || {}); delete h[b.dataset.a18undo]; delete h[b.dataset.a18undo.replace(/^p/, "")]; await a18Save({ hechos:h }); }
  else if ((b = c("[data-a18mv]"))) { const id = b.dataset.a18mv, all = a18All(), l = all[id].lane, ord = a18Order(), h = a18Hechos(), arr = ord[l].slice(), pend = arr.filter(x => !h[x]), i = pend.indexOf(id), j = i + (+b.dataset.dir);
    if (i < 0 || j < 0 || j >= pend.length) return; const a1 = arr.indexOf(pend[i]), a2 = arr.indexOf(pend[j]); [arr[a1], arr[a2]] = [arr[a2], arr[a1]]; ord[l] = arr; await a18Save({ orden:ord }); }
  else if ((b = c("[data-a18out]"))) { const fu = Object.assign({}, a18S().fuera || {}), ord = a18Order(), id = b.dataset.a18out; fu[id] = true; Object.keys(ord).forEach(l => ord[l] = ord[l].filter(x => x !== id)); await a18Save({ fuera:fu, orden:ord }); toast("Se fue a la reserva. Lo puedes regresar cuando quieras."); }
  else if ((b = c("[data-a18in]"))) { const id = b.dataset.a18in, all = a18All(), l = all[id].lane, fu = Object.assign({}, a18S().fuera || {}), ord = a18Order(), h = a18Hechos(); delete fu[id];
    const arr = ord[l].filter(x => x !== id); if (b.dataset.pos === "0") { const k = arr.findIndex(x => !h[x]); arr.splice(k < 0 ? arr.length : k, 0, id); } else arr.push(id); ord[l] = arr; await a18Save({ fuera:fu, orden:ord }); toast("En tu cola"); }
  else if ((b = c("[data-a18del]"))) { const id = b.dataset.a18del; await a18Save({ extra:(a18S().extra || []).filter(x => x.id !== id) }); }
  else if ((b = c("[data-a18own]"))) { const g = ($("#ownHook").value || "").trim(); if (!g) { $("#ownHook").focus(); return; }
    const lane = $("#ownLane").value, id = "x" + Date.now().toString(36), p = { id, lane, serie:($("#ownSerie").value || "").trim() || "Pieza propia", tit:g.length > 48 ? g.slice(0, 46) + "…" : g, v:[["A", g, "", ""]], esc:($("#ownEsc").value || "").split("\n").map(x => x.trim()).filter(Boolean) };
    const ord = a18Order(); ord[lane] = ord[lane].concat([id]); await a18Save({ extra:(a18S().extra || []).concat([p]), orden:ord }); toast("Agregada al final de tu " + A18_LANE[lane].n.toLowerCase()); }
  else if ((b = c("[data-a18ini]"))) { const v = $("#a18Ini").value; const f = Object.assign({}, a18S().f0 || {}, { inicio:true }); await a18Save({ inicio:v, f0:f }); toast(`Arrancas el ${a18Lbl(v)}. Día 1 de 365.`); }
  else if ((b = c("[data-a18open]"))) { const id = b.dataset.a18open; a18Open.add("q-" + id); if (tab !== "contenido") setTab("contenido"); renderA18(); setTimeout(() => { const el = document.querySelector(`details[data-key="q-${CSS.escape(id)}"]`); if (el) { el.open = true; el.scrollIntoView({ behavior:"smooth", block:"start" }); } }, 80); }
  else if ((b = c("[data-copy]"))) { try { await navigator.clipboard.writeText(b.dataset.copy); toast("Copiado"); } catch { toast("No se pudo copiar"); } }
  else if ((b = c("[data-a18scroll]"))) { const el = $(b.dataset.a18scroll); el && el.scrollIntoView({ behavior:"smooth", block:"start" }); }
  if ((b = c("[data-set]"))) { const k = b.dataset.set; setTimeout(() => { const el = document.getElementById("set-" + k); el && el.scrollIntoView({ behavior:"smooth", block:"start" }); }, 90); }
});

/* ---------- Recetas en prueba y libreta de contracorriente ---------- */
const A18_RECETAS = __RECETAS__;
const A18_Q = [["f","Funciona: vistas, seguidores o clientes"],["a","Atrae a tu cliente ideal"],["d","Disfrutas haciéndola"],["o","Te representa y te sientes orgulloso"]];
const recState = () => (S.perfil || {}).recetas || {};
function recetasHTML(){
  const st = recState();
  return A18_RECETAS.map(r => { const v = st[r.id] || {}, n = A18_Q.filter(([k]) => v[k]).length;
    return `<div class="card rec"><div class="card-head"><h2>${esc(r.n)}</h2><span class="tag ${n === 4 ? "hoy" : ""}">${n}/4</span></div><dl class="rec-d"><div><dt>Tema</dt><dd>${esc(r.t)}</dd></div><div><dt>Formato</dt><dd>${esc(r.f)}</dd></div><div><dt>Puesta en escena</dt><dd>${esc(r.e)}</dd></div><div><dt>Día</dt><dd>${esc(r.dia)}</dd></div></dl><div class="rec-q">${A18_Q.map(([k, l]) => `<label class="rec-c"><input type="checkbox" data-rec="${r.id}" data-q="${k}" ${v[k] ? "checked" : ""}><span>${esc(l)}</span></label>`).join("")}</div></div>`; }).join("");
}
const libList = () => ((S.perfil || {}).libreta) || [];
function libretaHTML(){
  const l = libList();
  return `<div class="lib-in"><label for="libTxt" class="sr-only">Nueva idea a contracorriente</label><input id="libTxt" type="text" maxlength="220" placeholder="Algo que todo tu sector dice y tú no crees…"><button class="btn small" type="button" data-lib-add>Apuntar</button></div>${l.length ? `<ol class="lib-l">${l.map((x, i) => `<li><span>${esc(x.t)}</span><small class="num">${esc(fmtShort(x.d))}</small><button class="btn small ghost" type="button" data-lib-del="${i}" aria-label="Borrar">×</button></li>`).join("")}</ol>` : `<p class="note">Todavía no apuntas ninguna. Empieza haciendo tuya una de las de arriba, si de verdad piensas así.</p>`}`;
}
async function saveLib(l){ await savePerfil({ libreta:l }); const el = $("#libreta"); if (el) el.innerHTML = libretaHTML(); }
function renderA18Extra(){
  const r = $("#a18Rec"); if (r) r.innerHTML = recetasHTML();
  const lb = $("#libreta"); if (lb && !lb.contains(document.activeElement)) lb.innerHTML = libretaHTML();
}
document.addEventListener("change", async e => {
  const t = e.target; if (!t.matches || !t.matches("[data-rec]")) return;
  const st = Object.assign({}, recState()), cur = Object.assign({}, st[t.dataset.rec] || {});
  if (t.checked) cur[t.dataset.q] = true; else delete cur[t.dataset.q];
  st[t.dataset.rec] = cur; await savePerfil({ recetas:st });
  const r = $("#a18Rec"); if (r) r.innerHTML = recetasHTML();
});
document.addEventListener("click", async e => {
  const add = e.target.closest && e.target.closest("[data-lib-add]"), del = e.target.closest && e.target.closest("[data-lib-del]"), own = e.target.closest && e.target.closest("[data-lib-own]");
  if (add){ const inp = $("#libTxt"), v = (inp && inp.value || "").trim(); if (!v){ inp && inp.focus(); return; } await saveLib(libList().concat([{ t:v, d:today() }])); toast("Apuntada en tu libreta"); }
  else if (del){ const l = libList().slice(); l.splice(+del.dataset.libDel, 1); await saveLib(l); }
  else if (own){ const v = own.dataset.libOwn; if (libList().some(x => x.t === v)) { toast("Ya está en tu libreta"); return; } await saveLib(libList().concat([{ t:v, d:today() }])); toast("Ahora es tuya. Cámbiala con tus palabras cuando quieras."); }
});
document.addEventListener("keydown", e => { if (e.key === "Enter" && e.target && e.target.id === "libTxt"){ e.preventDefault(); const b = document.querySelector("[data-lib-add]"); b && b.click(); } });
