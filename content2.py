# Contenido nuevo (20 dic 2026, noche): 4 videos de marca personal aplicados a Iker
FUENTES2 = '''Esta sección sale de cuatro videos que mandaste el 20 de diciembre, aplicados a tu caso:

- **Pedro Buerbaum**, sobre qué es una marca personal: autoridad, oferta, nicho y su método CORE.
- **Víctor Heras**, sobre dejar un empleo y empaquetar lo que sabes.
- **Ana, de la agencia Tu Madre**, sobre posicionamiento y los primeros 90 días.
- **Sergio Beguería, del Instituto de Marca Personal**, en su formación gratuita de más de 4 horas: niveles de consciencia, viralidad, embudo, oferta y comunidad.

Lo que dicen ellos está marcado como su consejo; cómo lo aterrizas tú es una propuesta para que la ajustes.'''

# ---------------- POSICIONAMIENTO ----------------
POS_HERO = '''<div class="card a18-hero"><div class="eyebrow">Posicionamiento · tu mapa</div>
<h2 class="a18-big">Famoso en tu sector,<br><em>no para todos.</em></h2>
<p class="a18-lead">"Año 18" es tu historia. Tu nicho es más pequeño y más claro: construir negocios reales desde cero siendo joven, empezando por conseguir clientes con habilidades digitales.</p>
<div class="angles">
<div><small>Tu ángulo para la audiencia</small><b>Ayudo a jóvenes sin dinero ni contactos a conseguir su primer cliente con una habilidad digital, enseñándoles cómo lo hago yo desde Tepic.</b></div>
<div><small>Tu ángulo para Vantia</small><b>Ayudo a negocios de Tepic a conseguir más clientes con una página y un WhatsApp que contesta solo.</b></div>
</div></div>'''

POS_PREG = '''Ana dice que el posicionamiento se define con tres preguntas antes de grabar, y que la mayor parte del trabajo está en la tercera.

**1. ¿A qué juego juegas?** Hay dos: hacerte famoso para todo el mundo o hacerte conocido dentro de tu sector y convertir bien. El segundo es más rápido desde cero y deja más dinero por seguidor. Ana avisa que empezar concreto y abrirte después es posible, pero al revés casi nunca sale. Pedro lo explica con Punta Cana: los "resorts todo incluido" (los perfiles generalistas) ya están construidos; lo que hoy funciona es el hotel de nicho. **Tu juego: el segundo.**

**2. ¿A quién le hablas?** A dos personas, y cada video tiene que servirle al menos a una:

- **El que te sigue:** un chavo de 16 a 25 años que quiere su propio dinero y no sabe por dónde empezar.
- **El que te paga:** el dueño de un negocio de Tepic que necesita más clientes y no tiene tiempo para internet.

Ese es tu filtro de cliente ideal: si una idea no le sirve a ninguno de los dos, no se graba.

**3. ¿Cuál es tu ángulo?** Es la frase "ayudo a [estas personas] a conseguir [esto] mediante [este método]". Tus dos ángulos están arriba. Los cuatro pilares de abajo los completan.'''

DIANA = [
 ('Centro', 'Conseguir clientes vendiendo servicios digitales e IA a negocios locales', 'Demo gratis · Construyo en 1 hora · IA para negocios'),
 ('Anillo 2', 'Emprender joven desde cero: Vantia y la tienda', 'Tienda desde cero · Producto en prueba · El no de la semana'),
 ('Anillo 3', 'Dinero, disciplina y sistema a los 18', 'Semana XX · el marcador'),
 ('Anillo 4', 'Tu cuerpo y tu vida', 'De 91 a 80 · historias'),
 ('Fuera', 'Negocios y motivación en general', 'No es tu terreno todavía'),
]
def diana_html():
    rings = ''.join(f'<div class="dn-r dn-{i}"></div>' for i in range(5))
    rows = ''.join(f'<div class="dn-row"><span class="dn-dot dn-d{i}"></span><div><small>{a}</small><b>{b}</b><span>{c}</span></div></div>' for i, (a, b, c) in enumerate(DIANA))
    return f'<div class="dn"><div class="dn-vis" aria-hidden="true">{rings}</div><div class="dn-list">{rows}</div></div>'

