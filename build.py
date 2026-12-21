import re, json, markdown, html as _html
from content2 import *
import content3 as c3
import grabar as gb

SRC = open('/home/claude/app/index.html', encoding='utf-8').read()
MAIN = open('/home/claude/app/main.md', encoding='utf-8').read()
PERF = open('/home/claude/app/perfiles.md', encoding='utf-8').read()
GOPRO = [
 ('| Equipo | Sony ZV-1M2 y GoPro |', '| Equipo | Sony ZV-1M2, iPhone 15 Pro Max, 2 LEDs con filtros y tripiés |'),
 ('GoPro en el pecho con tu voz encima', 'cámara en el pecho (punto de vista) con su voz encima'),
 ('(GoPro en el pecho)', '(punto de vista, con el iPhone)'),
 ('ZV en mano y GoPro', 'ZV-1M2 e iPhone'),
 ('GoPro en el pecho y grabación de pantalla', 'iPhone en mano y grabación de pantalla'),
 ('ZV-1M2 en mano y GoPro', 'ZV-1M2 o iPhone en mano'),
 ('GoPro en el pecho para el trabajo y la calle', 'iPhone 15 Pro Max para el trabajo y la calle (Modo Acción)'),
 ('; GoPro de recurso', '; iPhone de recurso'),
 ('## Dirección audiovisual con Sony ZV-1M2 y GoPro', '## Dirección audiovisual con Sony ZV-1M2 e iPhone 15 Pro Max'),
 ('la GoPro para punto de vista, gym y movimiento, y luz de ventana', 'el iPhone 15 Pro Max para punto de vista, calle, gym y movimiento, tus dos LEDs y la luz de ventana'),
 ('| GoPro | Punto de vista al entrar a un negocio, gym, timelapse de trabajo, tomas en el coche o caminando | Lente lineal (sin efecto ojo de pez, se ve más premium); 60 fps para el gym |',
  '| iPhone 15 Pro Max | Punto de vista al entrar a un negocio, gym, timelapse de trabajo, tomas desde arriba, caminando | Modo Acción para caminar; 4K a 30; lente 2x para la cara; cámara lenta a 120 cuadros en el gym; Video HDR apagado |'),
 ('| Celular | Grabación de pantalla, historias del día, voz en off |', '| iPhone también | Grabación de pantalla, historias del día, voz en off |'),
 ('GoPro en el pecho o en la cabeza', 'iPhone a la altura del pecho'),
 ('timelapse con la GoPro', 'timelapse con el iPhone en tripié'),
 ('GoPro en el piso en ángulo bajo', 'iPhone en el piso en ángulo bajo'),
 ('con la GoPro', 'con el iPhone'),
 ('timelapse de GoPro', 'timelapse con el iPhone'),
 ('tu GoPro en el pecho', 'tu iPhone a la altura del pecho'),
]
for a, b in GOPRO:
    MAIN = MAIN.replace(a, b); PERF = PERF.replace(a, b)
assert 'GoPro' not in MAIN + PERF, [l for l in (MAIN + PERF).split(chr(10)) if 'GoPro' in l]

def sections(md, level=2):
    mark = '#' * level + ' '
    out, cur, buf, intro = {}, None, [], []
    for line in md.split('\n'):
        if line.startswith(mark):
            if cur is not None:
                out[cur] = '\n'.join(buf).strip()
            cur, buf = line[len(mark):].strip(), []
        elif cur is None:
            intro.append(line)
        else:
            buf.append(line)
    if cur is not None:
        out[cur] = '\n'.join(buf).strip()
    out['__intro__'] = '\n'.join(intro).strip()
    return out

M = sections(MAIN)
P = sections(PERF)

def find(d, prefix):
    for k in d:
        if k.startswith(prefix):
            return k, d[k]
    raise KeyError(prefix)

def md2html(md):
    h = markdown.markdown(md, extensions=['tables', 'sane_lists'])
    h = h.replace('<table>', '<div class="a-tw"><table class="a-t">').replace('</table>', '</table></div>')
    h = h.replace('<ul>', '<ul class="bullets">').replace('<ol>', '<ol class="bullets">')
    h = h.replace('<h3>', '<h3 class="a-h3">').replace('<p>', '<p class="a-p">')
    h = h.replace('<a href=', '<a target="_blank" rel="noopener" href=')
    return h

def strip_placeholders(md):
    return re.sub(r'^\*(Chart|Diagram):.*\*$', lambda m: '%%' + m.group(1).upper() + '%%', md, flags=re.M)

def sec(k, title, body_html, note=''):
    n = f'<span class="note">{note}</span>' if note else ''
    return f'<div class="sec-title"><span class="k">{k:02d}</span><h2>{title}</h2>{n}</div>\n<div class="card a-doc">{body_html}</div>\n'

# ---------------- Calendar data ----------------
_, prim = find(M, 'Primeros 30')
MONTH = {'dic': (2026, 12), 'ene': (2027, 1), 'feb': (2027, 2)}
CAL = []
for row in prim.split('\n'):
    cells = [c.strip() for c in row.strip().strip('|').split('|')]
    if len(cells) == 6 and cells[0].isdigit():
        n, fecha, serie, gancho, trabajo, prod = cells
        _, dd, mm = fecha.split()
        y, m = MONTH[mm]
        CAL.append({'n': int(n), 'd': f'{y}-{m:02d}-{int(dd):02d}', 'l': fecha, 's': serie, 'g': gancho.replace('\\', ''), 't': trabajo, 'p': prod})
assert len(CAL) == 30, len(CAL)
prim_intro = prim.split('\n|')[0].strip()

# ---------------- Matrix ----------------
DIMS = ['Identidad', 'Estética', 'Storytelling', 'Entreten.', 'Educación', 'Lifestyle', 'Emprend.', 'Fitness', 'Personal.', 'Producción', 'Comunidad', 'Diferenc.']
MX = [
 ('Santiago Hernández', [2,2,2,3,1,3,1,2,3,2,2,1]),
 ('Pedro Buerbaum', [3,2,2,2,3,2,3,1,3,2,3,3]),
 ('Aarón Cabello', [2,2,3,1,2,2,1,3,2,2,2,2]),
 ('Jaquebue', [3,2,3,2,3,2,3,1,2,2,3,3]),
 ('Dan Patrick', [2,3,1,1,2,3,1,2,0,3,0,2]),
 ('Pedro Andrade', [3,3,1,1,3,1,2,1,2,3,2,2]),
 ('William Hall', [2,3,2,2,2,3,2,3,2,2,2,2]),
 ('Guixlle', [1,1,1,3,1,1,1,1,2,1,1,1]),
 ('Rodri', [3,3,3,2,1,3,1,1,3,3,3,3]),
 ('Jesús Villegas', [3,2,3,3,2,3,2,1,3,2,3,3]),
 ('Sam Zia', [3,1,1,2,3,2,1,2,2,1,2,2]),
 ('Max Ryman', [1,3,1,1,1,3,1,1,0,3,1,1]),
 ('Daniel Dalen', [3,3,3,2,3,3,3,1,3,3,3,3]),
]
WORD = {0: 'no se pudo ver', 1: 'bajo', 2: 'medio', 3: 'alto'}
def matrix_html():
    h = ['<div class="heat-w"><div class="heat" role="table" aria-label="Matriz de referentes">', '<span></span>']
    for i, d in enumerate(DIMS):
        h.append(f'<span class="hd{" key" if i in (6, 7) else ""}" role="columnheader">{d}</span>')
    for name, vals in MX:
        h.append(f'<span class="nm" role="rowheader">{name}</span>')
        for i, v in enumerate(vals):
            k = ' k' if i in (6, 7) else ''
            h.append(f'<span class="c v{v}{k}" role="cell" title="{name} · {DIMS[i]}: {WORD[v]}">{"?" if v == 0 else ""}</span>')
    h.append('</div></div>')
    h.append('<p class="note" style="margin-top:8px">Valoración de Claude tras ver sus perfiles públicos el 19 de diciembre. Más intenso = más fuerte; en rojo, las dos dimensiones que tú juntas (emprendimiento y fitness). ? = no se pudo ver.</p>')
    return ''.join(h)

