const AV = (() => {
  const ok = typeof THREE !== "undefined" && (() => { try { const c = document.createElement("canvas"); return !!(c.getContext("webgl") || c.getContext("experimental-webgl")); } catch { return false; } })();
  if (!ok) {
    $("#stageCanvas").innerHTML = `<div class="fallback3d">Tu navegador no puede mostrar el personaje en 3D, pero todo lo demás funciona.</div>`;
    return { update(){}, mount(){}, celebrate(){} };
  }
  const V2 = (x, y) => new THREE.Vector2(x, y);
  const renderer = new THREE.WebGLRenderer({ antialias:true, alpha:true });
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
  renderer.outputEncoding = THREE.sRGBEncoding;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.12;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const scene = new THREE.Scene();
  scene.fog = new THREE.Fog(0x050506, 8, 17);
  const camera = new THREE.PerspectiveCamera(30, 1, .1, 50);
  // Luz de estudio: principal cálida, relleno frío, contra en el color de acento y un borde blanco
  // entorno de estudio para reflejos (metal, piel, tela)
  { const pm = new THREE.PMREMGenerator(renderer), env = new THREE.Scene();
    env.add(new THREE.Mesh(new THREE.BoxGeometry(24, 14, 24), new THREE.MeshBasicMaterial({ color:0x050506, side:THREE.BackSide })));
    const panel = (w, h, c, k, p) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color:new THREE.Color(c).multiplyScalar(k), side:THREE.DoubleSide })); m.position.set(...p); m.lookAt(0, 1.5, 0); env.add(m); };
    panel(5, 4, 0xfff0e2, 4, [4, 6, 5]); panel(3, 6, 0xbfcaf0, 1.1, [-6, 3, 4]); panel(1.6, 7, 0xd7262e, 4, [-5, 3, -5]); panel(1.6, 7, 0xffffff, 2, [5, 3, -5]); panel(10, 1.4, 0xffffff, 1.2, [0, 9, 0]);
    scene.environment = pm.fromScene(env, .03).texture; pm.dispose(); }
  scene.add(new THREE.HemisphereLight(0xe8e8f0, 0x0b0b0d, .14));
  const key = new THREE.DirectionalLight(0xfff0e2, 1.7); key.position.set(2.6, 4.6, 3.4);
  key.castShadow = true; key.shadow.mapSize.set(1024, 1024); key.shadow.camera.left = -2; key.shadow.camera.right = 2; key.shadow.camera.top = 3.2; key.shadow.camera.bottom = -.6; key.shadow.camera.near = .5; key.shadow.camera.far = 14; key.shadow.bias = -.0008; key.shadow.radius = 4;
  scene.add(key);
  const fill = new THREE.DirectionalLight(0xbfcaf0, .38); fill.position.set(-3.2, 2.2, 3); scene.add(fill);
  const rim = new THREE.DirectionalLight(0xd7262e, 2.4); rim.position.set(-3.4, 3.2, -3.2); scene.add(rim);
  const rim2 = new THREE.DirectionalLight(0xffffff, .9); rim2.position.set(3.4, 2.8, -3.6); scene.add(rim2);
  const face = new THREE.PointLight(0xffe9d6, .35, 4); face.position.set(0, 2.3, 1.8); scene.add(face);

  const world = new THREE.Group(); scene.add(world);
  const glow = (() => { const c = document.createElement("canvas"); c.width = c.height = 256; const x = c.getContext("2d"); const g = x.createRadialGradient(128, 128, 0, 128, 128, 128);
    g.addColorStop(0, "rgba(215,38,46,.24)"); g.addColorStop(.45, "rgba(215,38,46,.07)"); g.addColorStop(1, "rgba(215,38,46,0)"); x.fillStyle = g; x.fillRect(0, 0, 256, 256);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(7, 7), new THREE.MeshBasicMaterial({ map:new THREE.CanvasTexture(c), transparent:true, depthWrite:false, fog:false })); m.position.set(0, 1.7, -3.2); scene.add(m); return m; })();
  const floorGlow = (() => { const c = document.createElement("canvas"); c.width = c.height = 128; const x = c.getContext("2d"); const g = x.createRadialGradient(64, 64, 0, 64, 64, 64);
    g.addColorStop(0, "rgba(255,240,226,.09)"); g.addColorStop(1, "rgba(255,240,226,0)"); x.fillStyle = g; x.fillRect(0, 0, 128, 128);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 2.6), new THREE.MeshBasicMaterial({ map:new THREE.CanvasTexture(c), transparent:true, depthWrite:false })); m.rotation.x = -Math.PI / 2; m.position.y = .03; world.add(m); return m; })();
  const lin = c => new THREE.Color(c).convertSRGBToLinear();
  const std = (c, r = .7, m = 0, e) => new THREE.MeshStandardMaterial({ color:lin(c), roughness:r, metalness:m, emissive: e ? lin(e) : new THREE.Color(0x000000), emissiveIntensity: e ? .35 : 0 });
  // Textura de tela (punto de algodón) para la sudadera y los pants
  const knit = (() => { const c = document.createElement("canvas"); c.width = c.height = 256; const x = c.getContext("2d"); x.fillStyle = "#808080"; x.fillRect(0, 0, 256, 256);
    for (let i = 0; i < 9000; i++) { const v = 110 + Math.random() * 40; x.fillStyle = `rgb(${v},${v},${v})`; x.fillRect(Math.random() * 256, Math.random() * 256, 1.4, 1.4); }
    for (let y = 0; y < 256; y += 3) { x.fillStyle = "rgba(0,0,0,.06)"; x.fillRect(0, y, 256, 1); }
    const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(6, 6); return t; })();
  const hairTex = (() => { const c = document.createElement("canvas"); c.width = 512; c.height = 256; const x = c.getContext("2d"); x.fillStyle = "#777"; x.fillRect(0, 0, 512, 256);
    for (let i = 0; i < 2600; i++) { const v = 60 + Math.random() * 150, X = Math.random() * 512, Y = Math.random() * 256; x.strokeStyle = `rgba(${v},${v},${v},.7)`; x.lineWidth = .6 + Math.random(); x.beginPath(); x.moveTo(X, Y); x.lineTo(X + (Math.random() - .5) * 6, Y + 30 + Math.random() * 90); x.stroke(); }
    const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(4, 1); return t; })();
  const fabric = (c, r = .93) => { const m = std(c, r); m.bumpMap = knit; m.bumpScale = .0025; return m; };
  // Plataforma
  const plat = new THREE.Mesh(new THREE.CylinderGeometry(1.55, 1.7, .22, 72), std(0x0a0a0c, .3, .8)); plat.material.envMapIntensity = .5; plat.position.y = -.11; plat.receiveShadow = true; world.add(plat);
  const platTop = new THREE.Mesh(new THREE.CylinderGeometry(1.5, 1.5, .02, 72), new THREE.MeshLambertMaterial({ color:lin(0x121214) })); platTop.position.y = .01; platTop.receiveShadow = true; world.add(platTop);
  const shadowCatcher = new THREE.Mesh(new THREE.CircleGeometry(1.48, 64), new THREE.ShadowMaterial({ opacity:.55 })); shadowCatcher.rotation.x = -Math.PI / 2; shadowCatcher.position.y = .025; shadowCatcher.receiveShadow = true; world.add(shadowCatcher);
  const ringMat = new THREE.MeshBasicMaterial({ color:0x55555c }); const storyMat = new THREE.MeshBasicMaterial({ color:0xf5f5f7 });
  const ring = new THREE.Mesh(new THREE.TorusGeometry(1.52, .01, 8, 160), ringMat); ring.rotation.x = Math.PI/2; ring.position.y = .022; world.add(ring);
  const storyRing = new THREE.Group(); world.add(storyRing);
  for (let i = 0; i < 12; i++) { const seg = new THREE.Mesh(new THREE.TorusGeometry(1.78, .02, 6, 20, Math.PI*2/12 - .08), storyMat); seg.rotation.x = Math.PI/2; seg.rotation.z = i * Math.PI*2/12; seg.position.y = -.2; storyRing.add(seg); }

  // Formas base
  function taper(rTop, rBot, L, mat, seg = 28){ const p = []; for (let i = 0; i <= 8; i++) { const a = -Math.PI/2 + i/8 * Math.PI/2; p.push(V2(Math.max(.0001, Math.cos(a) * rBot), -L/2 + Math.sin(a) * rBot)); }
    for (let i = 0; i <= 8; i++) { const a = i/8 * Math.PI/2; p.push(V2(Math.max(.0001, Math.cos(a) * rTop), L/2 + Math.sin(a) * rTop)); } return new THREE.Mesh(new THREE.LatheGeometry(p, seg), mat); }
  function lathe(pts, mat, seg = 48, ps = 0, pl = Math.PI * 2){ return new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => V2(r, y)), seg, ps, pl), mat); }
  function rbox(w, h, d, r, mat){ const s = new THREE.Shape(), x = -w/2, y = -h/2; s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r); s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h); s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r); s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y);
    const g = new THREE.ExtrudeGeometry(s, { depth:d, bevelEnabled:true, bevelThickness:Math.min(.012, d / 2), bevelSize:Math.min(.012, r / 2), bevelSegments:3, curveSegments:8 }); g.translate(0, 0, -d/2); return new THREE.Mesh(g, mat); }
  const ell = (r, sx, sy, sz, mat, seg = 28) => { const m = new THREE.Mesh(new THREE.SphereGeometry(r, seg, Math.round(seg * .7)), mat); m.scale.set(sx, sy, sz); return m; };

  let char = null, parts = {}, deco = {};
  let cfgKey = "";
  // Perfil de la sudadera (radio, altura) visto de lado; se aplana al frente con scale.z
  const HOOD = [[0,-.45],[.33,-.45],[.355,-.42],[.35,-.37],[.345,-.26],[.338,-.14],[.35,-.02],[.372,.1],[.392,.2],[.405,.28],[.405,.33],[.385,.37],[.33,.415],[.24,.445],[.15,.46],[.12,.47],[0,.47]];
  const ZS = .66;
  function build(cfg, lvl, items){
    if (char) world.remove(char);
    char = new THREE.Group(); parts = {}; deco = {};
    const has = k => items.includes(k);
    const gold = () => std(0xdcdfe4, .18, .95);
    const accN = cfg.accN || 0xf5f5f7, accM = () => std(accN, .4, .1, accN === 0xf5f5f7 ? null : accN);
    const avLook = (LOOKS[cfg.look] || LOOKS.calle).av;
    const skinC = lin(cfg.piel || SKINS[2]);
    const skin = new THREE.MeshStandardMaterial({ color:skinC, roughness:.56, metalness:0 });
    const skinShade = new THREE.MeshStandardMaterial({ color:skinC.clone().multiplyScalar(.82), roughness:.6 });
    const hair = std(cfg.pelo || HAIRS[0], .78), hairFade = new THREE.MeshStandardMaterial({ color:lin(cfg.pelo || HAIRS[0]).lerp(skinC, .32), roughness:.9 });
    const cloth = fabric(0x0d0d0f), rib = fabric(0x141417, .95), pants = fabric(0x111114, .9);
    const jacketMat = std(0x0e0f13, .42, .12);
    const ink = std(0x0b0b0d, .45), white = std(0xf3f1ec, .38);
    const tee = avLook === "camiseta", shirt = avLook === "camisa", hoodie = avLook === "hoodie" || (!tee && !shirt);
    const front = y => { // distancia del eje al frente de la sudadera a una altura dada (coords del torso)
      let r = .35; for (let i = 0; i < HOOD.length - 1; i++) { const [r1, y1] = HOOD[i], [r2, y2] = HOOD[i+1]; if (y >= y1 && y <= y2) { r = r1 + (r2 - r1) * ((y - y1) / ((y2 - y1) || 1)); break; } } return r * ZS; };

    // ---------- Piernas y tenis ----------
    [-1, 1].forEach(s => {
      const hipP = new THREE.Group(); hipP.position.set(s * .165, 1.02, 0); hipP.rotation.z = s * -.015; char.add(hipP);
      const thigh = taper(.15, .128, .4, pants); thigh.position.y = -.25; thigh.scale.z = .92; hipP.add(thigh);
      const knee = new THREE.Group(); knee.position.y = -.5; hipP.add(knee);
      const kneeCap = ell(.128, 1, .9, .95, pants, 24); kneeCap.position.y = -.01; knee.add(kneeCap);
      const shin = taper(.122, .1, .34, pants); shin.position.y = -.21; knee.add(shin);
      const cuff = new THREE.Mesh(new THREE.TorusGeometry(.092, .026, 10, 28), rib); cuff.rotation.x = Math.PI/2; cuff.position.y = -.42; knee.add(cuff);
      const sock = taper(.07, .07, .04, white, 20); sock.position.y = -.455; knee.add(sock);
      // tenis
      const shoe = new THREE.Group(); shoe.position.set(0, -.5, .045); knee.add(shoe);
      const premium = has("tenis");
      const soleM = std(premium ? 0xf6f3ec : 0xefece6, .5);
      const upperM = premium ? new THREE.MeshPhysicalMaterial({ color:lin(0xf7f5f0), roughness:.32, clearcoat:.6, clearcoatRoughness:.3 }) : std(0xf2f0ea, .45);
      const sole = rbox(.15, .3, .05, .07, soleM); sole.rotation.x = -Math.PI/2; sole.position.y = -.012; shoe.add(sole);
      const upper = ell(.1, .78, .62, 1.42, upperM); upper.position.set(0, .05, .015); shoe.add(upper);
      const toe = ell(.075, .95, .55, 1, upperM); toe.position.set(0, .03, .105); shoe.add(toe);
      const heel = ell(.07, 1, .9, .8, upperM); heel.position.set(0, .055, -.085); shoe.add(heel);
      const tongue = rbox(.07, .07, .02, .02, ink); tongue.position.set(0, .1, .045); tongue.rotation.x = -.6; shoe.add(tongue);
      [0, 1, 2].forEach(i => { const l = new THREE.Mesh(new THREE.BoxGeometry(.06, .007, .007), ink); l.position.set(0, .095 - i * .012, .05 + i * .02); l.rotation.x = -.6; shoe.add(l); });
      const swoosh = new THREE.Mesh(new THREE.TorusGeometry(.055, .007, 6, 20, Math.PI * .8), premium ? gold() : ink); swoosh.position.set(s * .078, .045, -.005); swoosh.rotation.set(0, Math.PI/2, Math.PI * .1); shoe.add(swoosh);
      if (premium) { const glow = new THREE.Mesh(new THREE.TorusGeometry(.13, .006, 6, 40), gold()); glow.scale.set(.62, 1.15, 1); glow.rotation.x = Math.PI/2; glow.position.y = .015; shoe.add(glow); }
    });

    // ---------- Torso ----------
    const torso = new THREE.Group(); torso.position.y = 1.47; char.add(torso); parts.torso = torso;
    const bodyMat = tee ? cloth : shirt ? fabric(0x101013, .85) : cloth;
    const body = lathe(HOOD, bodyMat, 56); body.scale.z = ZS; torso.add(body);
    const hem = new THREE.Mesh(new THREE.TorusGeometry(.348, .032, 10, 56), rib); hem.rotation.x = Math.PI/2; hem.scale.y = ZS; hem.position.y = -.415; torso.add(hem);
    if (hoodie) {
      // capucha caída sobre la espalda y cuello
      const hoodBack = ell(.24, 1.08, .62, .72, cloth); hoodBack.position.set(0, .4, -.18); hoodBack.rotation.x = .35; torso.add(hoodBack);
      const hoodRim = new THREE.Mesh(new THREE.TorusGeometry(.165, .05, 14, 40), cloth); hoodRim.rotation.x = Math.PI/2 - .32; hoodRim.position.set(0, .47, -.01); hoodRim.scale.set(1, 1.15, 1); torso.add(hoodRim);
      const inner = new THREE.Mesh(new THREE.CircleGeometry(.14, 28), std(0x060607, 1)); inner.rotation.x = -Math.PI/2 + .32; inner.position.set(0, .475, -.02); torso.add(inner);
      if (!has("bomber")) {
        const pocket = rbox(.4, .17, .018, .05, rib); pocket.position.set(0, -.22, front(-.22) + .008); torso.add(pocket);
        const seam = new THREE.Mesh(new THREE.BoxGeometry(.4, .006, .004), std(0x050506, 1)); seam.position.set(0, -.135, front(-.135) + .01); torso.add(seam);
        [-.065, .065].forEach(x => { const cord = taper(.008, .008, .18, accM(), 8); cord.position.set(x, .3, front(.3) + .012); cord.rotation.x = .12; torso.add(cord);
          const tip = taper(.011, .011, .03, accM(), 8); tip.position.set(x, .195, front(.2) + .02); torso.add(tip);
          const eye = new THREE.Mesh(new THREE.TorusGeometry(.012, .004, 6, 14), gold()); eye.position.set(x, .405, front(.4) + .004); torso.add(eye); });
      }
    }
    if (tee) { const collar = new THREE.Mesh(new THREE.TorusGeometry(.135, .02, 10, 36), rib); collar.rotation.x = Math.PI/2 - .2; collar.position.set(0, .455, .02); torso.add(collar); }
    if (shirt) {
      [-1, 1].forEach(s => { const c = rbox(.13, .06, .012, .02, fabric(0x16161a, .8)); c.position.set(s * .075, .43, .14); c.rotation.set(-.9, s * .35, s * .55); torso.add(c); });
      if (!has("bomber")) { const pl = new THREE.Mesh(new THREE.BoxGeometry(.035, .78, .008), fabric(0x17171b, .8)); pl.position.set(0, .0, front(0) + .005); torso.add(pl);
        [.3, .15, 0, -.15, -.3].forEach(y => { const b = new THREE.Mesh(new THREE.CylinderGeometry(.011, .011, .006, 12), std(0x2e2e33, .35, .3)); b.rotation.x = Math.PI/2; b.position.set(0, y, front(y) + .012); torso.add(b); }); }
    }
    // monograma
    { const ini = String(cfg.ini || "IC").slice(0, 2), mc = document.createElement("canvas"); mc.width = 128; mc.height = 96; const x = mc.getContext("2d");
      x.clearRect(0, 0, 128, 96); x.fillStyle = "#f5f5f7"; x.font = "800 62px Inter Tight, Arial, sans-serif"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(ini, 64, 52);
      const mono = new THREE.Mesh(new THREE.PlaneGeometry(.11, .085), new THREE.MeshBasicMaterial({ map:new THREE.CanvasTexture(mc), transparent:true }));
      mono.position.set(.15, .19, front(.19) + (has("bomber") ? .04 : .006)); mono.rotation.y = .2; torso.add(mono); }
    if (has("bomber")) {
      const jm = jacketMat.clone(); jm.side = THREE.DoubleSide;
      const shellPts = HOOD.map(([r, y]) => [r === 0 ? 0 : r + .035, y * 1.01]);
      const shell = lathe(shellPts, jm, 56, Math.PI/2 + .2, Math.PI * 2 - .4); shell.scale.z = ZS * 1.06; torso.add(shell);
      const ribJ = std(0x15171c, .85);
      const hemJ = new THREE.Mesh(new THREE.TorusGeometry(.385, .04, 10, 48), ribJ); hemJ.rotation.x = Math.PI/2; hemJ.scale.y = ZS * 1.06; hemJ.position.y = -.43; torso.add(hemJ);
      const collar = new THREE.Mesh(new THREE.TorusGeometry(.175, .045, 10, 36), ribJ); collar.rotation.x = Math.PI/2 - .25; collar.position.set(0, .47, 0); torso.add(collar);
      const stripe = new THREE.Mesh(new THREE.TorusGeometry(.176, .01, 6, 36), gold()); stripe.rotation.x = Math.PI/2 - .25; stripe.position.set(0, .5, 0); torso.add(stripe);
      [-1, 1].forEach(s => { const z = new THREE.Mesh(new THREE.BoxGeometry(.012, .82, .012), gold()); z.position.set(s * .075, .02, front(0) + .045); torso.add(z); });
    }
    if (has("mic")) { const m = new THREE.Group(); const body2 = taper(.018, .018, .035, ink, 12); body2.rotation.x = Math.PI / 2; m.add(body2); const grill = ell(.02, 1, 1, 1, std(0x2a2d33, .5, .5), 12); grill.position.z = .03; m.add(grill); const clip = new THREE.Mesh(new THREE.BoxGeometry(.02, .04, .005), gold()); clip.position.set(0, .01, -.02); m.add(clip); m.position.set(-.14, .26, front(.26) + .02); torso.add(m); }
    if (has("audifonos")) { const hm = std(0x16181d, .32, .5); const band = new THREE.Mesh(new THREE.TorusGeometry(.17, .022, 8, 40, Math.PI * 1.25), hm); band.rotation.set(Math.PI / 2 - .55, 0, -Math.PI * .125 + Math.PI); band.position.set(0, .48, .04); torso.add(band);
      [-1, 1].forEach(s => { const cup = taper(.07, .07, .03, hm, 24); cup.rotation.z = Math.PI / 2; cup.position.set(s * .165, .44, .12); torso.add(cup); const rimg = new THREE.Mesh(new THREE.TorusGeometry(.07, .008, 6, 24), gold()); rimg.rotation.y = Math.PI / 2; rimg.position.set(s * .2, .44, .12); torso.add(rimg); }); }
    if (has("mochila")) { const bagM = fabric(0x22252b, .8); const bag = rbox(.48, .56, .2, .08, bagM); bag.position.set(0, .05, -.38); torso.add(bag); const pk = rbox(.34, .2, .07, .05, bagM); pk.position.set(0, -.1, -.5); torso.add(pk); const zip = new THREE.Mesh(new THREE.BoxGeometry(.34, .01, .01), gold()); zip.position.set(0, .02, -.54); torso.add(zip);
      [-1, 1].forEach(s => { const strap = new THREE.Mesh(new THREE.TorusGeometry(.3, .022, 8, 24, Math.PI * .95), bagM); strap.rotation.set(0, Math.PI / 2, Math.PI * .05); strap.scale.set(1, 1.15, 1); strap.position.set(s * .2, .12, -.02); torso.add(strap); }); }

    // ---------- Brazos ----------
    const mkArm = side => {
      const pivot = new THREE.Group(); pivot.position.set(side * (has("bomber") ? .43 : .405), .3, -.01);
      const capM = has("bomber") ? jacketMat : cloth;
      const delt = ell(.12, 1, .9, .95, capM); delt.position.y = -.02; pivot.add(delt);
      if (tee && !has("bomber")) { const sl = taper(.125, .118, .16, cloth); sl.position.y = -.12; pivot.add(sl); const up = taper(.082, .072, .24, skin); up.position.y = -.3; pivot.add(up); }
      else { const up = taper(.112, .1, .3, has("bomber") ? jacketMat : (shirt ? fabric(0x101013, .85) : cloth)); up.position.y = -.2; pivot.add(up); }
      const elbow = new THREE.Group(); elbow.position.y = -.4; pivot.add(elbow);
      if (tee && !has("bomber")) { const fa = taper(.07, .056, .3, skin); fa.position.y = -.17; elbow.add(fa); }
      else { const fa = taper(.1, .088, .28, has("bomber") ? jacketMat : (shirt ? fabric(0x101013, .85) : cloth)); fa.position.y = -.15; elbow.add(fa);
        const cuff = new THREE.Mesh(new THREE.TorusGeometry(.075, .024, 10, 24), has("bomber") ? std(0x15171c, .85) : rib); cuff.rotation.x = Math.PI / 2; cuff.position.y = -.31; elbow.add(cuff);
        const wrist = taper(.05, .05, .04, skin, 16); wrist.position.y = -.34; elbow.add(wrist); }
      const hand = new THREE.Group(); hand.position.y = -.41; elbow.add(hand);
      const palm = ell(.062, .82, 1.1, .5, skin, 20); hand.add(palm);
      const fingers = ell(.055, .78, .9, .48, skin, 20); fingers.position.set(0, -.06, .006); hand.add(fingers);
      const thumb = taper(.02, .018, .05, skin, 12); thumb.position.set(side * -.04, -.01, .03); thumb.rotation.set(.4, 0, side * .6); hand.add(thumb);
      pivot.rotation.z = side * .1; elbow.rotation.x = -.12;
      torso.add(pivot); pivot.userData = { elbow, hand }; return pivot; };
    parts.armL = mkArm(-1); parts.armR = mkArm(1);
    if (has("reloj")) { const el = parts.armL.userData.elbow; const band = new THREE.Mesh(new THREE.TorusGeometry(.055, .016, 8, 28), gold()); band.rotation.x = Math.PI / 2; band.position.y = -.345; el.add(band); const faceW = taper(.035, .035, .008, std(0x0b0c0f, .15, .6), 24); faceW.rotation.z = Math.PI / 2; faceW.position.set(-.058, -.345, 0); el.add(faceW); }

    // ---------- Cabeza ----------
    const head = new THREE.Group(); head.position.y = 2.2; char.add(head); parts.head = head;
    const neck = taper(.072, .08, .16, skin, 24); neck.position.y = -.25; head.add(neck);
    const neckShade = new THREE.Mesh(new THREE.CircleGeometry(.075, 20), skinShade); neckShade.position.set(0, -.2, .07); neckShade.rotation.x = -.2; head.add(neckShade);
    const skull = ell(.24, 1, 1.12, 1.07, skin, 48); skull.position.y = .03; head.add(skull);
    const jaw = ell(.18, 1, .78, .98, skin, 40); jaw.position.set(0, -.095, .02); head.add(jaw);
    const chin = ell(.062, 1.25, .72, .8, skin, 20); chin.position.set(0, -.185, .125); head.add(chin);
    [-1, 1].forEach(s => {
      const ear = ell(.056, .42, 1, .72, skin, 18); ear.position.set(s * .244, -.01, -.01); ear.rotation.y = s * .35; head.add(ear);
      const earIn = ell(.03, .22, .68, .45, skinShade, 12); earIn.position.set(s * .259, -.01, .002); earIn.rotation.y = s * .35; head.add(earIn);
      const sclera = ell(.034, 1.15, .82, .45, white, 20); sclera.position.set(s * .085, .025, .232); head.add(sclera);
      const iris = ell(.02, 1, 1, .4, std(0x2a1a10, .3), 16); iris.position.set(s * .085, .024, .246); head.add(iris);
      const pupil = ell(.01, 1, 1, .3, std(0x050505, .2), 12); pupil.position.set(s * .085, .024, .252); head.add(pupil);
      const glint = ell(.0055, 1, 1, 1, new THREE.MeshBasicMaterial({ color:0xffffff }), 8); glint.position.set(s * .085 + .008, .032, .256); head.add(glint);
      const lid = ell(.036, 1.2, .42, .5, skinShade, 18); lid.position.set(s * .085, .05, .23); head.add(lid);
      const brow = rbox(.072, .013, .016, .006, hair); brow.position.set(s * .088, .082, .238); brow.rotation.set(-.15, s * .2, s * -.1); head.add(brow);
    });
    const noseBridge = ell(.022, .9, 1.6, .9, skin, 14); noseBridge.position.set(0, -.005, .255); head.add(noseBridge);
    const nose = ell(.03, 1.05, .8, .95, skin, 18); nose.position.set(0, -.048, .262); head.add(nose);
    [-1, 1].forEach(s => { const n = ell(.012, 1, .7, .7, skinShade, 10); n.position.set(s * .016, -.06, .268); head.add(n); });
    const lips = ell(.03, 1.65, .36, .5, new THREE.MeshStandardMaterial({ color:skinC.clone().multiplyScalar(.62), roughness:.45 }), 18); lips.position.set(0, -.115, .233); head.add(lips);
    const mouthLine = new THREE.Mesh(new THREE.TorusGeometry(.04, .0035, 6, 20, Math.PI * .8), std(0x3a221a, .6)); mouthLine.position.set(0, -.104, .246); mouthLine.rotation.z = Math.PI + Math.PI * .1; head.add(mouthLine);
    if (has("lentes")) { const lm = std(0x08090b, .12, .7);
      [-1, 1].forEach(s => { const frame = rbox(.075, .052, .008, .02, lm); frame.position.set(s * .086, .025, .268); head.add(frame);
        const lens = rbox(.064, .042, .004, .016, new THREE.MeshStandardMaterial({ color:lin(0x111316), roughness:.05, metalness:.6, transparent:true, opacity:.72 })); lens.position.set(s * .086, .025, .272); head.add(lens);
        const arm = new THREE.Mesh(new THREE.BoxGeometry(.008, .008, .24), lm); arm.position.set(s * .128, .035, .15); arm.rotation.y = s * -.12; head.add(arm); });
      const bridge = new THREE.Mesh(new THREE.BoxGeometry(.03, .007, .007), gold()); bridge.position.set(0, .04, .27); head.add(bridge); }
    // ---------- Cabello ----------
    const estilo = cfg.estilo || "corto";
    const HS = [1.03, 1.15, 1.1], buzz = estilo === "rapado", vol = estilo === "volumen" ? 1.55 : 1;
    const hc = lin(cfg.pelo || HAIRS[0]);
    // degradado: del color del pelo arriba a casi piel en la nuca y sobre las orejas
    { const L = 1.62, g = new THREE.SphereGeometry(.247, 64, 36, 0, Math.PI * 2, 0, L), cols = [], p = g.attributes.position;
      for (let k = 0; k < p.count; k++) { const a = Math.acos(THREE.MathUtils.clamp(p.getY(k) / .247, -1, 1)); const f = THREE.MathUtils.smoothstep(a, buzz ? .6 : .9, L); const c = hc.clone().lerp(skinC, f * .62); cols.push(c.r, c.g, c.b); }
      g.setAttribute("color", new THREE.Float32BufferAttribute(cols, 3));
      const fm = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ vertexColors:true, roughness:.92, bumpMap:hairTex, bumpScale:.002 }));
      fm.scale.set(HS[0] * 1.004, HS[1], HS[2] * 1.004); fm.position.y = .045; fm.rotation.x = -.72; head.add(fm); }
    [-1, 1].forEach(s2 => { const sb = rbox(.02, .06, .018, .008, hairFade); sb.position.set(s2 * .239, .025, .06); sb.rotation.y = s2 * .5; head.add(sb); });
    if (!buzz) {
      // capa de arriba con volumen, textura de mechones y flequillo con puntas
      const R = .25, L = Math.PI * .5, g = new THREE.SphereGeometry(R, 120, 56, 0, Math.PI * 2, 0, L), p = g.attributes.position, v = new THREE.Vector3();
      for (let k = 0; k < p.count; k++) { v.fromBufferAttribute(p, k); const n = v.clone().normalize();
        const a = Math.acos(THREE.MathUtils.clamp(n.y, -1, 1)), phi = Math.atan2(n.x, n.z), fr = Math.max(0, Math.cos(phi));
        const edge = THREE.MathUtils.smoothstep(a, L - .42, L);
        let d = .012 + .03 * vol * Math.pow(Math.max(0, Math.cos(a * 1.15)), 1.4) * (.55 + .45 * fr);
        d += .009 * vol * Math.sin(phi * 13 + a * 6) * Math.sin(a * 10 + phi * 2) * (1 - edge * .5);
        d += edge * fr * .012 * vol;
        v.copy(n).multiplyScalar(R + d);
        v.y -= edge * (.018 + fr * .035 * (.55 + .45 * Math.sin(phi * 15 + 1.2))) ;
        v.z += edge * fr * .02;
        p.setXYZ(k, v.x, v.y, v.z); }
      g.computeVertexNormals();
      const top = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color:hc, roughness:.8, bumpMap:hairTex, bumpScale:.0028, side:THREE.DoubleSide }));
      top.scale.set(...HS); top.position.y = .045; top.rotation.x = -.46; head.add(top);
    }
    // nivel 2: celular en la mano
    if (lvl >= 2) { const phone = new THREE.Group(); const caseM = std(0x0c0d10, .3, .5); phone.add(rbox(.075, .155, .009, .012, caseM)); const scr = new THREE.Mesh(new THREE.PlaneGeometry(.066, .145), new THREE.MeshBasicMaterial({ color:0x9fb3d4 })); scr.position.z = -.006; scr.rotation.y = Math.PI; phone.add(scr);
      const camB = rbox(.03, .03, .004, .008, std(0x1a1b20, .2, .6)); camB.position.set(-.017, .052, .007); phone.add(camB);
      parts.armR.rotation.x = -.12; parts.armR.userData.elbow.rotation.x = -1.3; phone.position.set(0, -.07, .045); phone.rotation.set(-.2, Math.PI, 0); parts.armR.userData.hand.add(phone); }
    // nivel 3: ideas en órbita
    if (lvl >= 3) { deco.orbit = new THREE.Group(); deco.orbit.position.y = 1.55; for (let i = 0; i < 3; i++) { const cube = new THREE.Mesh(new THREE.OctahedronGeometry(.09), gold()); const a = i/3 * Math.PI*2; cube.position.set(Math.cos(a)*1.05, Math.sin(a*2)*.15, Math.sin(a)*1.05); deco.orbit.add(cube); } char.add(deco.orbit); }
    // nivel 4: cadena
    if (lvl >= 4) { const chain = new THREE.Mesh(new THREE.TorusGeometry(.13, .011, 8, 48), gold()); chain.position.set(0, .4, .065); chain.rotation.x = Math.PI/2 - .55; torso.add(chain);
      const pend = rbox(.035, .045, .008, .008, gold()); pend.position.set(0, .29, front(.29) + .014); torso.add(pend); }
    // nivel 5: halo y aura
    if (lvl >= 5) { deco.halo = new THREE.Mesh(new THREE.TorusGeometry(.26, .018, 10, 56), new THREE.MeshBasicMaterial({ color:0xffffff })); deco.halo.rotation.x = Math.PI/2; deco.halo.position.y = 2.72; char.add(deco.halo);
      const n = lvl >= 6 ? 420 : 220, pos = new Float32Array(n*3); for (let i = 0; i < n; i++) { const a = Math.random()*Math.PI*2, r = .7 + Math.random()*.7; pos[i*3] = Math.cos(a)*r; pos[i*3+1] = Math.random()*2.8; pos[i*3+2] = Math.sin(a)*r; }
      const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(pos, 3));
      deco.aura = new THREE.Points(g, new THREE.PointsMaterial({ color:accN, size:.03, transparent:true, opacity:.7, depthWrite:false })); char.add(deco.aura); }
    if (has("laptop")) { const lp = new THREE.Group(); const alu = std(0x2b2e35, .3, .85); const base = rbox(.5, .34, .022, .02, alu); base.rotation.x = -Math.PI / 2; lp.add(base);
      const scrG = new THREE.Group(); scrG.position.set(0, .012, -.17); scrG.rotation.x = -.35; const lid = rbox(.5, .33, .016, .02, alu); lid.position.y = .165; scrG.add(lid);
      const glow = new THREE.Mesh(new THREE.PlaneGeometry(.46, .29), new THREE.MeshBasicMaterial({ color:0x111827 })); glow.position.set(0, .165, .01); scrG.add(glow);
      [[.12,.23,.3],[.1,.19,.22],[.14,.15,.26],[.08,.11,.18]].forEach(([x, y, w]) => { const bar = new THREE.Mesh(new THREE.PlaneGeometry(w, .018), new THREE.MeshBasicMaterial({ color:accN })); bar.position.set(-.2 + w / 2, y, .011); scrG.add(bar); });
      lp.add(scrG); lp.position.set(1.02, 1.05, .25); lp.rotation.y = -.55; deco.laptop = lp; char.add(lp); }
    if (has("aro")) { const rg = new THREE.Group(); const lightRing = new THREE.Mesh(new THREE.TorusGeometry(.8, .04, 12, 80), new THREE.MeshBasicMaterial({ color:0xffffff })); rg.add(lightRing);
      const pole = taper(.018, .018, 1.0, std(0x1b1e24, .4, .7), 10); pole.position.y = -1.3; rg.add(pole);
      const foot = new THREE.Mesh(new THREE.ConeGeometry(.16, .12, 3), std(0x1b1e24, .4, .7)); foot.position.y = -1.78; rg.add(foot);
      rg.position.set(0, 1.78, -.95); char.add(rg); const pl = new THREE.PointLight(0xffffff, .3, 2.6); pl.position.set(0, 1.9, -.8); char.add(pl); }
    if (has("monedas")) { deco.coins = new THREE.Group(); for (let i = 0; i < 7; i++) { const c = new THREE.Mesh(new THREE.CylinderGeometry(.075, .075, .018, 28), gold()); const a = i / 7 * Math.PI * 2; c.position.set(Math.cos(a) * .9, .45 + (i % 4) * .5, Math.sin(a) * .9); c.rotation.x = Math.PI / 2; c.rotation.z = a; deco.coins.add(c); } char.add(deco.coins); }
    if (has("placa")) { const cv2 = document.createElement("canvas"); cv2.width = 256; cv2.height = 320; const x = cv2.getContext("2d"); x.fillStyle = "#0d0f13"; x.fillRect(0, 0, 256, 320); x.strokeStyle = "#f5f5f7"; x.lineWidth = 6; x.strokeRect(18, 18, 220, 284); x.fillStyle = "#f5f5f7"; x.textAlign = "center"; x.font = "800 86px Inter Tight, Arial Black, sans-serif"; x.fillText("100K", 128, 180); x.font = "600 26px Arial, sans-serif"; x.fillText("VISTAS", 128, 232);
      const pq = new THREE.Group(); const frame = rbox(.44, .54, .04, .02, gold()); pq.add(frame); const faceP = new THREE.Mesh(new THREE.PlaneGeometry(.38, .48), new THREE.MeshBasicMaterial({ map:new THREE.CanvasTexture(cv2) })); faceP.position.z = .036; pq.add(faceP);
      pq.position.set(-1.02, 1.45, .15); pq.rotation.y = .5; deco.placa = pq; char.add(pq); }
    if (has("burbujas")) { deco.bubbles = []; [[-.72, 2.3, .15, accN], [.74, 2.45, .05, 0x9a9aa2], [-.38, 2.8, -.25, 0xf2f2f2]].forEach(([x, y, z, c], i) => { const b = new THREE.Group(); const m = std(c, .4, .2); const bodyB = ell(.12, 1.35, .85, .45, m, 20); b.add(bodyB);
        [-.06, 0, .06].forEach(dx => { const dot = ell(.014, 1, 1, 1, new THREE.MeshBasicMaterial({ color:0x0b0c0f }), 8); dot.position.set(dx, 0, .055); b.add(dot); });
        const tail = new THREE.Mesh(new THREE.ConeGeometry(.04, .09, 8), m); tail.position.set(i % 2 ? .08 : -.08, -.1, 0); tail.rotation.z = Math.PI + (i % 2 ? -.5 : .5); b.add(tail);
        b.position.set(x, y, z); b.userData = { y, ph:i * 1.7 }; deco.bubbles.push(b); char.add(b); }); }
    char.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = false; } });
    world.add(char);
    // plataforma y luz según nivel y acento
    ringMat.color.set(lvl >= 2 ? accN : 0x55555c); storyMat.color.set(accN);
    rim.color.set(accN === 0xf5f5f7 ? 0x9aa3b5 : accN); rim.intensity = accN === 0xf5f5f7 ? 1.6 : 2.4;
    glow.material.color.set(accN === 0xf5f5f7 ? 0x8890a0 : 0xffffff); storyRing.visible = lvl >= 4;
    platTop.material.color.copy(lin(lvl >= 6 ? 0x1c1c20 : 0x101012));
    platTop.material.emissive = lin(lvl >= 6 ? accN : 0x000000); platTop.material.emissiveIntensity = lvl >= 6 ? .08 : 0;
  }
  // Montaje y tamaño
  let host = null, mode = "full";
  function mount(el, m){ if (!el) return; host = el; mode = m; el.appendChild(renderer.domElement); resize(); }
  function resize(){ if (!host) return; const w = host.clientWidth || 300, h = host.clientHeight || 300; renderer.setSize(w, h, false); camera.aspect = w / h;
    if (mode === "bust") { camera.fov = 24; camera.position.set(0, 2.18, 3.9); camera.lookAt(0, 2.02, 0); }
    else { camera.fov = 30; const far = (w < 520 ? 7.1 : 6.0) + (host.id === "homeCanvas" ? .8 : 0); camera.position.set(0, 2.0, far); camera.lookAt(0, 1.3, 0); }
    camera.updateProjectionMatrix(); }
  addEventListener("resize", resize);
  if ("ResizeObserver" in window) { const ro = new ResizeObserver(resize); [$("#stage"), $("#homeStage"), $("#marcaStage")].forEach(el => el && ro.observe(el)); }
  // Arrastre para girar
  let rotY = -.35, vel = 0, drag = false, lastX = 0, idle = 0;
  const cv = renderer.domElement;
  cv.addEventListener("pointerdown", e => { if (mode !== "full") return; drag = true; lastX = e.clientX; cv.setPointerCapture(e.pointerId); cv.style.cursor = "grabbing"; });
  cv.addEventListener("pointermove", e => { if (!drag) return; const dx = e.clientX - lastX; lastX = e.clientX; vel = dx * .01; rotY += vel; idle = 0; });
  const end = () => { drag = false; cv.style.cursor = "grab"; };
  cv.addEventListener("pointerup", end); cv.addEventListener("pointercancel", end);
  // Celebración
  let jump = 0, burst = null;
  function celebrate(){ jump = 1; if (burst) scene.remove(burst);
    const n = 160, pos = new Float32Array(n*3), v = []; for (let i = 0; i < n; i++) { pos[i*3] = 0; pos[i*3+1] = 1.6; pos[i*3+2] = 0; v.push([(Math.random()-.5)*.08, Math.random()*.09+.02, (Math.random()-.5)*.08]); }
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(pos, 3));
    burst = new THREE.Points(g, new THREE.PointsMaterial({ color:ACCN(), size:.05, transparent:true, opacity:1 })); burst.userData = { v, life:1 }; scene.add(burst); }
  // Animación
  const clock = new THREE.Clock();
  function loop(){
    requestAnimationFrame(loop);
    if (document.hidden || !host) return;
    const dt = Math.min(clock.getDelta(), .05), t = clock.elapsedTime;
    if (!drag) { vel *= .94; rotY += vel; idle += dt; if (!reduced && idle > 2.5) rotY += Math.sin(t * .35) * .0025; }
    world.rotation.y = mode === "bust" ? Math.sin(t*.5)*.25 : rotY;
    if (char && !reduced) {
      parts.torso.scale.y = 1 + Math.sin(t*2) * .008; parts.torso.rotation.z = Math.sin(t * .8) * .012;
      parts.head.rotation.y = Math.sin(t*.7) * .18; parts.head.rotation.x = Math.sin(t*.9) * .035;
      parts.armL.rotation.x = Math.sin(t*1.3) * .05;
      if (deco.orbit) deco.orbit.rotation.y = t * .6;
      if (deco.halo) deco.halo.position.y = 2.72 + Math.sin(t*1.6) * .04;
      if (deco.aura) deco.aura.rotation.y = -t * .15;
      if (deco.laptop) deco.laptop.position.y = 1.05 + Math.sin(t * 1.2) * .05;
      if (deco.placa) { deco.placa.position.y = 1.45 + Math.sin(t * 1.1 + 1) * .05; deco.placa.rotation.y = .5 + Math.sin(t * .6) * .12; }
      if (deco.coins) { deco.coins.rotation.y = -t * .45; deco.coins.children.forEach((c, i) => c.rotation.y = t * 2 + i); }
      if (deco.bubbles) deco.bubbles.forEach(b => b.position.y = b.userData.y + Math.sin(t * 1.4 + b.userData.ph) * .06);
      char.position.y = Math.max(0, Math.sin(jump * Math.PI)) * .6; if (jump > 0) jump = Math.max(0, jump - dt * 1.4);
    }
    if (burst) { const p = burst.geometry.attributes.position.array; burst.userData.v.forEach((v, i) => { p[i*3] += v[0]; p[i*3+1] += v[1]; p[i*3+2] += v[2]; v[1] -= .002; });
      burst.geometry.attributes.position.needsUpdate = true; burst.userData.life -= dt * .5; burst.material.opacity = Math.max(0, burst.userData.life); if (burst.userData.life <= 0) { scene.remove(burst); burst = null; } }
    renderer.render(scene, camera);
  }
  loop();
  return {
    update(cfg, lvl, items = []){ const k = JSON.stringify([cfg.piel, cfg.pelo, cfg.estilo, cfg.look, cfg.accN, cfg.ini, lvl, items.slice().sort()]); if (k !== cfgKey) { cfgKey = k; build(cfg, lvl, items); } },
    mount, celebrate, view(v){ rotY = v; vel = 0; idle = 0; }
  };
})();