DIANA_MD = '''Ana dibuja tu sector como una diana. Cuanto más cerca del centro estás, más rápido dominas ese espacio, porque compites en un terreno más chico. Con autoridad y resultados te vas abriendo a los anillos de afuera.

Ella pide que la marca encaje en cuatro cosas. Así estás hoy:

| Encaje | Cómo estás | Qué falta |
| --- | --- | --- |
| Contenido | Tus series ya viven en el centro y el anillo 2 | Que el cuerpo no pase del 20% |
| Público | Claro: el que te sigue y el que te paga | Nada |
| Lo que vendes | Vantia, con paquetes y precios | La guía para la audiencia, cuando la valides |
| Resultados que puedes demostrar | Demos hechas, todavía sin un cliente publicado | Por eso el marcador y las demos son tu prueba |'''

PLANETA_MD = '''Sergio usa la imagen de un planeta con satélites. El planeta es tu tema y se lleva del 70 al 80% de tus videos. Los satélites son lo que te hace humano, y sirven de ejemplo para tu tema o viven en historias.

- **Tu planeta:** construir negocios a la vista (lunes, la tienda de los miércoles y el marcador del domingo).
- **Tus satélites:** el cuerpo (De 91 a 80, miércoles alternos), Tepic, tus gustos, tus errores y lo que no sabes.

Su consejo para crear comunidad es enseñar vulnerabilidad: lo que no te sale, lo que te da miedo y un "no lo sé" cuando no lo sabes. Si cuentas en qué no eres bueno, la gente te cree más en lo que sí. En historias funciona responder preguntas sobre ti, compartir capturas de mensajes que te mandan y documentar tu día de trabajo. Lo que para ti es aburrido, para casi todos es algo que nunca han visto.'''

NIVELES_MD = '''Sergio divide a la gente según qué tan consciente es de su problema. Solo compra la persona del último nivel, y casi todo el contenido viral le habla a los primeros. Él piensa primero en lo que vende y de ahí se va hacia atrás.

| Nivel | Lo que piensa | Tus series | Para qué |
| --- | --- | --- | --- |
| 1 · No ve el problema | "Me gustaría tener mi propio dinero algún día" | POV: 18 años · Semana XX · De 91 a 80 | Alcance |
| 2 · Ve el problema | "No sé cómo conseguir clientes" o "mi negocio no aparece en internet" | El no de la semana · Pregúntale al de 18 · Tienda desde cero | Conexión |
| 3 · Sabe que hay soluciones | "Necesito una página, aprender IA o vender un servicio" | IA para negocios 01/30 · Construyo en 1 hora · Producto en prueba | Autoridad |
| 4 · Conoce tu solución | "¿Cómo trabaja Iker? ¿Vantia me sirve?" | Demo gratis con la palabra DEMO · casos con permiso · precios reales | Venta |

**Tu regla:** 4 de cada 5 piezas en los niveles 1 a 3, y 1 de cada 5 en el 4. Es la misma regla de llamados a la acción que ya tenías.

**Cuidado con la "cuerda floja" de Sergio:** el video más viral no es el que más autoridad te da. Un POV de tu día puede tener muchas vistas y cero clientes; una demo tiene menos vistas y te trae al dueño de un negocio. Necesitas los dos.'''

CREENCIAS = [
 'No necesitas estar arriba para enseñar: enseñas mientras subes.',
 'Un ingreso sin gastos es media verdad: enseña lo que entró, lo que salió y lo que te quedó.',
 'Tu primer cliente no sale de un curso: sale de una demo que nadie te pidió.',
 'Publicar diario no es ser constante; no faltar a tu cita, sí.',
 'A un negocio no le vendes "IA": le vendes que el WhatsApp conteste solo a las 3 de la mañana.',
]
CREENCIAS_MD = '''Ana dice que destaca quien dice lo que nadie más dice. Las marcas fuertes tienen de 3 a 5 ideas grandes que van contra lo que todos repiten, y las dicen una y otra vez. Su truco es una libreta: cada vez que ves un video de tu sector y piensas "eso no es así", apuntas lo que piensas tú.

**Borradores para ti.** Salen de tu plan y solo sirven si de verdad piensas así; cámbialos o bórralos:'''

PALABRAS_MD = '''El tercer pilar de Ana es que la gente te relacione con ciertas palabras y objetos a fuerza de repetirlos. Ella pregunta: si pudieras comprar una, dos o tres palabras en la cabeza de alguien, ¿cuáles comprarías?

- **Tus tres palabras:** "Año 18", "el marcador" y "la demo".
- **Tus objetos:** la sudadera negra, la pizarra del año, el punto rojo y tu escritorio a las 5:00. Son tus sellos, en la sección Esencia y diferencia.'''