ROAD = '''<div class="road3">
<div class="st3"><small>21 dic – 10 ene</small><b>1 · Identidad</b><span>Perfil listo, 9 reels publicados y tus 3 citas fijas probadas. Historias 20 de 21 días.</span></div>
<div class="st3"><small>11 ene – 14 feb</small><b>2 · Experimentar</b><span>15 reels, 1 video largo y la tienda lanzada. Mides qué serie queda arriba de tu promedio.</span></div>
<div class="st3"><small>15 feb – 21 mar</small><b>3 · Optimizar y crecer</b><span>Las series ganadoras se quedan en las citas del lunes y el miércoles; 2 colaboraciones locales.</span></div>
</div>
<div class="gates"><span><b>PUERTA 1 · 10 ENE</b>¿El sistema aguanta tu horario?</span><span><b>PUERTA 2 · 14 FEB</b>Eliges tus series ganadoras</span></div>'''

ECO = '''<div class="eco">
<div class="eco-row"><span>Alcance</span><i>→</i><span>Confianza</span><i>→</i><span>Conversación</span><i>→</i><span><b>Vantia</b></span><span><b>Tienda</b></span><span>Patrocinios</span><span>Comunidad y guía</span></div>
<p class="eco-loop">Cada cliente y cada venta se vuelve tu siguiente video.</p>
</div>'''

def doc(md):
    md = strip_placeholders(md)
    h = md2html(md)
    h = h.replace('<p class="a-p">%%CHART%%</p>', matrix_html()).replace('<p class="a-p">%%DIAGRAM%%</p>', '%%DIAGRAM%%')
    return h

def doc_road(md):
    return doc(md).replace('%%DIAGRAM%%', ROAD, 1)

def doc_eco(md):
    return doc(md).replace('%%DIAGRAM%%', ECO, 1)

# ---------------- New content: diferencia y sellos ----------------
DIF_MD = '''Tu diferencia en una frase: **todos te cuentan cómo les fue; tú enseñas cómo te va, cada semana, con el número real y con fecha final.**

| Lo que hace casi todo el mercado | Lo que haces tú |
| --- | --- |
| "Gané $50,000 en un mes", con capturas y sin contexto | Lo que entró, lo que salió y lo que te quedó, aunque sea $0 |
| Vlogs de "día productivo" sin resultado (Santi y todos los que lo copian) | Tu rutina con marcador: se ve si avanzaste o no |
| Gurús que hablan desde el éxito (Buerbaum) | Alguien que va en camino y lo enseña mientras pasa |
| "Un poco de todo" | Una sola historia con final: tu cumpleaños 19, el 19 de diciembre de 2027 |
| Gritos, música de moda, colores vivos | Calma, sonido real, negro y un solo rojo |
| Venden un curso desde el día uno | Primero vendes un servicio real (Vantia) y enseñas cómo lo vendes |'''

SEALS = [
 ('La barra del año', 'Una línea roja delgada abajo de cada video que avanza con los días del año. Con verla, cualquiera sabe que el video es tuyo y en qué parte del año vas.'),
 ('El contador "Día 037 / 365"', 'En letra monoespaciada, siempre en la misma esquina.'),
 ('El marcador del domingo', 'El mismo gráfico cada semana, como un marcador deportivo: ENTRÓ · SALIÓ · CLIENTES · DEMOS · KG. Es tu logo en movimiento.'),
 ('La pizarra del año', 'Detrás de tu escritorio, tus metas escritas en una pizarra que sale en cada video del domingo. Cuando cumples una, la tachas con plumón rojo frente a la cámara. Ese momento es un video por sí solo.'),
 ('La toma de las 5:00', 'Todos los domingos abren igual: el reloj a las 5:00 y la primera luz del día en tu escritorio. Así la gente sabe qué video es desde el primer segundo, como pasa con Rodri.'),
 ('El punto rojo', 'El punto de "grabando" es tu símbolo. Va en tus portadas, en tu foto de perfil y en tus historias.'),
 ('"Todavía no. Pero voy."', 'Tu frase de cierre, solo los domingos. Con el tiempo, la gente la va a escribir en tus comentarios antes de que la digas.'),
 ('Un sonido propio', 'Un clic de cronómetro o una sola nota de piano cuando aparece el número. Tu gente lo va a reconocer sin ver la pantalla.'),
 ('El uniforme', 'Sudadera negra, siempre. Que tu silueta ya sea tu marca.'),
]
def seals_html():
    return '<div class="seals">' + ''.join(f'<div class="seal"><span class="sn">SELLO {i+1:02d}</span><b>{t}</b><span>{d}</span></div>' for i, (t, d) in enumerate(SEALS)) + '</div>'

FORM_MD = '''**Formatos que casi nadie hace en español:**

- Demos que nadie te pidió, a negocios reales de Tepic, con la reacción del dueño.
- "El error que me costó $[x]": el fracaso con precio.
- "Cobré $[x], me quedaron $[y]": lo que de verdad ganas, no lo que facturas.
- Tepic como personaje: negocios y calles reales de una ciudad que no es capital (tu calle y tu casa no salen).

**Lo que nadie te puede copiar:** los sellos se pueden copiar en una semana. Lo que no se puede copiar es el historial: 52 semanas seguidas de números reales. Si alguien te copia el marcador en el mes 6, tú ya llevas 26 semanas enseñándolo. Por eso tu ventaja de verdad es no fallar ni un domingo.

Siendo honesto: esto te separa del mercado solo si lo sostienes. Hoy es una apuesta bien pensada, no un resultado.'''

# ---------------- New content: identidad visual ----------------
CINE_MD = '''Tu concepto visual se llama **cine sobrio: se ve de cine, se siente real.** La imagen es elegante y lo que cuentas es crudo.

**¿Elegante o crudo?** Elegante en la forma, crudo en el contenido. Lo crudo nunca va en el color ni en la letra: va en los números reales, los errores y el trabajo que enseñas.

**¿Simplificado o profesional?** Las dos cosas, y no chocan:

- **Simplificado** es usar pocas cosas: tres colores, dos letras y una idea por video.
- **Profesional** es usar siempre las mismas cosas. No es verse corporativo ni de agencia: es verse como alguien que sabe lo que hace.

**Para saber si vas bien:** si tapas tu cara en un video, alguien que te sigue debería reconocer que es tuyo por el color, la letra y el rojo.'''

COLOR_MD = '''- Negros profundos, pero sin aplastarlos: se tiene que notar la textura de tu sudadera negra.
- Saturación baja. Para empezar, bájala de 20 a 30 puntos en CapCut.
- Contraste medio-alto, con luz de un solo lado (ventana o lámpara) y sombra del otro.
- La piel, natural, nunca naranja. Los blancos, tirando a hueso, no a blanco puro.
- Blanco y negro solo para los momentos importantes: cierre de mes, foto de progreso, foto de perfil.
- **Nunca:** el look azul y naranja, el grano cálido de película, los filtros de CapCut ni los colores vivos.'''

TECH_MD = '''- **Sony ZV-1M2:** un Creative Look apagado, siempre el mismo. Prueba FL y NT y quédate con uno. Fija el balance de blancos en vez de dejarlo en automático, para que el color no salte entre tomas.
- **iPhone 15 Pro Max:** Video HDR apagado y exposición bloqueada; en la edición le bajas la saturación hasta que se parezca a la Sony.
- **Rojo:** solo una cosa roja por pantalla. Puede ser el número, la palabra clave o el punto de grabar.
- **Edición:** cortes secos, sin transiciones, efectos ni emojis. Solo haces zoom para remarcar el número.
- **Sonido:** el sonido real del momento, y piano o sonido de fondo el domingo. No uses canción de moda en todo.
- **Cómo encaja lo híbrido:** los lunes y miércoles la cámara se mueve (iPhone en mano, punto de vista), pero el color, la letra y los subtítulos son los mismos que el domingo. Así lo crudo sigue viéndose de tu marca.'''

TYPE_HTML = '''<div class="type-s">
<div><small class="note">Títulos · Anton</small><span class="t1">Semana 03</span></div>
<div><small class="note">Subtítulos · Inter</small><span class="t2">Cobré $[x] y me quedaron $[y]</span></div>
<div><small class="note">Números · JetBrains Mono</small><span class="t3">DÍA 037 / 365</span></div>
</div><p class="note" style="margin-top:10px">Las tres son gratis. Anton en mayúsculas para títulos y portadas; Inter para subtítulos; la monoespaciada para el contador y el marcador.</p>'''

AXES = [('Elegante', 'Crudo', 22), ('Simplificado', 'Recargado', 12), ('Profesional', 'Casero', 28), ('Frío y neutro', 'Cálido', 35), ('Oscuro', 'Claro', 15), ('Lento', 'Rápido', 50)]
AXES_HTML = '<div class="axes">' + ''.join(f'<div class="axis"><span>{a}</span><div class="tr"><div class="dt" style="left:{p}%"></div></div><span class="r">{b}</span></div>' for a, b, p in AXES) + '<p class="note">La imagen va a la izquierda; lo crudo vive en lo que cuentas.</p></div>'

PAL_HTML = '''<div class="pal">
<div><i style="background:#0A0A0B"></i><b>Negro · 80%</b><span>#0A0A0B · el fondo de todo</span></div>
<div><i style="background:#F2F0EB"></i><b>Blanco hueso · 15%</b><span>#F2F0EB · texto y luces</span></div>
<div><i style="background:#D7262E"></i><b>Rojo · 5%</b><span>#D7262E · solo el acento</span></div>
</div><div class="palbar"><i style="width:80%;background:#0A0A0B"></i><i style="width:15%;background:#F2F0EB"></i><i style="width:5%;background:#D7262E"></i></div>'''

MOCKS_HTML = '''<div class="mocks">
<div class="mock"><div class="phone"><div class="mono"><span class="rec"></span>AÑO 18 · DÍA 037</div><div><div class="ant">Semana 03</div><div class="ant red">$[x]</div></div><div class="mono">ENTRÓ · SALIÓ · KG</div><div class="yline"><i></i></div></div><small>Portada</small></div>
<div class="mock"><div class="phone"><div class="mono"><span class="rec"></span>DÍA 037 / 365</div><div class="person"></div><div class="sub" style="position:relative">Cobré $[x] y me <em>quedaron</em> $[y]</div><div class="yline"><i></i></div></div><small>Un video con tus sellos</small></div>
<div class="mock"><div class="phone"><div class="mono"><span class="rec"></span>SEMANA 03 · AÑO 18</div><div class="score-l"><div><span>ENTRÓ</span><span>$[x]</span></div><div><span>SALIÓ</span><span>$[y]</span></div><div><span>CLIENTES</span><span>[x]</span></div><div><span>DEMOS</span><span>[x]</span></div><div><span>KG</span><span>[x]</span></div><div><span>DEEP WORK</span><span>[x] h</span></div><div><span>VIDEOS</span><span>[x]/3</span></div></div><div class="mono">TODAVÍA NO. PERO VOY.</div><div class="yline"><i></i></div></div><small>Marcador del domingo</small></div>
</div><p class="note" style="margin-top:10px">Ejemplos de forma: los corchetes se llenan con tus números reales de esa semana.</p>'''

# ---------------- Build sections ----------------
def build_esencia():
    h = ['<section id="tab-esencia" role="tabpanel" hidden>']
    h.append('''<div class="card a18-hero"><div class="eyebrow">Año 18 · tu concepto</div>
<h2 class="a18-big">Construir en serio,<br><em>a la vista de todos.</em></h2>
<p class="a18-lead">Un chavo de 18 años en Tepic que se dio un año para construir sus negocios y su cuerpo, y lo enseña todo, con números, mientras pasa.</p>
<div class="a18-words"><span>Construir</span><span>Medir</span><span>Enseñar</span></div>
<div id="a18YearHero"></div><p class="a18-close">Todavía no. Pero voy.</p></div>''')
    k = 1
    t, b = find(M, 'Esencia e identidad'); h.append(sec(k, 'Tu esencia y tu ADN de marca', doc(b))); k += 1
    t, b = find(M, 'Posicionamiento'); h.append(sec(k, 'Posicionamiento: Año 18', doc(b))); k += 1
    h.append(sec(k, 'Tu diferencia contra el mercado', md2html(DIF_MD))); k += 1
    h.append(f'<div class="sec-title"><span class="k">{k:02d}</span><h2>Tus sellos</h2><span class="note">Lo que hace que te reconozcan en un segundo</span></div>\n{seals_html()}\n'); k += 1
    h.append(sec(k, 'Formatos propios y lo que no te pueden copiar', md2html(FORM_MD))); k += 1
    t, b = find(M, 'Narrativa de marca'); h.append(sec(k, 'Tu año como una temporada', doc(b))); k += 1
    t, b = find(M, 'Diagnóstico'); h.append(sec(k, 'Tu punto de partida', doc(b))); k += 1
    t, b = find(M, 'Veredicto honesto'); h.append(sec(k, 'Veredicto honesto', doc(b))); k += 1
    t, b = find(M, 'Cómo leer'); b = b.replace('la pestaña Perfiles a fondo', 'la sección Referentes de esta app')
    h.append(sec(k, 'Cómo leer esta guía', doc(b)))
    h.append('</section>')
    return '\n'.join(h)