EJES_MD = '''El cuarto pilar es lo que te hace distinto. Ana dice que te puedes diferenciar en cinco cosas y recomienda revisar a 5 o 10 competidores en cada una. Tú ya revisaste a 13 en Referentes.

| Eje | Lo que hace casi todo tu sector | Lo que haces tú |
| --- | --- | --- |
| Tema | "Cómo ganar dinero", en general | Construir negocios reales en Tepic, con números |
| Profundidad | Consejos sueltos | Cada demo, cliente y venta completa, con precios |
| Persona | Emprendedores que ya llegaron, o "cualquiera" | El de 16 a 25 sin dinero ni contactos, y el dueño de negocio local |
| Formato | Hablar a cámara y frases | Trabajo en primera persona, reto con reloj y marcador semanal |
| Cómo se ve | Colores vivos y transiciones | Cine sobrio: negro, un rojo y cámara fija |'''

CHOQUES_MD = '''Así chocan estos consejos con lo que decidiste, y cómo lo resuelves:

- **Cuánto publicas.** Ana propone unos 50 videos en los primeros 60 días para probar recetas, y Sergio pide 3 por semana como mínimo. Con tus 3 videos muy cuidados llegas a 24 el 14 de febrero, así que aprendes más lento. Lo compensas así:
  - Pruebas una receta distinta cada semana.
  - Subes cada video a TikTok, Reels y Shorts.
  - Si en vacaciones te sobra tiempo, sumas pruebas crudas de 15 minutos sin tocar tus tres citas.
- **El nicho.** Los tres empujan a un nicho muy concreto, y "Año 18" junta negocios, tienda y cuerpo. La salida: Año 18 es tu historia, el centro de la diana es tu nicho y el cuerpo es un satélite.
- **Quién te paga.** Pedro dice que un buen nicho tiene clientes con dinero, que ven lo que compran como inversión y no como gasto. El chavo de 16 a 25 casi no tiene dinero ni costumbre de pagar: te da alcance y comunidad. El dueño de negocio sí paga, y ve una página como inversión. Ese es tu dinero de 2027, y por eso la demo con la palabra DEMO es tu serie más importante.
- **YouTube.** Sergio lo pone como la plataforma de la autoridad, con un video a la semana. Con escuela, uno al mes es lo realista; cuando termines en junio, sube a uno por semana.
- **Viral o autoridad.** Tus videos más vistos (POV, vida) no van a ser los que te traigan clientes (demos, precios). Por eso la proporción de 4 a 1.'''

# ---------------- OFERTA ----------------
OF_HERO = '''<div class="card a18-hero"><div class="eyebrow">Oferta y embudo</div>
<h2 class="a18-big">Autoridad + oferta<br><em>= el vehículo.</em></h2>
<p class="a18-lead">Pedro lo resume así: una marca personal no es tener audiencia. Es ser la persona de confianza en algo concreto y tener una oferta que lleve a alguien del punto A al punto B. Esa transformación es tu promesa.</p></div>'''

CORE_MD = '''Pedro usa cuatro pilares, CORE: comunidad, oferta, reputación y ecosistema. Así estás en cada uno:

| Pilar | Qué es | Dónde estás hoy | Siguiente paso |
| --- | --- | --- | --- |
| Comunidad | Gente que quiere pertenecer, no solo audiencia | Empiezas de cero | Historias diarias, contestar todo y el marcador del domingo como cita |
| Oferta | Promesa de A a B con plazo, método propio, bonus y garantía | Vantia tiene paquetes y precios; falta empaquetar la promesa | Terminar la oferta de abajo |
| Reputación | Lo que dicen de ti cuando no estás; te saca de la guerra de precios | Demos hechas, sin un cliente publicado todavía | Tu primer caso, con permiso del cliente |
| Ecosistema | Equipo, herramientas y sistemas que trabajan contigo | Tú solo, esta app y ChatPlace | Plantillas de demo y de mensajes; después, los 2 o 3 amigos que ya tienes en tu plan |'''

OFERTA_MD = '''Sergio lo aprendió de Alex Hormozi (*$100M Offers*): una oferta irresistible depende del mercado, de la oferta y de cómo la presentas. Pedro agrega que la oferta necesita una promesa con plazo y un método con nombre propio.

| Pieza | Lo que dicen | Tu versión (propuesta) |
| --- | --- | --- |
| Mercado | Todo se vende en dinero, salud o relaciones | Dinero: negocios que quieren más clientes y menos mensajes sin contestar |
| Promesa de A a B con plazo | No "te ayudo", sino "en cuánto tiempo" | "Tu negocio con página y WhatsApp que contesta solo, listo en [x] días" |
| Método con nombre | Da confianza y te hace distinto | "Método Demo": 1) demo gratis con tu negocio real, 2) lo ajustamos juntos, 3) lo lanzamos, 4) lo medimos 30 días |
| Bonus | Suben el valor sin bajar el precio | Menú QR o tarjeta NFC, y tu guía de 15 minutos para el cliente |
| Escasez real | Solo si es verdad | "Tomo [x] negocios al mes porque lo hago yo" (eres estudiante: es real) |
| Garantía | Le quita el riesgo al cliente | La demo es gratis y sin compromiso: si no le gusta, no paga nada |

**Precio.** Pedro insiste en que la conversación es de valor percibido, no de precio. Lo que te saca de la guerra de precios es la reputación, no un descuento.'''

ESC_VANTIA = [
 ('0', 'Demo gratis', 'Sin compromiso, con su negocio real', 'La prueba'),
 ('1', 'Chatbot Básico o Menú QR', 'Chatbot: $3,500 + $600 al mes · Menú QR como producto gancho', 'La entrada'),
 ('2', 'Página web profesional', '$9,997 · o chatbot Agenda $5,800 + $900 al mes', 'El paquete'),
 ('3', 'Pack Vantia', 'Página, bot, QR y NFC · $16,900 + $3,900–5,900 al mes', 'Lo completo'),
 ('4', 'Agente de voz con IA y anuncios', '$10,000–20,000 + mensualidad · Google Ads y SEO mensual', 'El más alto'),
]
def ladder_html(items):
    return '<div class="ladder">' + ''.join(f'<div class="ld" style="--i:{i}"><span class="ld-n">{n}</span><div><b>{t}</b><span>{p}</span></div><small>{r}</small></div>' for i, (n, t, p, r) in enumerate(items)) + '</div>'

ESC_VANTIA_MD = '''Pedro pone el ejemplo de una agencia de redes para restaurantes. Si llegas ofreciendo todo por 7,000 € al mes, nadie te compra. Si empiezas con un plan de 350 € al mes, das resultados y vas subiendo (rebranding, influencers, anuncios), el mismo cliente termina pagando los 7,000. Cada escalón se gana con resultados del anterior.

Las mensualidades son lo que Víctor llama valor de vida del cliente: lo que te deja en todo el tiempo que trabaja contigo, no solo en la primera venta. Los precios de la escalera son los que ya definiste para Vantia.'''

ESC_AUD = [
 ('0', 'Contenido y regalo por palabra clave', 'Gratis · guía "Tu primer cliente con IA"', 'Confianza'),
 ('1', 'Guía digital', 'Precio bajo · [x]', 'Primer pago'),
 ('2', 'Reto o comunidad', 'Por ejemplo, "30 días para tu primer cliente"', 'Después de validar'),
 ('3', 'Acompañamiento', 'Cuando tengas casos que enseñar', 'Más adelante'),
]
ESC_AUD_MD = '''Con tu audiencia, la escalera va más despacio. Sergio empezó con un producto barato que no quemaba su imagen (un reto de 7 días a 7 €, al que entraron 910 personas). Después vendía un reto de 12 semanas y al final un retiro de 20 lugares.

- **Antes de construir cada escalón, valídalo.** Abre una lista de espera, haz una preventa con reserva o pregunta en historias. Pedro lo explica con la preventa de un robot: si esperaban 3,000 reservas y llegan 120, no se fabrica.
- **El cuerpo no se vende.** No eres entrenador. Si algún día lo monetizas, Sergio lo hizo con coproducción (él ponía la audiencia y un entrenador certificado el conocimiento) o con afiliación (cobras una comisión por recomendar a alguien bueno).'''