def _inl(md):
    return md2html(md).replace('<p class="a-p">', '').replace('</p>', '').strip()

def _bio_box(title, lines, limit, labels=None):
    txt = '\n'.join(lines); n = len(txt)
    rows = ''.join(f'<div class="bio-l">{f"<small>{esc_(labels[i])}</small>" if labels else ""}<span>{esc_(l)}</span></div>' for i, l in enumerate(lines))
    return (f'<div class="bio-b"><div class="bio-h"><b>{esc_(title)}</b><span class="num {"ok" if n <= limit else "bad"}">{n}/{limit}</span>'
            f'<button class="btn small ghost" type="button" data-copy="{esc_(txt)}">Copiar</button></div>{rows}</div>')

def esc_(t):
    return _html.escape(str(t), quote=True)

def f0x():
    x = {}
    x['nombre'] = '<div class="opt-l">' + ''.join(f'<div class="opt"><b>{esc_(n)}</b><span class="num">{len(n)}/64</span><small>{esc_(w)}</small><button class="btn small ghost" type="button" data-copy="{esc_(n)}">Copiar</button></div>' for n, w in c3.NAMES) + '</div>'
    x['bio'] = (_bio_box('Instagram', [l for _, l in c3.BIO_IG], 150, [k for k, _ in c3.BIO_IG])
                + ''.join(_bio_box(f'Instagram · otra opción {i + 1}', a, 150) for i, a in enumerate(c3.BIO_IG_ALT))
                + _bio_box('TikTok', [c3.BIO_TT], 80) + ''.join(_bio_box(f'TikTok · otra opción {i + 1}', [a], 80) for i, a in enumerate(c3.BIO_TT_ALT))
                + _bio_box('YouTube · descripción del canal', [c3.BIO_YT], 1000))
    x['foto'] = '<button class="lnk" type="button" data-go="grabar" data-set="fotos">Ver cómo tomarla, con dibujo</button>'
    x['enlace'] = '<div class="bio-b"><div class="bio-h"><b>Tu enlace</b><button class="btn small ghost" type="button" data-copy="https://wa.me/52XXXXXXXXXX?text=DEMO">Copiar</button></div><div class="bio-l"><span class="num">https://wa.me/52<mark class="ph">[tu número a 10 dígitos]</mark>?text=DEMO</span></div></div>'
    x['ig-dest'] = (gb.d_destacadas([n for n, _ in c3.DESTACADAS]) + '<ul class="bullets">' + ''.join(f'<li><b>{esc_(n)}:</b> {esc_(d)}</li>' for n, d in c3.DESTACADAS) + '</ul>'
                    + '<p class="note">Otra opción, más de clientes: ' + ' · '.join(esc_(n) + (f' ({esc_(d)})' if d else '') for n, d in c3.DESTACADAS_ALT) + '.</p>')
    x['yt-canal'] = _bio_box('Descripción del canal', [c3.BIO_YT], 1000)
    return x

def pieces_json(lst):
    out = []
    for p in lst:
        q = dict(p); q['loop'] = list(q.get('loop', ('', ''))); q['v'] = [list(v) for v in q['v']]
        out.append(q)
    return out

def build_contenido():
    h = ['<section id="tab-contenido" role="tabpanel" hidden>']
    h.append('<div class="card a18-hero"><div class="eyebrow">Plan de contenido · Año 18 · versión única</div><div id="a18PlanHero"></div></div>')
    k = 1
    h.append(f'<div class="sec-title" id="sec-f0"><span class="k">{k:02d}</span><h2>Paso 1 · Crea tus perfiles</h2><span class="note">Antes de publicar nada</span></div>\n<p class="note" style="margin:-4px 0 12px">Basado en los 6 pasos del video de optimizar perfil: foto, usuario, nombre con palabra clave, bio en 4 líneas, enlace y destacadas. Todo lo haces tú, y eso también se graba.</p><div class="card f0" id="a18F0"></div>\n'); k += 1
    h.append(f'<div class="sec-title"><span class="k">{k:02d}</span><h2>Tu cola de contenido</h2><span class="note">Lunes, miércoles y domingo · 8 PM</span></div>\n'
             '<div class="card a-doc q-intro"><p class="a-p"><b>Aquí no existe “atrasado”.</b> Cada pieza tiene su día: lo que no publicas pasa solo a la siguiente cita de ese día, y lo que sigue se recorre. El último domingo de cada mes entra solo el cierre de mes con su video de YouTube.</p>'
             '<p class="a-p">Abre cualquier pieza: guion completo, versión A, B o C, tu propio gancho, notas, la descripción para copiar y cómo grabarla. Muévela antes o después, o sácala a la reserva. Todo se puede cambiar.</p>'
             '<p class="a-p"><b>Cada guion usa el bucle abierto:</b> abres una pregunta en el primer segundo y la cierras al final, nunca antes. Así la gente se queda a ver la respuesta.</p></div>'
             '<div class="cal q" id="a18Cal"></div>\n'); k += 1
    h.append(sec(k, 'Publicados', '<div id="a18Done"></div>', 'Con su fecha real')); k += 1
    h.append(sec(k, 'Reserva y piezas tuyas', '<div id="a18Res"></div>', 'Guiones listos para meter a la cola')); k += 1
    yt_rows = ''.join(f'<tr><td class="num">{t}</td><td><b>{esc_(a)}</b></td><td>{esc_(b)}</td></tr>' for t, a, b in c3.YT_ESTRUCTURA)
    h.append(f'<div class="sec-title" id="a18YT"><span class="k">{k:02d}</span><h2>YouTube una vez al mes</h2><span class="note">El último domingo</span></div>\n<div class="card a-doc"><p class="a-p">{esc_(c3.YT_INTRO)}</p><h3 class="a-h3">Estructura del video largo</h3><div class="a-tw"><table class="a-t"><thead><tr><th>Minuto</th><th>Parte</th><th>Qué va</th></tr></thead><tbody>{yt_rows}</tbody></table></div><h3 class="a-h3">Tus 12 episodios</h3><div id="a18YTl"></div></div>\n'); k += 1
    h.append(f'<div class="sec-title"><span class="k">{k:02d}</span><h2>Cómo se actualiza tu plan</h2><span class="note">Tendencias, series ganadoras y cambio de nicho</span></div>\n<div class="card a-doc">{md2html(c3.ACTUALIZAR_MD)}<h3 class="a-h3">Dónde ver qué está jalando</h3>{md2html(c3.TENDENCIAS_MD)}<h3 class="a-h3">Chequeo de nicho: los 4 círculos</h3><p class="a-p">Del video de los 200 mil seguidores: el nicho que crece es donde se cruzan lo que amas, en lo que eres bueno, lo que la gente quiere y por lo que te pagan. Márcalo cada mes.</p><div id="a18Nicho"></div><h3 class="a-h3">Cómo se mueve tu nicho sin perder tu marca</h3>{md2html(c3.DIANA_EVOL_MD)}</div>\n'); k += 1
    t, b = find(M, 'Plan de contenido'); h.append(sec(k, 'Tres videos a la semana', doc(b))); k += 1
    h.append(recetas_section(k)); k += 2
    t, b = find(M, 'Plan de ejecución semanal'); h.append(sec(k, 'Tu semana tipo', doc(b))); k += 1
    t, b = find(M, 'Arquitectura de contenido'); h.append(sec(k, 'Pilares y plataformas', doc(b))); k += 1
    t, b = find(M, '15 series'); h.append(sec(k, 'Tus 15 series', doc(b))); k += 1
    t, b = find(M, 'Estrategia de crecimiento'); h.append(sec(k, 'Tus primeros 90 días', doc_road(b))); k += 1
    t, b = find(M, 'Monetización'); h.append(sec(k, 'Monetización y tus negocios', doc_eco(b)))
    h.append('</section>')
    return '\n'.join(h)