EMBUDO = [
 ('Video', 'Una demo o un "IA para negocios" con el llamado: "Si tienes un negocio en Tepic y quieres ver cómo se vería el tuyo, comenta DEMO".'),
 ('ChatPlace', 'Manda el mensaje automático y abre la conversación. Cada comentario empuja el video y es un posible cliente.'),
 ('Mensaje directo', 'Preguntas antes de vender: "¿Qué negocio tienes? ¿Cómo te llegan hoy los clientes? ¿Qué te gustaría que pasara?"'),
 ('Invitación', '"Déjame enseñarte cómo lo haría yo si fuera tu negocio, y te cuento cómo trabajo por si te interesa." Una llamada o visita gratis.'),
 ('Demo y propuesta', 'Le das ideas que pueda usar aunque no te compre. Al final pides permiso: "¿Te cuento cómo te puedo echar una mano?" y propones el escalón que le toca.'),
 ('Caso', 'Si compra y le funciona, con su permiso se vuelve tu siguiente video.'),
]
def embudo_html():
    return '<div class="funnel">' + ''.join(f'<div class="fn"><span class="fn-n">{i+1:02d}</span><div><b>{t}</b><span>{d}</span></div></div>' for i, (t, d) in enumerate(EMBUDO)) + '</div>'
EMBUDO_MD = '''Este es el embudo de Sergio, puesto en tu palabra DEMO. Él dice que funciona con 100 o 1,000 seguidores si son la gente correcta. Vender, para él, es dar información para que la persona decida si le sirve, y la reciprocidad hace el resto: quien recibió mucho gratis confía más.'''

PRIMEROS_MD = '''Víctor da tres ideas para conseguir los primeros clientes:

- **Empieza por tu círculo.** Avisa a tu familia y amigos de lo que haces: quizá ellos no lo necesitan, pero conocen a alguien que sí.
- **Aprovecha el hueco.** Muchos negocios de Tepic no tienen web ni redes bien hechas. Es justo lo que ya haces con las demos.
- **Habla del deseo, no de la herramienta.** No vendas "un chatbot con IA"; vende "que tu WhatsApp conteste solo y no pierdas clientes de noche". En tu contenido para jóvenes pasa igual: "cómo conseguir tu primer cliente" interesa más que "qué es un CRM".'''

BENEF_MD = '''Pedro cuenta lo que una marca personal le da a un negocio, más allá de los clientes gratis:

- **Ventas más cortas:** el cliente ya te conoce y no hay que ganarse su confianza en la llamada.
- **Citas a las que sí llegan:** en su inmobiliaria llega el 91% de la gente que agenda, contra 30 a 40% de la competencia.
- **Validar antes de lanzar,** preguntándole a tu gente con una lista de espera o una preventa.
- **Anuncios más baratos** cuando sale tu cara.
- **Oportunidades que llegan solas:** tu trabajo pasa de buscarlas a filtrarlas.

Hoy no tienes ninguna de estas ventajas. Son la razón para no fallar ni un domingo.'''

# ---------------- RECETAS (plan de contenido) ----------------
RECETAS = [
 ('demo', 'Demo gratis', 'Una web para un negocio real que no la pidió', 'Documental con reacción', 'iPhone a la altura del pecho, en la calle y en el negocio', 'Lunes'),
 ('ia', 'IA para negocios', 'Un problema de un negocio resuelto con IA', 'Tutorial con pantalla', 'Escritorio, grabación de pantalla y tu voz', 'Lunes'),
 ('reloj', 'Construyo en 1 hora', 'Una página hecha contra el reloj', 'Reto con cronómetro', 'Escritorio en plano abierto, en tripié', 'Lunes'),
 ('tienda', 'Tienda desde cero', 'La tienda con Uziel, con números', 'Documental por capítulos', 'Pantalla, producto y conversación', 'Miércoles'),
 ('cuerpo', 'De 91 a 80', 'Tu cambio físico con fecha', 'Revisión con báscula', 'Báscula, espejo y gym', 'Miércoles'),
 ('marcador', 'Semana XX', 'Tus números de la semana', 'Marcador a cámara', 'Escritorio en tripié, de cine', 'Domingo'),
]
RECETAS_MD = '''Ana llama "receta" a una combinación de tema, formato y puesta en escena. Lo normal es tener de 3 a 4 temas, de 1 a 3 formatos y de 1 a 3 puestas en escena, que dan de 5 a 10 recetas. Su plan de 90 días tiene dos fases:

- **Fase 1, probar:** del 21 de diciembre a la puerta 2 (14 de febrero).
- **Fase 2, apostar por lo que funciona:** desde el 15 de febrero.

Cada domingo, marca en cada receta las cuatro preguntas de Ana. La que cumpla las cuatro se queda; la que lleve tres semanas sin funcionar, se va.'''
REVISION = [
 'Mira, video por video, cuánta gente se detuvo en los primeros 3 segundos y cuánto del video vio en promedio. Sergio lo resume así: lo que hace viral un video es cuánta gente se detiene a verlo más cuánto lo ve.',
 'Lee comentarios y mensajes: ¿quién te escribe? Entra a perfiles de quien te empezó a seguir para ver si es tu cliente ideal.',
 'Apunta qué receta tenían los videos que mejor funcionaron, y marca las cuatro preguntas de cada receta.',
 'Refuerza lo que funciona y quita lo que no. Las recetas también se gastan: cuando una deje de destacar, vuelve a probar.',
 'Deja dos videos de ventaja listos para la semana siguiente, como hace Sergio con su equipo.',
]

# ---------------- MÉTODO VIRAL (lo que suma Sergio) ----------------
VIRAL_MD = '''**La fórmula.** Para Sergio, que un video se vuelva viral depende de dos cosas: cuánta gente se detiene a verlo (en YouTube, cuánta da clic en la miniatura) y cuánto del video ve en promedio.

- **Cuánta gente se detiene:** en TikTok y Reels se decide en los primeros 3 segundos. En YouTube, entre 5% y 10% de clics es normal o bueno.
- **Cuánto del video ve:** sube con giros, historias, ejemplos, cambios de energía o de música, gráficos y experimentos.

**El gancho, en los primeros 3 a 5 segundos,** hace tres cosas:

1. Que se sepa de qué va el video.
2. Que confirme la promesa del título: repítelo con otras palabras.
3. Que abra un tema y lo deje a medias.

**El inicio de un reel tiene cuatro piezas:**

- **Las primeras palabras.**
- **El lugar:** grabas donde pasa la historia, como el negocio, el escritorio o el gym. Sergio grabó un consejo de salud junto a una sauna y sin camiseta; en un cuarto con una sudadera, dice, no habría funcionado.
- **Lo que se ve.**
- **El valor:** que a la persona le haya valido la pena, ya sea por educación, inspiración o entretenimiento. Si le das más de lo que esperaba, el siguiente clic llega solo.

**90% idea y 10% grabación.** Sergio pasa casi todo su tiempo validando la idea. En su lista no guarda ideas sueltas, sino títulos escritos como van a quedar, con números y mayúsculas. Si no puedes escribir el título, la idea todavía no está.

**Tres tipos de título que le funcionan:**

- **Cómo resolver algo concreto,** con una coletilla: "desde casa", "en 90 días", "a los 18".
- **El mejor:** "La mejor forma de conseguir tu primer cliente".
- **Una lista con número impar:** "5 negocios de Tepic que…".

Pon con mayúscula inicial solo las palabras importantes, para que el ojo las lea primero.

**Miniatura de YouTube (tu video del mes)** con tres elementos:

- **Tu cara,** bien iluminada.
- **El elemento del tema,** como la pantalla, la báscula o el negocio.
- **Un texto corto que no repita el título** y que dé el último empujón para hacer clic.

**El punto medio entre viral y nicho.** Si te vas a lo muy general, te ve mucha gente que nunca te va a comprar. Si te vas a lo muy técnico, no te ve nadie. Habla para quien no te conoce y con palabras que todos entienden: "cómo hace un negocio para que su WhatsApp conteste solo" y no "cómo configurar un agente con RAG". Víctor lo dice igual: el contenido sale del deseo principal de la persona, no de lo que tú sabes.

**Habla desde tu experiencia.** "A mí me pasó" o "con este cliente funcionó" no se puede discutir, y un consejo general sí.

**Investiga como creador, no como consumidor:**

- Busca tu tema en TikTok, YouTube e Instagram, también en otros idiomas.
- Ordena por los más populares y apunta de qué hablan, cómo empiezan y cómo están grabados.
- Saca formatos, no copies frases: tier list, preguntas y respuestas, un día de trabajo, ASMR.

**Constancia.** Sergio siempre tiene dos o tres videos de ventaja.'''