def build_grabar():
    h = ['<section id="tab-grabar" role="tabpanel" hidden>']
    h.append('<div class="card a18-hero"><div class="eyebrow">Producción · todo lo haces tú</div><h2 class="a18-big">Cómo grabar<br><em>con lo que tienes.</em></h2><p class="a18-lead">Sony ZV-1M2, iPhone 15 Pro Max, dos LEDs con filtros, tripiés, Mac, iPad y PC. Cinco sets que se arman igual cada vez, para que cada video se vea tuyo.</p></div>')
    k = 1
    h.append(sec(k, 'Tu equipo y para qué sirve cada cosa', md2html(gb.EQUIPO_MD))); k += 1
    cards = []
    for key, fn, when, steps in gb.SET_INFO:
        cards.append(f'<div class="card set-c" id="set-{key}"><div class="set-h"><span class="eyebrow">Set</span><h3>{esc_(gb.SETS[key])}</h3><span class="note">{esc_(when)}</span></div><div class="set-g"><div class="set-d">{fn()}</div><ol class="set-s">' + ''.join(f'<li>{esc_(x)}</li>' for x in steps) + '</ol></div></div>')
    h.append(f'<div class="sec-title"><span class="k">{k:02d}</span><h2>Tus 5 sets</h2><span class="note">Vistos desde arriba</span></div>\n' + '\n'.join(cards)); k += 1
    h.append(f'<div class="sec-title"><span class="k">{k:02d}</span><h2>Encuadre vertical</h2><span class="note">Lo que tapan los botones</span></div>\n<div class="card set-c"><div class="set-g"><div class="set-d">{gb.d_encuadre()}</div><ol class="set-s"><li>Graba siempre en vertical, 9:16.</li><li>Tus ojos en la línea del tercio de arriba.</li><li>Los subtítulos, a media pantalla; nunca en el 20% de abajo.</li><li>Deja libre la columna derecha: ahí van los botones.</li><li>Antes de grabar, toma una foto de prueba y ábrela en Instagram para ver qué se tapa.</li></ol></div></div>\n'); k += 1
    h.append(sec(k, 'Ajustes de cámara', md2html(gb.AJUSTES_MD))); k += 1
    h.append(sec(k, 'Tus dos LEDs', md2html(gb.LUZ_MD))); k += 1
    h.append(sec(k, 'Sonido', md2html(gb.AUDIO_MD))); k += 1
    h.append(sec(k, 'Edición y publicación', md2html(gb.EDICION_MD), 'Mac, PC e iPhone')); k += 1
    fotos = (f'<div class="card set-c"><div class="set-h"><h3>Foto de perfil</h3><span class="note">La misma en las tres redes</span></div>{gb.d_perfil()}</div>'
             f'<div class="card set-c"><div class="set-h"><h3>Miniatura de YouTube</h3><span class="note">Una por mes</span></div>{gb.d_mini()}</div>'
             f'<div class="card set-c"><div class="set-h"><h3>Portadas de destacadas</h3><span class="note">Negro, ícono blanco y un punto rojo</span></div>{gb.d_destacadas([n for n, _ in c3.DESTACADAS])}</div>'
             f'<div class="card set-c"><div class="set-h"><h3>Fotos de progreso</h3><span class="note">Cada domingo, para De 91 a 80</span></div>{gb.d_progreso()}</div>'
             f'<div class="card a-doc">{md2html(gb.FOTOS_MD)}</div>')
    h.append(f'<div class="sec-title" id="set-fotos"><span class="k">{k:02d}</span><h2>Cómo tomar tus fotos</h2></div>\n<div class="fotos-g">{fotos}</div>\n'); k += 1
    chk = '<ul class="rec-list">' + ''.join(f'<li>{esc_(x)}</li>' for x in gb.ANTES_REC) + '</ul>'
    h.append(sec(k, 'Antes de darle REC', chk, '30 segundos que te ahorran repetir todo'))
    h.append('</section>')
    return '\n'.join(h)

def build_visual():
    h = ['<section id="tab-visual" role="tabpanel" hidden>']
    h.append(f'''<div class="vis-hero"><div class="card a18-hero"><div class="eyebrow">Identidad visual</div><h2 class="a18-big">Cine sobrio.</h2><p class="a18-lead">Se ve de cine, se siente real. Elegante en la forma, crudo en el contenido.</p>{PAL_HTML}</div>
<div class="card"><div class="card-head"><h2>Dónde está tu marca</h2><span class="note">Seis ejes de estilo</span></div>{AXES_HTML}</div></div>''')
    k = 1
    h.append(sec(k, 'El concepto', md2html(CINE_MD))); k += 1
    h.append(f'<div class="sec-title"><span class="k">{k:02d}</span><h2>Así se ve</h2><span class="note">Portada, video y marcador</span></div>\n<div class="card">{MOCKS_HTML}</div>\n'); k += 1
    h.append(sec(k, 'Colorimetría', md2html(COLOR_MD))); k += 1
    h.append(sec(k, 'Ajustes, edición y sonido', md2html(TECH_MD))); k += 1
    h.append(f'<div class="sec-title"><span class="k">{k:02d}</span><h2>Tus letras</h2></div>\n<div class="card">{TYPE_HTML}</div>\n'); k += 1
    t, b = find(M, 'Identidad verbal y visual'); h.append(sec(k, 'Cómo hablas y cómo te ves', doc(b))); k += 1
    t, b = find(M, 'Dirección audiovisual'); h.append(sec(k, 'Producción con Sony ZV-1M2 e iPhone', doc(b) + '<p class="note" style="margin-top:10px"><button class="lnk" type="button" data-go="grabar">La guía ilustrada, set por set, está en Cómo grabar</button></p>'))
    h.append('</section>')
    return '\n'.join(h)

def build_referentes():
    h = ['<section id="tab-referentes" role="tabpanel" hidden>']
    intro = P['__intro__'].replace('# Perfiles a fondo', '').strip()
    h.append(f'<div class="card a-doc">{md2html(intro)}</div>')
    k = 1
    t, b = find(M, 'Análisis individual'); b = b.replace('la pestaña Perfiles a fondo', 'las fichas de abajo')
    h.append(sec(k, 'Tus referentes en una tabla', doc(b))); k += 1
    cards = []
    for name, body in P.items():
        if name.startswith('__') or name.startswith('Lo que se repite') or name.startswith('Los que faltan'):
            continue
        nm, _, handle = name.replace('\\_', '_').partition(' · ')
        cards.append(f'<div class="card a-doc ref-card"><div><h3>{nm}</h3><div class="ref-h">{handle}</div></div>{md2html(body)}</div>')
    h.append(f'<div class="sec-title"><span class="k">{k:02d}</span><h2>Perfil por perfil</h2><span class="note">Revisados en Chrome el 19 de diciembre de 2026</span></div>\n<div class="ref-grid">{"".join(cards)}</div>\n'); k += 1
    t, b = find(P, 'Lo que se repite'); h.append(sec(k, 'Lo que se repite en los que más crecen', md2html(b))); k += 1
    t, b = find(M, 'Matriz comparativa'); h.append(sec(k, 'Matriz comparativa', doc(b))); k += 1
    t, b = find(M, 'Mapa de influencias'); h.append(sec(k, 'Qué tomas de cada uno', doc(b))); k += 1
    t, b = find(P, 'Los que faltan'); h.append(sec(k, 'Los que faltan', md2html(b))); k += 1
    t, b = find(M, 'Fuentes'); h.append(sec(k, 'Fuentes', doc(b)))
    h.append('</section>')
    return '\n'.join(h)


def sec_raw(k, title, html, note=''):
    n = f'<span class="note">{note}</span>' if note else ''
    return f'<div class="sec-title"><span class="k">{k:02d}</span><h2>{title}</h2>{n}</div>\n{html}\n'

def build_posicion():
    h = ['<section id="tab-posicion" role="tabpanel" hidden>', POS_HERO]
    k = 1
    h.append(sec(k, 'Las tres preguntas', md2html(POS_PREG), 'Ana · agencia Tu Madre')); k += 1
    h.append(sec(k, 'Tu diana', diana_html() + md2html(DIANA_MD), 'Qué tanto acotas tu sector')); k += 1
    h.append(sec(k, 'Planeta y satélites', md2html(PLANETA_MD), 'Sergio Beguería')); k += 1
    h.append(sec(k, 'Niveles de consciencia', md2html(NIVELES_MD), 'A quién le habla cada serie')); k += 1
    crees = '<div class="crees">' + ''.join(f'<div class="cree"><span>{c}</span><button class="btn small ghost" type="button" data-lib-own="{c}">Hacerla mía</button></div>' for c in CREENCIAS) + '</div>'
    h.append(sec(k, 'Tus ideas a contracorriente', md2html(CREENCIAS_MD) + crees + '<h3 class="a-h3">Tu libreta</h3><div id="libreta"></div>', 'Lo que tú piensas y tu sector no')); k += 1
    h.append(sec(k, 'Palabras y objetos', md2html(PALABRAS_MD) + '<div class="row"><button class="btn small ghost" type="button" data-go="esencia">Ver tus sellos</button></div>')); k += 1
    h.append(sec(k, 'Lo que te hace distinto', md2html(EJES_MD), 'Los 5 ejes')); k += 1
    h.append(sec(k, 'Dónde chocan con tu plan', md2html(CHOQUES_MD), 'Análisis honesto')); k += 1
    h.append(sec(k, 'De dónde sale', md2html(FUENTES2)))
    h.append('</section>')
    return '\n'.join(h)

def build_oferta():
    h = ['<section id="tab-oferta" role="tabpanel" hidden>', OF_HERO]
    k = 1
    h.append(sec(k, 'Método CORE', md2html(CORE_MD), 'Pedro Buerbaum')); k += 1
    h.append(sec(k, 'Tu oferta de Vantia', md2html(OFERTA_MD), 'Propuesta para que la ajustes')); k += 1
    h.append(sec(k, 'La escalera de Vantia', ladder_html(ESC_VANTIA) + md2html(ESC_VANTIA_MD), 'Nadie compra el último escalón el primer día')); k += 1
    h.append(sec(k, 'La escalera de tu audiencia', ladder_html(ESC_AUD) + md2html(ESC_AUD_MD))); k += 1
    h.append(sec(k, 'El embudo, paso a paso', md2html(EMBUDO_MD) + embudo_html() + '<div class="row"><button class="btn small ghost" type="button" data-go="regalos">Configurar DEMO en Regalos</button></div>', 'Con tu palabra DEMO')); k += 1
    h.append(sec(k, 'Tus primeros clientes', md2html(PRIMEROS_MD), 'Víctor Heras')); k += 1
    h.append(sec(k, 'Lo que te da cuando funciona', md2html(BENEF_MD))); k += 1
    h.append(sec(k, 'De dónde sale', md2html(FUENTES2)))
    h.append('</section>')
    return '\n'.join(h)

def recetas_section(k):
    rev = '<ol class="revl">' + ''.join(f'<li>{x}</li>' for x in REVISION) + '</ol>'
    return (sec(k, 'Tus recetas en prueba', md2html(RECETAS_MD), 'Ana · tema + formato + puesta en escena')
            + '<div class="recs" id="a18Rec"></div>\n'
            + sec(k + 1, 'Tu revisión del domingo', rev, '15 minutos antes de grabar'))

NEW_SECTIONS = '\n'.join([build_contenido(), build_grabar(), build_esencia(), build_posicion(), build_oferta(), build_visual(), build_referentes()])

# ---------------- CSS ----------------
CSS = open('/home/claude/app/a18.css', encoding='utf-8').read()
JS = open('/home/claude/app/a18.js', encoding='utf-8').read().replace('__CAL__', json.dumps(CAL, ensure_ascii=False)).replace('__PIECES__', json.dumps(pieces_json(c3.P), ensure_ascii=False)).replace('__RESERVA__', json.dumps(pieces_json(c3.R), ensure_ascii=False)).replace('__CIERRE__', json.dumps(pieces_json([c3.CIERRE])[0], ensure_ascii=False)).replace('__F0__', json.dumps([[g, [[i, t, _inl(d)] for i, t, d in items]] for g, items in c3.F0], ensure_ascii=False)).replace('__F0X__', json.dumps(f0x(), ensure_ascii=False)).replace('__YT__', json.dumps([list(y) for y in c3.YT], ensure_ascii=False)).replace('__NQ__', json.dumps(c3.NICHO_Q, ensure_ascii=False)).replace('__NP__', json.dumps(c3.NICHO_P, ensure_ascii=False)).replace('__SETS__', json.dumps(gb.SETS, ensure_ascii=False)).replace('__RECETAS__', json.dumps([{'id':a,'n':b,'t':c,'f':d,'e':e,'dia':f} for a,b,c,d,e,f in RECETAS], ensure_ascii=False))

s = SRC
def rep(old, new, count=1):
    global s
    assert s.count(old) >= 1, ('missing', old[:80])
    if count == 1:
        assert s.count(old) == 1, ('not unique', old[:80], s.count(old))
    s = s.replace(old, new)

# fonts
rep('family=Inter+Tight:wght@500;600;700;800&', 'family=Anton&family=Inter+Tight:wght@500;600;700;800&')
# css
rep('\n</style>\n\n<div class="app" id="app">', '\n' + CSS + '\n</style>\n\n<div class="app" id="app">')
# sections
rep('    <!-- PERSONAJE -->', NEW_SECTIONS + '\n\n    <!-- PERSONAJE -->')

# nav
m = re.search(r'    <button class="tab" role="tab" data-tab="plan" aria-selected="false">(.*?)<span>Mi plan</span></button>\n', s)
old_plan_btn = m.group(0)
plan_icon = m.group(1)
ICON_ESS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="3.2"/><circle cx="12" cy="12" r=".6" fill="currentColor"/></svg>'
ICON_VIS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="6" width="18" height="13" rx="2.5"/><circle cx="12" cy="12.5" r="3.5"/><path d="M8 6l1.5-2.5h5L16 6"/></svg>'
ICON_REF = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="8.5" cy="8.5" r="3"/><circle cx="16.5" cy="9.5" r="2.5"/><path d="M3 19c.6-3 2.8-4.6 5.5-4.6S13.4 16 14 19M14.5 14.6c2.6-.4 5.1.9 6 4.4"/></svg>'
ICON_GR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="7" width="13" height="10" rx="2"/><path d="M16 10.5l5-3v9l-5-3"/><circle cx="7" cy="10.5" r="1" fill="currentColor"/></svg>'
new_nav = (f'    <button class="tab" role="tab" data-tab="contenido" aria-selected="false">{plan_icon}<span>Plan Año 18</span></button>\n'
           f'    <button class="tab tab-more" role="tab" data-tab="grabar" aria-selected="false">{ICON_GR}<span>Cómo grabar</span></button>\n'
           '    <div class="grp">Dirección</div>\n'
           f'    <button class="tab tab-more" role="tab" data-tab="esencia" aria-selected="false">{ICON_ESS}<span>Esencia y diferencia</span></button>\n'
           f'    <button class="tab tab-more" role="tab" data-tab="visual" aria-selected="false">{ICON_VIS}<span>Identidad visual</span></button>\n'
           f'    <button class="tab tab-more" role="tab" data-tab="referentes" aria-selected="false">{ICON_REF}<span>Referentes</span></button>\n')
rep(old_plan_btn, new_nav)
rep('    <div class="side-foot">', '    <div class="grp">Archivo</div>\n' + old_plan_btn.replace('class="tab"', 'class="tab tab-more"').replace('<span>Mi plan</span>', '<span>Plan de arranque</span>') + '    <div class="side-foot">')
rep('<div class="more-menu" id="moreMenu" hidden><div class="mg">Crear</div>', '<div class="more-menu" id="moreMenu" hidden><div class="mg">Plan</div><button type="button" data-go="grabar">Cómo grabar</button><div class="mg">Dirección</div><button type="button" data-go="esencia">Esencia y diferencia</button><button type="button" data-go="visual">Identidad visual</button><button type="button" data-go="referentes">Referentes</button><div class="mg">Crear</div>')
rep('<button type="button" data-go="metodo">Método viral</button></div>', '<button type="button" data-go="metodo">Método viral</button><div class="mg">Archivo</div><button type="button" data-go="plan">Plan de arranque</button></div>')
rep('["ideas","marca","regalos","videos","personaje","metodo"].includes(t)', '["ideas","marca","regalos","videos","personaje","metodo","esencia","visual","referentes","plan","grabar"].includes(t)')

# pages and tips
rep('  plan:["Hoy", "Mi plan", "Tu plan de 30 días, día por día."],',
    '  contenido:["Año 18", "Plan de contenido", "Paso a paso: tus perfiles, tu cola con guiones completos, YouTube y cómo se actualiza."],\n'
    '  grabar:["Producción", "Cómo grabar", "Tus 5 sets, ajustes, luz, sonido, edición y fotos, con tu equipo real."],\n'
    '  esencia:["Dirección", "Esencia y diferencia", "Quién eres, qué te separa del mercado y tus sellos."],\n'
    '  visual:["Dirección", "Identidad visual", "Cine sobrio: color, cámara, letra, edición y sonido."],\n'
    '  referentes:["Dirección", "Referentes", "13 creadores analizados a fondo y lo que tomas de cada uno."],\n'
    '  plan:["Archivo", "Plan de arranque", "Tu primer plan de 30 días (octubre)."],')
rep('const TAB_TIPS = {\n',
    'const TAB_TIPS = {\n'
    '  contenido: st => { if (!a18Start()) return `Paso 1: crea tus perfiles. Después eliges tu lunes de arranque.`; const td = a18Today(), c = td || a18Next(); return c ? `${td ? "Hoy toca" : "Siguiente"}: <b>${esc(c.s)}</b>, ${esc(c.l)} a las 8 PM.` : `Tu cola está vacía: mete piezas de la reserva.`; },\n'
    '  grabar: st => `Misma luz, mismo lugar, mismo color: así se ve de marca.`,\n'
    '  esencia: st => `Construir, medir, enseñar. Todavía no. Pero voy.`,\n'
    '  visual: st => `Si tapas tu cara, ¿se reconoce que el video es tuyo?`,\n'
    '  referentes: st => `De cada uno tomas una pieza, no su marca completa.`,\n')

# render hooks
rep('renderRegalos(st); renderMarca(st);\n', 'renderRegalos(st); renderMarca(st); renderA18();\n')
rep('function renderPlanHome(st){\n  const el = $("#planToday"); if (!el) return;\n',
    'function renderPlanHome(st){\n  const el = $("#planToday"); if (!el) return;\n  el.innerHTML = a18HomeHTML(); return;\n')
rep('  const goal = pw ? pw.reels : 5,', '  const goal = pw ? pw.reels : 3,')
# XP
rep('  xp += Object.values(((S.perfil.plan || {}).hechas) || {}).filter(Boolean).length * XP.plan;\n',
    '  xp += Object.values(((S.perfil.plan || {}).hechas) || {}).filter(Boolean).length * XP.plan;\n  xp += Object.keys(((S.perfil.a18 || {}).hechos) || {}).length * XP.plan;\n')
# tile
m = re.search(r'    \["plan", "Mi plan", svgI\("plan"\).*\n', s)
rep(m.group(0), '    ["contenido", "Plan Año 18", svgI("plan"), `${Object.keys(a18Hechos()).length}`, (() => { if (!a18Start()) return "Paso 1: crea tus perfiles"; const td = a18Today(), c = td || a18Next(); return c ? `${td ? "Hoy" : "Siguiente"}: ${esc(c.s)} · ${esc(c.l)}` : "Cola vacía"; })()],\n')

# sin atrasos en el tablero de producción
rep('const isLate = g => { const f = pubDate(g); return !!f && f < today() && !videoFor(g); };', 'const isLate = g => false;')
rep('return isLate(g) ? `<span class="tag late">Atrasado · era el ${esc(fmtDay(f))}</span>` : `<span class="tag">${f === today() ? "Sale hoy" : "Sale el " + esc(fmtDay(f))}</span>`;',
    'return `<span class="tag">${f === today() ? "Sale hoy" : f < today() ? "Pendiente · ponle fecha nueva" : "Sale el " + esc(fmtDay(f))}</span>`;')
# JS block
rep('/* ---------- Eventos ---------- */', JS + '\n/* ---------- Eventos ---------- */')

# pillars and generator texts
rep('const PILLARS = ["Dinero con IA","Mentalidad y disciplina","Detrás de cámaras"];', 'const PILLARS = ["Construir negocios","Tienda desde cero","Cuerpo","El sistema","Vida"];')
rep('Reparte los pilares: Dinero con IA (la mitad), Mentalidad y disciplina, Detrás de cámaras.', 'Reparte los pilares: Construir negocios (la mitad), Tienda desde cero, Cuerpo y El sistema.')
m = re.search(r'const BRAND = `.*?`;', s, flags=re.S)
rep(m.group(0), 'const BRAND = `' + open('/home/claude/app/brand.txt', encoding='utf-8').read().strip() + '`;')
rep('- Paleta: negro, blanco y gris; acento rojo opcional. Nada de colores vibrantes.',
    open('/home/claude/app/dir.txt', encoding='utf-8').read().strip())
rep('- Cámara: vertical 9:16, a la altura de los ojos, 4K a 30 fps, exposición bloqueada, ojos en el tercio superior, libre la zona de abajo y la derecha (botones de Instagram).',
    '- Cámara: Sony ZV-1M2 (Creative Look apagado, siempre el mismo; balance de blancos fijo) o iPhone 15 Pro Max (Video HDR apagado, lente 2x para la cara, Modo Acción para caminar). Vertical 9:16, a la altura de los ojos, exposición bloqueada, ojos en el tercio superior, libre la zona de abajo y la derecha (botones de Instagram). Luz: LED 1 blanco a 45° y LED 2 con filtro rojo a la pared, nunca a la cara. Lunes y miércoles: crudo cuidado (iPhone en mano, punto de vista, grabación de pantalla, cortes rápidos). Domingos: de cine (ZV-1M2 en tripié, 4K a 24 cuadros, plano abierto en el escritorio, luz lateral).')

# Guía de marca: lo que comunicas
lines = s.split('\n')
i0 = next(i for i, l in enumerate(lines) if '<div><small>Tu promesa</small>' in l)
i1 = next(i for i, l in enumerate(lines) if '<div><small>Texto en tus videos</small>' in l)
lines[i0:i1 + 1] = [open('/home/claude/app/msg.html', encoding='utf-8').read().rstrip('\n')]
s = '\n'.join(lines)

m = re.search(r'  \$\("#together"\)\.innerHTML = !planOf\(\).*?\.toLowerCase\(\)\)\}</span>`;\n', s, flags=re.S)
rep(m.group(0), '  $("#together").innerHTML = (() => { const d = a18Day(); return d < 1 ? `<span aria-hidden="true">✦</span><span>Tu Año 18 empieza el <b>lunes 21 de diciembre</b> · tú y tu personaje crecen juntos</span>` : `<span aria-hidden="true">✦</span><span>Año 18 · día <b>${Math.min(d, 365)}</b> de 365 · tú y tu personaje crecen juntos</span>`; })();\n')
rep('const DEF_BIO = "Estudiante de Tepic construyendo negocios reales con IA. Te enseño todo el proceso.";', 'const DEF_BIO = "18 años · Tepic. 365 días para construir mis negocios y mi cuerpo. Todo con números reales.";')

ICON_POS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/></svg>'
ICON_OF = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 20h4v-4h4v-4h4V8h4"/><path d="M16 4h4v4"/></svg>'
rep('<span>Esencia y diferencia</span></button>\n', '<span>Esencia y diferencia</span></button>\n'
    f'    <button class="tab tab-more" role="tab" data-tab="posicion" aria-selected="false">{ICON_POS}<span>Posicionamiento</span></button>\n'
    f'    <button class="tab tab-more" role="tab" data-tab="oferta" aria-selected="false">{ICON_OF}<span>Oferta y embudo</span></button>\n')
rep('<button type="button" data-go="esencia">Esencia y diferencia</button>', '<button type="button" data-go="esencia">Esencia y diferencia</button><button type="button" data-go="posicion">Posicionamiento</button><button type="button" data-go="oferta">Oferta y embudo</button>')
rep('"esencia","visual","referentes","plan","grabar"].includes(t)', '"esencia","posicion","oferta","visual","referentes","plan","grabar"].includes(t)')
rep('  visual:["Dirección", "Identidad visual",', '  posicion:["Dirección", "Posicionamiento", "Tu juego, tu ángulo, tu diana y a quién le habla cada serie."],\n  oferta:["Dirección", "Oferta y embudo", "Método CORE, tu oferta, tus escaleras y el camino de un comentario a un cliente."],\n  visual:["Dirección", "Identidad visual",')
rep("  visual: st => `", "  posicion: st => `Si una idea no le sirve al que te sigue ni al que te paga, no se graba.`,\n  oferta: st => `Nadie compra el último escalón el primer día. Empieza por la demo.`,\n  visual: st => `")
rep('renderMarca(st); renderA18();\n', 'renderMarca(st); renderA18(); renderA18Extra();\n')
i = s.find('id="tab-metodo"'); j = s.find('    </section>', i)
VIRAL_HTML = '<div class="sec-title" style="margin-top:28px"><span class="k">+</span><h2>Lo que suma el curso de Sergio Beguería</h2><span class="note">Viralidad, ganchos, títulos y miniaturas</span></div>\n<div class="card a-doc">' + md2html(VIRAL_MD) + '</div>\n'
s = s[:j] + VIRAL_HTML + s[j:]

# Personaje 3D nuevo
i = s.find('const AV = (() => {'); j = s.find('\n})();', i) + len('\n})();')
s = s[:i] + open('/home/claude/app/av_new.js', encoding='utf-8').read().rstrip('\n') + s[j:]

import base64 as _b64
_icon = 'data:image/jpeg;base64,' + _b64.b64encode(open('/home/claude/app/icon.jpg','rb').read()).decode()
_ic = f'<link rel="icon" type="image/jpeg" href="{_icon}"><link rel="apple-touch-icon" href="{_icon}"><meta name="apple-mobile-web-app-title" content="IKERIN"><meta name="apple-mobile-web-app-capable" content="yes">'
assert s.count('<title>Mi Marca Personal</title>')==1
s = s.replace('<title>Mi Marca Personal</title>', '<title>Mi Marca Personal</title>' + _ic, 1)
open('/home/claude/app/out.html', 'w', encoding='utf-8').write(s)
print('ok', len(s), 'cal', len(CAL))
