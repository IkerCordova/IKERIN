# -*- coding: utf-8 -*-
# Versión única del plan de contenido: Fase 0, cola con guiones completos, YouTube mensual y sistema para actualizar.

# ---------------- Fase 0: crear perfiles ----------------
USER = 'ikercordova'
USER_ALT = ['soyikercordova', 'ikercordovamata', 'ikercordovaoficial']
NAMES = [
    ('Iker Córdova | Negocios a los 18', 'Recomendado: tu nombre y la palabra que te busca la gente.'),
    ('Iker Córdova | Emprendedor', 'La palabra que más se busca; menos tuya.'),
    ('Iker Córdova | Año 18', 'La más de marca, pero nadie busca "Año 18" todavía.'),
    ('Iker Córdova | Webs e IA', 'Si un día el nicho se cierra hacia Vantia.'),
]
BIO_IG = [
    ('Gancho', '18 años. 365 días construyendo negocios y cuerpo'),
    ('Respaldo', 'Fundé Vantia: webs e IA para negocios'),
    ('Qué ofreces', 'Números reales cada domingo'),
    ('Llamado', 'DEMO por mensaje = tu web gratis ↓'),
]
BIO_IG_ALT = [
    ['18 años · Tepic · Día [x]/365', 'Construyo Vantia (webs e IA) y una tienda', 'Te enseño todos mis números', 'DEMO por mensaje = web gratis ↓'],
    ['Negocios y gym a los 18, con números', 'Fundé Vantia: webs e IA para negocios', 'Marcador cada domingo 8 PM', 'Escríbeme DEMO ↓'],
]
BIO_TT = '18 años. 365 días construyendo negocios y cuerpo. Escríbeme DEMO ↓'
BIO_TT_ALT = ['Negocios y cuerpo a los 18. Todo con números. DEMO = web gratis', 'Año 18 · Día [x]/365 · Webs e IA para negocios · DEMO ↓']
BIO_YT = ('Tengo 18 años, vivo en Tepic, Nayarit, y me di 365 días para construir mis negocios y mi cuerpo, con todos los números a la vista. '
          'Fundé Vantia, donde hago páginas web e inteligencia artificial para negocios, y con mi socio Uziel lanzamos una tienda en línea desde cero. '
          'Aquí sube un video largo al mes: el cierre de cada mes con lo que entró, lo que salió, los kilos y lo que aprendí. '
          'Los reels salen lunes, miércoles y domingo a las 8 PM en TikTok e Instagram. Todavía no. Pero voy.')
DESTACADAS = [('Quién soy', 'Tu presentación del día 1 y por qué empezaste'), ('Año 18', 'Cada marcador del domingo'), ('Demos', 'Las webs y bots que hiciste, con permiso'),
              ('Precios', 'Tus paquetes de Vantia con precio'), ('Tienda', 'La tienda con Uziel, lo que se pueda mostrar'), ('91 → 80', 'Báscula y fotos de progreso')]
DESTACADAS_ALT = [('Preguntas', ''), ('Precios', ''), ('Proceso', ''), ('Reseñas', 'solo cuando tengas reseñas reales')]

# grupos: (titulo, [ (id, titulo, detalle_md) ])
F0 = [
 ('Decide antes de abrir nada', [
  ('usuario', 'Tu usuario: el mismo en todas', f'**@{USER}** en Instagram, TikTok y YouTube, sin números ni símbolos: si alguien te escucha decirlo, lo encuentra. Revisa hoy que esté libre en las tres. Si está ocupado en alguna, usa la misma alternativa en todas: ' + ', '.join(f'**@{u}**' for u in USER_ALT) + '. Ojo: Córdova con **v**.'),
  ('nombre', 'Tu nombre con una palabra que se busca', 'El campo de nombre sí aparece en el buscador. Pon tu nombre y una palabra que la gente busca.'),
  ('foto', 'Tu foto de perfil', 'Hombros para arriba, hoodie negra, fondo oscuro liso, luz a 45° y la cara ocupando dos terceras partes del círculo. La misma foto en las tres redes. Cómo tomarla, paso a paso, en **Cómo grabar → Fotos**.'),
  ('bio', 'Tu bio en 4 líneas', 'Gancho, algo que te respalde, qué ofreces y el llamado. Sin inventar respaldo: “Fundé Vantia” es real; “+100 clientes” no lo es todavía.'),
  ('enlace', 'Tu enlace', 'Al principio, uno solo: WhatsApp con el mensaje escrito, **wa.me/52[tu número]?text=DEMO**. Cuando tengas más que enseñar, una página de enlaces hecha por ti en Vantia (eso también es un video).'),
 ]),
 ('Instagram', [
  ('ig-cuenta', 'Cuenta de creador', 'Configuración → Tipo de cuenta → Cambiar a cuenta profesional → **Creador** (no Empresa: la de empresa limita la música). Categoría: Emprendedor o Creador digital.'),
  ('ig-perfil', 'Foto, nombre, bio y enlace', 'Copia los textos de arriba. Revisa que la bio no se corte en el celular.'),
  ('ig-calidad', 'Subir en máxima calidad', 'Configuración → Uso de datos y calidad de contenido multimedia → activa **Subir con la máxima calidad**. Sin esto, tus tomas de cine se ven lavadas.'),
  ('ig-dest', 'Destacadas con portada negra', 'Crea las destacadas aunque al principio tengan una sola historia. Portada: círculo negro, ícono blanco de línea y un punto rojo. Las haces en Canva o en el iPad en 10 minutos.'),
  ('ig-demo', 'Respuesta automática a DEMO', 'Configura ChatPlace (o ManyChat) para que, cuando alguien comente o escriba **DEMO**, reciba un mensaje con dos preguntas: qué negocio tiene y su Instagram o Google Maps. Tú contestas en persona después.'),
 ]),
 ('TikTok', [
  ('tt-cuenta', 'Cuenta personal, no de empresa', 'Déjala como cuenta personal para poder usar los sonidos en tendencia; la de empresa solo deja música comercial. Activa las estadísticas en Herramientas para creadores.'),
  ('tt-perfil', 'Foto, nombre y bio', 'TikTok da 80 caracteres de bio. Si todavía no te deja poner enlace (TikTok lo abre a partir de cierto número de seguidores), la bio manda a Instagram.'),
 ]),
 ('YouTube', [
  ('yt-canal', 'Canal con el mismo usuario', f'Crea el canal con el identificador **@{USER}**, la misma foto y la descripción de abajo. Banner de 2560 × 1440 con lo importante en el centro (1546 × 423): “AÑO 18 · cierre de mes, el último domingo”.'),
  ('yt-shorts', 'Tus reels también como Shorts', 'Sube el mismo reel como Short el día que lo publicas. El video largo sale el último domingo de cada mes.'),
 ]),
 ('WhatsApp y cuidados', [
  ('wa', 'WhatsApp Business listo', 'Mensaje de bienvenida para quien llega con DEMO: “¡Qué onda! Soy Iker. Cuéntame qué negocio tienes y te armo una demo gratis.” Catálogo con tus paquetes de Vantia.'),
  ('cuidados', 'Lo que nunca sale en cámara', 'Tu calle, el frente de tu casa y la placa del coche. Saldos, tarjetas y dónde guardas el dinero. Compañeros de la escuela sin su permiso. Clientes y Uziel, solo con permiso.'),
 ]),
 ('Día 0: arranca con colchón', [
  ('colchon', 'Ten 3 reels grabados antes de publicar el primero', 'Graba en lote la presentación, el primer miércoles y el primer domingo. Así, si una semana se complica, no se cae tu cita.'),
  ('dia0', 'Historias del día 0: “abro mis perfiles con 0 seguidores”', 'Graba la pantalla mientras creas los perfiles y súbelo en historias: 0 seguidores, el usuario, la foto. Es la prueba de que todo lo haces tú desde cero, y en un año va a valer oro.'),
  ('inicio', 'Elige tu lunes de arranque', 'Abajo eliges el lunes en que sale tu presentación. Desde ese día tu plan corre solo: lunes, miércoles y domingo a las 8 PM.'),
 ]),
]

# ---------------- Guiones ----------------
# lane: L lunes (negocios) · M miércoles (tienda o cuerpo) · D domingo (Semana XX)
# v: variantes [(clave, lo que dices, texto en pantalla, primera imagen)]
P = []
def piece(**k):
    P.append(k)

# ===== LUNES =====
piece(id='p1', lane='L', serie='Presentación', tit='Día 1: me doy 365 días', obj='Conexión', prod='De cine', set='cine', dur='45–60 s',
 loop=('¿Lo voy a lograr o voy a ser otro que lo dijo y no lo hizo?', 'No se cierra hoy: se cierra en 365 días. Cada domingo das una pista, y por eso te siguen.'),
 v=[('A', 'Tengo 18 años, vivo en Tepic y hoy empiezo un año que voy a grabar completo: 365 días para construir mis negocios y mi cuerpo. Con todos los números, incluido el dinero.', 'DÍA 001 / 365', 'Tu mano escribiendo “001” en la pizarra, con la luz roja al fondo.'),
    ('B', 'Hoy tengo [0] clientes, [91] kilos y $[x] en mi negocio. En 365 días vas a ver si cambió algo.', '0 clientes · 91 kg · $[x]', 'El marcador vacío en la pizarra.'),
    ('C', 'Me puse una apuesta: si cumplo mis metas, el día de mi cumpleaños me voy a Londres. Si no, te enseño por qué no.', '¿Londres o no?', 'Tu pasaporte o una foto de Londres en la Mac.')],
 esc=['Toma de las 5:00 · Celular con la alarma, cuarto oscuro, solo el LED rojo al fondo. Sin voz, sonido real.',
      'A cámara, escritorio de cine · Dices el gancho mirando a la lente.',
      'Pantalla de la Mac · “Esto es Vantia: webs e IA para negocios.” “Y esto, la tienda que lanzo con mi socio en enero.”',
      'Báscula, desde arriba · Pies y número: “Y esto: 91 kilos. Meta: 80 el 31 de marzo.”',
      'A cámara · Las reglas: “Cada domingo a las 8 PM subo el marcador: lo que entró, lo que salió y lo que aprendí. Si algo no sale, te enseño por qué.”',
      'Pizarra · Escribes “Todavía no. Pero voy.” y apagas la luz.'],
 broll='Te pones la hoodie negra, manos en el teclado, Tepic al amanecer (sin tu calle).',
 cta='Sígueme si quieres ver si lo logro. El domingo, el primer marcador.',
 cap='Día 1 de 365. Tengo 18 años, vivo en Tepic y voy a documentar cómo construyo mis negocios (páginas web e IA para negocios, y una tienda en línea) y cómo bajo de 91 a 80 kg. Todo con números reales.', tags='#emprender #emprendedor #negocios #tepic #año18',
 hist=['Detrás: la pizarra antes de grabar y tu set armado', 'Encuesta: ¿llego a 80 kg el 31 de marzo? Sí / No', 'El primer comentario que te llegue, contestado'],
 port='DÍA 001 / 365', prueba='Tu báscula real, tu pantalla de Vantia y el permiso de Uziel para mencionar la tienda.')

piece(id='p4', lane='L', serie='Demo gratis', tit='Le hice una web sin que me la pidiera', obj='Alcance', prod='Crudo cuidado', set='calle', dur='40–50 s',
 loop=('¿Qué me va a decir cuando se la enseñe?', 'La reacción va al final, nunca al principio.'),
 v=[('A', 'Le hice una página web a un [estudio de tatuajes] de Tepic sin que me la pidiera. Esto pasó cuando se la enseñé.', 'Le hice una web SIN que me la pidiera', 'Punto de vista caminando hacia el negocio.'),
    ('B', 'Este negocio tiene [x] reseñas en Google y ninguna página web. Le hice una en [x] horas y se la llevé.', '[x] reseñas · 0 página web', 'Su ficha de Google Maps en la pantalla.'),
    ('C', 'Le hice una web gratis a un negocio y me dijo que no. Te enseño por qué.', 'Me dijo que NO', 'Tu cara saliendo del negocio.')],
 esc=['Punto de vista · Caminas al negocio con el iPhone a la altura del pecho, modo Acción. Tu voz encima con el gancho.',
      'Pantalla · Su Google Maps o Instagram y lo que le falta: horario, precios, botón de WhatsApp.',
      'Pantalla y manos · La construcción en cámara rápida (grabación de la Mac) y tus manos desde arriba.',
      'Calle · Le enseñas la demo en el celular. Su reacción solo si te da permiso; si no, tu cara al salir y lo cuentas.',
      'A cámara, afuera · Lo que dijo, sin adornar, y lo que sigue.'],
 broll='El letrero (con permiso), la demo en el celular, tu mano dándole el QR.',
 cta='¿Tienes negocio? Escríbeme DEMO y te hago la tuya gratis.',
 cap='Le hice una página web a un negocio de Tepic sin que me la pidiera y se la enseñé. Así se ve la demo y esto me dijo. Si tienes negocio, escríbeme DEMO.', tags='#paginaweb #negocioslocales #tepic #emprender',
 hist=['Antes de entrar: los nervios, 10 segundos', 'La demo en pantalla, sin datos privados', 'Caja de preguntas: ¿qué negocio de Tepic sigue?'],
 port='WEB SIN QUE ME LA PIDIERAN', prueba='Una demo real terminada y el permiso del dueño para salir en cámara. Sin permiso, ni su cara ni su nombre.')

piece(id='p7', lane='L', serie='IA para negocios 01/30', tit='El bot que contesta a las 3 AM', obj='Autoridad', prod='Crudo cuidado', set='pantalla', dur='30–40 s',
 loop=('¿Qué pasa cuando alguien le escribe a un negocio a las 3 AM?', 'Al final: le contesta en segundos y le toma el pedido o la cita.'),
 v=[('A', 'Son las 3 AM y alguien le escribe a una pizzería preguntando si tienen servicio a domicilio. Nadie contesta. Hasta hoy.', 'IA 01/30 · el bot de las 3 AM', 'Un mensaje entrando a las 3:02 AM.'),
    ('B', 'Un negocio pierde clientes cada noche y no lo sabe. Te enseño el bot que lo arregla, en tres pasos.', 'IA 01/30', 'El celular de un negocio con mensajes sin leer.')],
 esc=['Pantalla del iPhone · Escribes al bot desde tu número de prueba (si no son las 3 AM, ponlo en texto: “prueba”).',
      'Pantalla de la Mac · Paso 1: las preguntas que más le hacen (menú, horario, envíos). Paso 2: cómo se las enseñas al bot. Paso 3: la respuesta con el botón para pedir o agendar.',
      'A cámara, corto · “Esto es el Chatbot Básico: $3,500 y $600 al mes.” Solo si quieres decir el precio; el precio da confianza.',
      'Cierre · “01 de 30. Quedan 29.”'],
 broll='Manos con el iPhone desde arriba, la Mac con el panel del bot.',
 cta='Si lo quieres en tu negocio, escríbeme DEMO.',
 cap='IA para negocios 01/30: cómo hacer que el WhatsApp de un negocio conteste solo a las 3 AM. Chatbot para WhatsApp explicado en 3 pasos.', tags='#chatbot #whatsappbusiness #inteligenciaartificial #negocios',
 hist=['Encuesta: ¿le escribirías a un negocio a las 3 AM?', 'El tip completo, paso a paso, en 3 historias'],
 port='IA 01/30 · EL BOT DE LAS 3 AM', prueba='Un bot funcionando, aunque sea de prueba. Si es de un cliente, con permiso y sin datos de sus clientes.')

piece(id='p10', lane='L', serie='Construyo en 1 hora', tit='Una web para un gym en 60 minutos', obj='Alcance', prod='Crudo cuidado', set='pantalla', dur='45 s',
 loop=('¿Me da tiempo?', 'El reloj se ve todo el video; la respuesta es el minuto final.'),
 v=[('A', 'Tengo 60 minutos para hacerle una página web a un gym de Tepic. Empieza el reloj.', '60:00', 'Tu dedo arrancando el cronómetro en el iPad.'),
    ('B', '¿Se puede hacer una web que venda en una hora? Lo intento con un gym real.', '¿1 HORA?', 'El gym por fuera.')],
 esc=['Desde arriba · Arrancas el cronómetro del iPad; se queda en la esquina todo el video.',
      'Pantalla · 00:00–15:00: horarios, precios, ubicación y botón de WhatsApp. Cortes rápidos.',
      'A cámara, de lado · El obstáculo real, lo que no salió. Sin actuarlo.',
      'Pantalla · 45:00–60:00: diseño en negro, fotos y la versión de celular.',
      'Resultado · La web en el iPhone, bajando despacio. ¿Llegaste? Dilo con el minuto exacto.'],
 broll='El reloj del iPad, tu cara de lado con la luz roja al fondo, el café.',
 cta='Si quieres la de tu negocio, escríbeme DEMO.',
 cap='Reto: página web para un gym en 60 minutos. ¿Lo logré? Páginas web para negocios hechas con IA.', tags='#paginaweb #diseñoweb #gym #reto',
 hist=['Minuto 30: cómo vas', 'El final sin cortes', 'Encuesta: ¿qué negocio sigue?'],
 port='WEB EN 60:00', prueba='Un gym real (con permiso si lo nombras) y un reloj real. Si te pasaste del tiempo, lo dices.')

piece(id='p13', lane='L', serie='El no de la semana', tit='Me dijeron que no [x] veces', obj='Conexión', prod='Crudo cuidado', set='camara', dur='30 s',
 loop=('¿Qué me enseñó el último no?', 'La lección va al final, y abres el siguiente: “el lunes te digo si funcionó”.'),
 v=[('A', 'Esta semana me dijeron que no [x] veces. El último me enseñó algo que nadie te dice de vender.', '[x] NO esta semana', 'La pizarra con rayitas.'),
    ('B', 'Me colgaron a los [x] segundos. Cambié una sola frase.', 'Me colgaron en [x] s', 'Tu celular con la llamada terminada.')],
 esc=['A cámara, escritorio · La pizarra: cada no es una raya.',
      'A cámara · El no más fuerte, con lo que te dijeron, sin el nombre del negocio.',
      'Pantalla · La frase de antes y la de después, en las notas del iPhone.',
      'A cámara · Qué cambias. “El lunes te cuento si funcionó.”'],
 broll='Tu mano tachando en la pizarra.',
 cta='¿Cuál es el no que más te ha dolido? Te leo.',
 cap='El no de la semana: [x] rechazos vendiendo páginas web y la frase que cambié. Vender a negocios locales a los 18.', tags='#ventas #emprender #rechazo',
 hist=['La pizarra con los no', 'Pregunta: ¿qué te da más miedo al vender?'],
 port='[x] NO ESTA SEMANA', prueba='Rechazos reales y contados. Nunca expongas al negocio que te dijo que no.')

piece(id='p16', lane='L', serie='IA para negocios 02/30', tit='Menú digital con QR en una tarde', obj='Autoridad', prod='Crudo cuidado', set='pantalla', dur='35 s',
 loop=('¿Cuánto tarda un menú digital?', 'El tiempo real, al final.'),
 v=[('A', 'IA 02/30: cómo le hago el menú digital con QR a un restaurante en una tarde.', 'IA 02/30 · menú QR', 'Un menú de papel manchado.'),
    ('B', 'Cada vez que un restaurante cambia un precio, imprime otra vez el menú. Este se cambia desde el celular.', 'Adiós menú de papel', 'Alguien escaneando un QR.')],
 esc=['Desde arriba · El menú impreso sobre la mesa.', 'Pantalla · Foto del menú → la IA lo pasa a texto → tu plantilla en negro.',
      'Desde arriba · El QR en la mesa y el iPhone escaneándolo; el menú se abre.', 'A cámara · “Quedan 28.”'],
 broll='El QR sobre la mesa, mano con el celular.', cta='Si tienes restaurante o café, escríbeme DEMO.',
 cap='IA para negocios 02/30: menú digital con código QR para restaurante, hecho en una tarde.', tags='#menudigital #restaurantes #codigoqr #ia',
 hist=['Antes y después del menú', 'Encuesta: ¿menú de papel o QR?'],
 port='IA 02/30 · MENÚ QR', prueba='Un menú real: uno de prueba tuyo o el de un cliente con permiso (el del café-librería es el ejemplo perfecto si te dejan).')

piece(id='p19', lane='L', serie='Demo gratis', tit='[x] negocios en una tarde', obj='Oportunidad', prod='Crudo cuidado', set='calle', dur='45 s',
 loop=('¿Cuántos dijeron que sí?', 'El contador sube en pantalla; el sí (o el casi) va al final.'),
 v=[('A', 'Fui a [x] negocios de Tepic con una demo en el celular. Esto me dijeron.', '[x] negocios · 1 demo', 'Tus pies caminando, modo Acción.'),
    ('B', 'Así se ve prospectar en la calle a los 18: [x] puertas en una tarde.', '[x] PUERTAS', 'Una puerta abriéndose.')],
 esc=['Punto de vista caminando · Contador en pantalla: 1/[x], 2/[x]…', 'Afuera de cada negocio · Una frase de lo que pasó, iPhone en mano, cámara frontal.',
      'El sí o el casi, al final.', 'A cámara · “Mañana regreso a…”.'],
 broll='Letreros con permiso (o desenfocados), el celular con la demo.', cta='Escríbeme DEMO si quieres que tu negocio sea el siguiente.',
 cap='Prospectando en la calle: fui a [x] negocios de Tepic con una demo de página web en el celular.', tags='#ventas #prospeccion #negocioslocales #tepic',
 hist=['Entre negocio y negocio, en vivo', 'El marcador de la tarde'],
 port='[x] PUERTAS EN UNA TARDE', prueba='Que hayas ido de verdad. Caras y nombres solo con permiso.')

piece(id='p22', lane='L', serie='Pregúntale al de 18', tit='¿Cuánto cobras por una web?', obj='Oportunidad', prod='Crudo cuidado', set='camara', dur='40 s',
 loop=('¿Cuánto cobro de verdad?', 'El número sale en los primeros 5 segundos; lo que incluye mantiene el resto.'),
 v=[('A', 'Me preguntaron cuánto cobro por una página web. Te respondo con mis precios reales.', '¿Cuánto cobras? → $9,997', 'El comentario en pantalla (respuesta con video).'),
    ('B', '¿Por qué una web cuesta $9,997 y no $2,000? Te explico qué estás pagando.', '$9,997 vs $2,000', 'Dos tickets en la pizarra.')],
 esc=['Respuesta con video al comentario (TikTok o Instagram).',
      'Pantalla · Tus paquetes: Web $9,997 · Chatbot Básico $3,500 + $600/mes · Agenda $5,800 + $900/mes · Combo QR $7,800 + $1,000/mes · Premium $9,997 + $1,200/mes.',
      'A cámara · Qué incluye cada uno, con tus palabras: [qué incluye].', 'A cámara · Lo que no haces.', 'Cierre · “Pregúntame lo que sea.”'],
 broll='Tu Mac con la tabla de precios, una web terminada en el iPhone.', cta='Pregúntame lo que sea en comentarios; la mejor pregunta tiene video.',
 cap='¿Cuánto cuesta una página web para un negocio en México? Mis precios reales de Vantia: web, chatbot y agenda.', tags='#precios #paginaweb #chatbot #emprender',
 hist=['Caja de preguntas: pregúntale al de 18', 'Encuesta: ¿cuánto creías que costaba?'],
 port='MIS PRECIOS REALES', prueba='Tus precios vigentes. Si cambian, actualízalos en Oferta y embudo antes de grabar.')

piece(id='p25', lane='L', serie='La serie que ganó', tit='La serie ganadora, parte 2', obj='Oportunidad', prod='Crudo cuidado', set='calle', dur='45 s',
 loop=('¿Se volvió cliente o no?', 'La respuesta, con el número, al final.'),
 v=[('A', 'Esta demo se volvió mi primer cliente. Te enseño cuánto cobré y qué hice distinto.', 'Mi PRIMER cliente', 'El mensaje de “va, hagámosla”.'),
    ('B', 'Esta demo no se vendió. Esto es lo que cambio.', 'No se vendió', 'La demo en el celular, apagándose.'),
    ('C', 'Parte 2: [la serie que más funcionó]. Me pidieron otra y aquí está.', 'PARTE 2', 'El comentario que la pidió.')],
 esc=['Decide en la puerta 2 cuál serie ganó y usa su estructura.', 'Si fue Demo gratis: el antes, el cierre de la venta (sin datos de pago) y lo que entregaste.',
      'A cámara · Qué hiciste distinto.', 'Cierre con el siguiente paso.'],
 broll='Lo que entregaste funcionando.', cta='Escríbeme DEMO.',
 cap='[Escríbela cuando sepas cuál serie ganó.]', tags='#emprender #negocios #tepic',
 hist=['Detrás de la decisión: tus números de la puerta 2'],
 port='PARTE 2', prueba='El A solo si de verdad pasó. Si no, el B: también funciona.')

piece(id='p28', lane='L', serie='IA para negocios 03/30', tit='La página que agenda citas sola', obj='Autoridad', prod='Crudo cuidado', set='pantalla', dur='35 s',
 loop=('¿Cómo agenda sin que el dueño conteste?', 'Lo ves pasar en pantalla, de principio a fin.'),
 v=[('A', 'IA 03/30: la página que agenda citas sola, sin que el dueño conteste un solo mensaje.', 'IA 03/30 · agenda sola', 'El mensaje “¿tienes espacio mañana?”.'),
    ('B', 'Un [barbero] pierde horas cada semana contestando “¿tienes espacio mañana?”. Esto lo arregla.', '¿Tienes espacio mañana?', 'Una barbería por fuera.')],
 esc=['Pantalla del iPhone · El mensaje típico.', 'Pantalla · La página con el calendario.', 'El cliente elige hora → confirmación por WhatsApp.',
      'A cámara · “Esto es el plan Agenda: $5,800 y $900 al mes.”', 'Cierre · “Quedan 27.”'],
 broll='Calendario llenándose, un barbero trabajando (con permiso).', cta='Si tu negocio vive de citas, escríbeme DEMO.',
 cap='IA para negocios 03/30: página web que agenda citas sola para barberías, estudios de tatuajes y consultorios.', tags='#agendaonline #citas #barberia #ia',
 hist=['La agenda llenándose', 'Pregunta: ¿qué negocio de Tepic necesita esto?'],
 port='IA 03/30 · AGENDA SOLA', prueba='Una agenda funcionando, tuya de prueba o de un cliente con permiso.')

# ===== MIÉRCOLES =====
piece(id='p2', lane='M', serie='De 91 a 80', tit='Empecé en 91 kilos', obj='Conexión', prod='Crudo cuidado', set='bascula', dur='30 s',
 loop=('¿Llego a 80 el 31 de marzo?', 'Se cierra el 31 de marzo. Cada domingo, el número en el marcador.'),
 v=[('A', 'Empecé en 91 kilos. El 31 de marzo voy a pesar 80. Te enseño la báscula cada semana.', '91 → 80 · 31 MAR', 'Tus pies subiendo a la báscula.'),
    ('B', 'Me faltan 11 kilos y [x] semanas. Esta es la cuenta.', '11 kg · [x] semanas', 'La cuenta escrita en la pizarra.')],
 esc=['Báscula desde arriba · Pies y número, en tu marca del piso.', 'Foto del día 1 · Frente y lado. Con playera ajustada si no quieres sin camisa: igual se nota.',
      'Gym · Una serie en cámara lenta (iPhone a 120 cuadros, en el piso).', 'A cámara · Qué cambias: entreno, meal prep y conteo de macros.', 'Cierre · “Semana 1. El domingo, el número.”'],
 broll='Tus tuppers del meal prep, la mancuerna regresando al rack.', cta='Si tú también vas a bajar, comenta tu meta y tu fecha.',
 cap='De 91 a 80 kg, semana 1. Mi meta es pesar 80 kg el 31 de marzo y te enseño la báscula cada semana. Bajar de peso con gym y meal prep a los 18.', tags='#bajardepeso #gym #transformacion #fitness',
 hist=['Tu meal prep del domingo', 'Tu entreno de hoy en 3 clips'],
 port='91 → 80', prueba='La báscula real, siempre la misma, a la misma hora y en el mismo lugar.')

piece(id='p5', lane='M', serie='Tienda desde cero', tit='El plan antes de gastar un peso', obj='Alcance', prod='Crudo cuidado', set='pantalla', dur='45–60 s',
 loop=('¿Vamos a recuperar lo que metimos?', 'No se cierra hoy: cada miércoles de tienda, el número.'),
 v=[('A', 'Mi socio y yo vamos a lanzar una tienda en línea en enero. Este es el plan antes de gastar un solo peso.', 'TIENDA DESDE CERO · SEMANA 0', 'Tú y Uziel en la mesa, o su llamada en la pantalla.'),
    ('B', 'Vamos a meterle $[x] a una tienda en línea. Te enseño en qué se va cada peso.', '$[x] · cada peso', 'Billetes no; la hoja de presupuesto en pantalla.'),
    ('C', 'No te voy a enseñar el producto de nuestra tienda. Te explico por qué.', 'No te enseño el producto', 'Una caja cerrada en la mesa.')],
 esc=['Escritorio · Tú y Uziel (si quiere salir) o su llamada.', 'Pantalla · El presupuesto: producto, anuncios, tienda y envíos, con [x].',
      'A cámara · Su regla de salida: “si en [x] semanas no recuperamos [x], cambiamos”.', 'A cámara · Lo que no van a mostrar y por qué.'],
 broll='La caja cerrada, la tienda en la Mac a medio armar.', cta='¿Quieres ver si funciona? Cada miércoles de tienda, los números.',
 cap='Tienda en línea desde cero con mi socio: el plan y el presupuesto antes de gastar. Dropshipping en México con números reales.', tags='#dropshipping #tiendaenlinea #emprender #negociosonline',
 hist=['Encuesta: ¿enseño el producto o no?', 'Una llamada con Uziel (con permiso)'],
 port='TIENDA · SEMANA 0', prueba='Acuerdo con Uziel de qué se muestra: nombre, producto y números.')

piece(id='p8', lane='M', serie='De 91 a 80', tit='Lo que dejé de cenar', obj='Conexión', prod='Crudo cuidado', set='bascula', dur='30 s',
 loop=('¿Qué cambié para bajar [x] kg?', 'La cena de ahora, al final.'),
 v=[('A', 'Semana [x]: [−x] kg. Esto dejé de cenar.', '[−x] kg', 'Tu cena de antes, desde arriba.'),
    ('B', 'Mi cena de antes contra mi cena de ahora. La misma hambre.', 'Antes / ahora', 'Los dos platos lado a lado.')],
 esc=['Desde arriba · La cena de antes.', 'Desde arriba · La de ahora, con sus macros si los mediste.', 'Báscula · El número de hoy.', 'A cámara · Una frase: qué fue lo más difícil.'],
 broll='Cocinando, el tupper cerrándose.', cta='¿Qué cenas tú? Te leo.',
 cap='Semana [x] bajando de 91 a 80 kg: lo que dejé de cenar y lo que como ahora.', tags='#bajardepeso #cena #mealprep #gym',
 hist=['Tu cena de hoy', 'Pregunta: ¿qué es lo que más se te antoja de noche?'],
 port='LO QUE DEJÉ DE CENAR', prueba='Tu cena real. Ningún número de calorías que no hayas medido.')

piece(id='p11', lane='M', serie='Producto en prueba', tit='Así elegimos el primer producto', obj='Autoridad', prod='Crudo cuidado', set='pantalla', dur='45 s',
 loop=('¿Lo vamos a vender o no?', 'Se cierra en el siguiente miércoles de tienda.'),
 v=[('A', 'Así elegimos el primer producto de la tienda: tres señales y una duda.', '3 señales · 1 duda', 'El producto en tu mano, sin marca.'),
    ('B', 'Revisamos [x] productos para la tienda. Este pasó el filtro. Te enseño el filtro, no el producto.', '[x] productos → 1', 'Una lista larga tachada en pantalla.')],
 esc=['Producto en mano · Sony ZV-1M2 con Product Showcase: enfoca el producto, no tu cara.',
      'Pantalla · Señal 1: búsquedas en Google Trends de los últimos 5 años (que suba, no que baje).',
      'Pantalla · Señal 2: preguntas reales de gente en Reddit, TikTok o comentarios.', 'Pantalla · Señal 3: el margen: costo $[x] contra precio $[y].',
      'A cámara · La duda, y “en [x] días te digo si se vendió”.'],
 broll='Tus manos abriendo la caja, la gráfica de Trends.', cta='Sígueme para ver si se vende.',
 cap='Cómo elegir un producto para dropshipping: las 3 señales que usamos (Google Trends, preguntas reales y margen).', tags='#dropshipping #productoganador #ecommerce',
 hist=['La gráfica de Trends completa', 'Encuesta: ¿lo comprarías?'],
 port='3 SEÑALES Y 1 DUDA', prueba='Datos reales de Trends y del margen. El producto puede ir sin nombre.')

piece(id='p14', lane='M', serie='De 91 a 80', tit='Un día de escuela y gym', obj='Conexión', prod='Crudo cuidado', set='calle', dur='45 s',
 loop=('¿Cómo sigo bajando con escuela, gym y negocios?', 'La báscula del día, al final.'),
 v=[('A', 'Semana [x]: [−x] kg. Esto como en un día de escuela y gym.', 'Un día · [x] comidas', 'La alarma de las 5:00.'),
    ('B', 'Me levanto a las 5 AM, voy a la escuela, entreno y trabajo. Así como para seguir bajando.', '5:00 → 22:00', 'Tu reloj a las 5:00.')],
 esc=['5:00 · La alarma y el primer vaso de agua.', 'Desde arriba · Desayuno.', 'Escuela · Tu tupper, sin grabar a compañeros sin permiso.', 'Gym · Una serie.', 'Cena y báscula.'],
 broll='La mochila, el tupper, el gym vacío temprano.', cta='¿Cómo se ve tu día? Te leo.',
 cap='Lo que como en un día de escuela, gym y trabajo, bajando de 91 a 80 kg. Semana [x].', tags='#loquecomoenundia #bajardepeso #gym #estudiante',
 hist=['Cada comida, en el momento', 'El marcador del día'],
 port='UN DÍA: ESCUELA + GYM', prueba='Comidas reales del día que grabas.')

piece(id='p17', lane='M', serie='Tienda desde cero', tit='Primer anuncio: gastamos $[x]', obj='Alcance', prod='Crudo cuidado', set='pantalla', dur='45 s',
 loop=('¿Cuánto vendimos?', 'El número de ventas, al final; nunca al principio.'),
 v=[('A', 'Primer anuncio de la tienda: gastamos $[x]. Esto vendimos.', '$[x] en anuncios', 'El botón de “publicar” del anuncio.'),
    ('B', 'Íbamos a lanzar el primer anuncio esta semana y no salió. Esto pasó.', 'No salió', 'Un error en pantalla.')],
 esc=['Pantalla · El anuncio y la audiencia (tapa datos de pago).', 'A cámara · Qué esperaban.', 'Pantalla · Resultados: clics, ventas y costo por venta.', 'A cámara · La decisión: subir, cambiar o apagar.'],
 broll='Tú y Uziel viendo los números, el celular con la notificación (si llegó).', cta='¿Qué harías tú? Subir, cambiar o apagar.',
 cap='Primer anuncio de nuestra tienda en línea: cuánto gastamos, cuánto vendimos y qué decidimos. Dropshipping con números reales.', tags='#dropshipping #anuncios #facebookads #tiendaenlinea',
 hist=['Encuesta: subir, cambiar o apagar', 'Captura de resultados (sin datos de pago)'],
 port='PRIMER ANUNCIO: $[x]', prueba='Capturas reales del administrador de anuncios. Tapa tarjetas y cuentas.')

piece(id='p20', lane='M', serie='De 91 a 80', tit='El día que quise dejar la dieta', obj='Conexión', prod='Crudo cuidado', set='camara', dur='30 s',
 loop=('¿Lo dejé o no?', 'Al final: lo que hiciste ese día.'),
 v=[('A', 'Semana [x]: el día que quise dejar la dieta.', 'Casi lo dejo', 'Tu cara cansada, cámara frontal.'),
    ('B', 'Hoy no quería ir al gym. Fui. Esto pasó.', 'Hoy no quería', 'Las llaves en tu mano.')],
 esc=['A cámara, crudo · iPhone en mano: qué pasó y cómo te sentías.', 'Gym · La primera serie, que es la que más cuesta.', 'Báscula.', 'Cierre · “Todavía no. Pero voy.”'],
 broll='Los tenis, la puerta del gym.', cta='Si hoy no querías, este es tu empujón.',
 cap='El día que quise dejar la dieta, bajando de 91 a 80 kg. Semana [x].', tags='#motivacion #gym #bajardepeso #disciplina',
 hist=['El entreno de ese día', 'Pregunta: ¿qué haces cuando no quieres?'],
 port='CASI LO DEJO', prueba='Que sea un día real. Si no pasó, usa la B o cuenta cómo va la semana.')

piece(id='p23', lane='M', serie='Producto en prueba', tit='Este producto no se vendió', obj='Autoridad', prod='Crudo cuidado', set='pantalla', dur='40 s',
 loop=('¿Por qué no se vendió (o por qué sí)?', 'La razón, al final.'),
 v=[('A', 'Este producto no se vendió. Por qué lo apagamos.', 'Lo apagamos', 'El switch del anuncio apagándose.'),
    ('B', 'Este producto sí se vendió: [x] pedidos en [x] días. Esto hicimos distinto.', '[x] pedidos', 'La notificación de una venta.')],
 esc=['Pantalla · Lo que gastaron y lo que pasó.', 'A cámara · Las tres razones.', 'Pantalla · Lo que prueban ahora.', 'Cierre · Siguiente miércoles de tienda.'],
 broll='La caja, la gráfica de ventas.', cta='Comenta qué producto probarías tú.',
 cap='Probamos un producto en nuestra tienda en línea y esto pasó: números y decisión.', tags='#dropshipping #ecommerce #emprender',
 hist=['Encuesta: ¿qué probamos ahora?'],
 port='LO APAGAMOS', prueba='Elige A o B según lo que de verdad pasó.')

piece(id='p26', lane='M', serie='De 91 a 80', tit='Día 1 contra hoy', obj='Conexión', prod='Crudo cuidado', set='bascula', dur='30 s',
 loop=('¿Cuánto me falta?', 'La cifra exacta, al final.'),
 v=[('A', 'Semana [x]: [−x] kg. Faltan [x] semanas para el 31 de marzo y me quedan [x] kilos.', 'Faltan [x] kg', 'La báscula.'),
    ('B', 'Día 1 contra hoy. Misma luz, mismo lugar.', 'Día 1 / Día [x]', 'Pantalla dividida con las dos fotos.')],
 esc=['Pantalla dividida · Foto del día 1 y la de hoy, misma luz y mismo lugar.', 'Báscula.', 'A cámara · Lo que más te costó.', 'Cierre · La cuenta de lo que falta.'],
 broll='El gym, el meal prep.', cta='Guárdalo y compáralo conmigo el 31 de marzo.',
 cap='Día 1 contra hoy bajando de 91 a 80 kg: semana [x].', tags='#antesydespues #transformacion #gym #bajardepeso',
 hist=['Las fotos completas', 'Pregunta: ¿cuánto crees que llego a bajar?'],
 port='DÍA 1 VS HOY', prueba='Fotos tomadas igual: mismo lugar, misma luz y misma hora.')

piece(id='p29', lane='M', serie='Tienda desde cero', tit='Mes y medio de tienda: los números', obj='Alcance', prod='Crudo cuidado', set='pantalla', dur='60 s',
 loop=('¿Nos quedó algo?', 'La ganancia, al final.'),
 v=[('A', 'Mes y medio de tienda: gastamos $[x], vendimos $[y] y nos quedó $[z].', '$[x] · $[y] · $[z]', 'Las tres cifras tapadas en la pizarra.'),
    ('B', '¿Vale la pena el dropshipping en 2027? Te lo digo con nuestros números de [x] semanas.', '¿Vale la pena?', 'La tienda en la Mac.')],
 esc=['Pizarra · Destapas las cifras una por una.', 'Pantalla · De dónde sale cada número.', 'A cámara · La decisión con Uziel.', 'Cierre · Qué sigue.'],
 broll='Las cajas, la tienda, tú y Uziel.', cta='¿Qué harías con estos números?',
 cap='Mes y medio con nuestra tienda en línea: cuánto gastamos, cuánto vendimos y cuánto nos quedó.', tags='#dropshipping #tiendaenlinea #numeros #emprender',
 hist=['Encuesta: ¿seguimos o cambiamos?'],
 port='LO QUE NOS QUEDÓ', prueba='Los números reales y el sí de Uziel para mostrarlos.')

# ===== DOMINGO =====
piece(id='p3', lane='D', serie='Semana XX', tit='Todos mis números', obj='Comunidad', prod='De cine', set='cine', dur='45–60 s',
 loop=('¿Cuánto entró y cuánto salió?', 'El marcador se llena en vivo; la cifra final, al final.'),
 v=[('A', 'Semana [x] de 52: entraron $[x] y salieron $[y]. Estos son todos mis números.', 'SEMANA [x] / 52', 'El marcador vacío y tu mano con el plumón.'),
    ('B', 'Primera semana de mi año: esto salió bien, esto salió mal y esto es lo que entró.', 'SEMANA [x]', 'La pizarra con tres columnas.')],
 esc=['Escritorio de cine · Plano abierto, llenas el marcador: $ entró, $ salió, clientes, demos, kg, videos, horas de deep work.',
      'Detalle · Cada número, plano cerrado.', 'A cámara · Lo mejor y lo peor de la semana.', 'A cámara · La decisión para la que viene.',
      'Hecho por mí (2 s) · Un clip tuyo editando este video en la Mac.', 'Cierre · “Todavía no. Pero voy.”'],
 broll='La toma de las 5:00, clips de la semana.', cta='Cada domingo a las 8 PM. Sígueme para el siguiente.',
 cap='Semana [x] de mi año 18: todos mis números, incluido el dinero.', tags='#emprender #numeros #año18 #disciplina',
 hist=['El marcador completo en una foto', 'Encuesta: ¿qué te enseño más a fondo?'],
 port='SEMANA [x]', prueba='Todos los números son reales. Si un número es cero, el cero sale.')

piece(id='p6', lane='D', serie='Semana XX', tit='Lo que cambio para enero', obj='Comunidad', prod='De cine', set='cine', dur='45 s',
 loop=('¿Qué voy a cambiar?', 'El cambio, al final.'),
 v=[('A', 'Semana [x]: [x] demos, [x] no y $[x]. Lo que cambio para el mes que viene.', '[x] demos · [x] no · $[x]', 'El marcador.'),
    ('B', 'Lo que aprendí en mis primeras dos semanas grabando todo.', '2 semanas', 'Tus clips de la semana en la Mac.')],
 esc=['Marcador.', 'Lo que no funcionó.', 'El cambio, en la pizarra.', 'Hecho por mí (2 s).', 'Cierre.'],
 broll='Clips de la semana.', cta='¿Qué cambias tú este mes?',
 cap='Semana [x] del año 18: mis números y lo que cambio.', tags='#emprender #metas #año18',
 hist=['El marcador', 'Pregunta: ¿cuál es tu meta del mes?'],
 port='SEMANA [x]', prueba='Números reales.')

piece(id='p9', lane='D', serie='Semana XX · puerta 1', tit='Mis primeros 9 videos', obj='Comunidad', prod='De cine', set='cine', dur='60 s',
 loop=('¿Qué me dijeron los números?', 'La serie que se queda y la que cambia, al final.'),
 v=[('A', 'Mis primeros [9] videos: lo que me dijeron los números y lo que cambio.', '9 VIDEOS DESPUÉS', 'Tus 9 portadas en la pantalla.'),
    ('B', 'Subí [9] videos. Este tuvo [x] vistas y este [x]. Esto aprendí.', 'El mejor vs el peor', 'Las dos portadas lado a lado.')],
 esc=['Pantalla · Tus 9 videos con sus vistas a las 48 horas (de tu app).', 'A cámara · El que más funcionó y por qué crees.', 'A cámara · El que menos.', 'Pizarra · Lo que cambias.', 'Hecho por mí (2 s).'],
 broll='Las estadísticas en el iPhone.', cta='¿Cuál fue tu favorito? Te leo.',
 cap='Mis primeros 9 videos documentando mi año 18: lo que funcionó, lo que no y lo que cambio.', tags='#creadordecontenido #emprender #año18',
 hist=['Estadísticas reales', 'Encuesta: ¿qué serie quieres más?'],
 port='9 VIDEOS DESPUÉS', prueba='Tus vistas reales de la app (Videos y métricas).')

piece(id='p12', lane='D', serie='Semana XX · sistema', tit='Así queda mi semana con escuela', obj='Autoridad', prod='De cine', set='cine', dur='45 s',
 loop=('¿Cómo meto escuela, gym, una agencia y una tienda en una semana?', 'La semana completa en pantalla, al final.'),
 v=[('A', 'Regreso a clases con una agencia y una tienda abiertas. Así queda mi semana.', 'ESCUELA + VANTIA + TIENDA + GYM', 'Tu calendario vacío en la Mac.'),
    ('B', 'Así meto escuela, gym, una agencia y una tienda en una semana.', 'Mi semana', 'Tu calendario lleno.')],
 esc=['Pantalla · La semana pasada.', 'Pantalla · Los bloques nuevos: 5:00 deep work, escuela, gym, grabación del sábado.', 'A cámara · Lo que sacrificas.', 'Marcador.', 'Hecho por mí (2 s).'],
 broll='La mochila, la toma de las 5:00.', cta='Guárdalo si te sirve para organizarte.',
 cap='Cómo organizo mi semana con escuela, gym, una agencia de webs e IA y una tienda en línea, a los 18.', tags='#productividad #estudiante #emprender #rutina',
 hist=['Tu calendario real', 'Pregunta: ¿qué es lo que más te cuesta organizar?'],
 port='MI SEMANA', prueba='Tu horario real.')

piece(id='p15', lane='D', serie='Semana XX', tit='Primera semana con escuela', obj='Comunidad', prod='De cine', set='cine', dur='45 s',
 loop=('¿Aguanté?', 'El marcador de la semana, al final.'),
 v=[('A', 'Primera semana con escuela: entraron $[x] y dormí [x] horas por noche.', '$[x] · [x] h de sueño', 'Tu reloj a las 5:00.'),
    ('B', 'Esta semana casi no la saco. Estos son los números.', 'Casi no', 'El marcador a medio llenar.')],
 esc=['Marcador.', 'Lo que no salió.', 'La decisión.', 'Hecho por mí (2 s).', 'Cierre.'],
 broll='La escuela por fuera, el gym en la noche.', cta='Cada domingo, 8 PM.',
 cap='Semana [x] del año 18: primera semana con escuela, gym y negocios.', tags='#estudiante #emprender #año18',
 hist=['El marcador'], port='SEMANA [x]', prueba='Números reales.')

piece(id='p21', lane='D', serie='Semana XX', tit='Lo que me queda de lo que cobro', obj='Autoridad', prod='De cine', set='cine', dur='60 s',
 loop=('¿Cuánto me queda de verdad?', 'La ganancia, al final.'),
 v=[('A', 'Cuánto me queda de verdad de lo que cobro: ingresos contra ganancia.', 'Ingreso vs ganancia', 'Un billete partiéndose (en la pizarra, no billetes reales).'),
    ('B', 'Cobré $[x] este mes. Me quedaron $[y]. Te enseño a dónde se fue el resto.', '$[x] → $[y]', 'Las dos cifras.')],
 esc=['Pizarra · Lo que entró.', 'Pantalla · Gastos: herramientas, dominio, anuncios, transporte, [x].', 'Pizarra · Lo que quedó.', 'A cámara · Qué cambias.', 'Hecho por mí (2 s).'],
 broll='Tu Mac con las herramientas que pagas.', cta='Guárdalo si estás por cobrar tu primer proyecto.',
 cap='Ingresos contra ganancia: cuánto me queda de verdad de lo que cobro por una página web.', tags='#finanzas #emprender #negocios #freelance',
 hist=['Encuesta: ¿sabías la diferencia?'],
 port='INGRESO VS GANANCIA', prueba='Números del negocio, nunca saldos ni cuentas.')

piece(id='p24', lane='D', serie='Semana XX · puerta 2', tit='Esto se queda y esto se va', obj='Comunidad', prod='De cine', set='cine', dur='60 s',
 loop=('¿Qué serie se va?', 'La que se va, al final.'),
 v=[('A', '[24] videos después: esto se queda y esto se va.', '24 VIDEOS', 'Tus portadas en la pantalla.'),
    ('B', 'Voy a dejar de hacer una de mis series. Te explico cuál y por qué.', 'Una se va', 'Una portada tachada.')],
 esc=['Pantalla · Tus series con sus promedios.', 'A cámara · La que se queda.', 'A cámara · La que se va.', 'Pizarra · Lo nuevo que entra.', 'Hecho por mí (2 s).'],
 broll='Estadísticas.', cta='¿Cuál quieres que se quede? Vota.',
 cap='24 videos documentando mi año 18: la serie que se queda, la que se va y lo que entra.', tags='#creadordecontenido #emprender #año18',
 hist=['Encuesta con tus series'], port='SE QUEDA / SE VA', prueba='Tus promedios reales por serie.')

piece(id='p27', lane='D', serie='Semana XX', tit='El error que más me costó', obj='Conexión', prod='De cine', set='cine', dur='45 s',
 loop=('¿Cuánto me costó?', 'La cifra, al final.'),
 v=[('A', 'El error que más me costó este mes, en pesos.', '$[x] de error', 'Tu cara seria, luz lateral.'),
    ('B', 'Perdí $[x] por no hacer una cosa. Te la digo para que no te pase.', 'Perdí $[x]', 'La pizarra con la cifra tapada.')],
 esc=['A cámara · El error.', 'Pantalla · Cómo pasó.', 'Pizarra · Lo que costó.', 'A cámara · Lo que haces ahora.', 'Hecho por mí (2 s).'],
 broll='Clips del día del error.', cta='¿Cuál ha sido el tuyo?',
 cap='El error que más me costó este mes emprendiendo a los 18, en pesos.', tags='#errores #emprender #negocios',
 hist=['Pregunta: ¿cuál ha sido tu error más caro?'], port='MI ERROR MÁS CARO', prueba='Un error real con su costo real.')

# ===== Cierre de mes (se pone solo el último domingo de cada mes) =====
CIERRE = dict(id='cierre', lane='D', serie='Cierre de mes', tit='Mes [n] de 12', obj='Comunidad', prod='De cine', set='cine', dur='60 s + YouTube',
 loop=('¿Voy bien o voy mal para el final del año?', 'El marcador del mes contra la meta del acto, al final.'),
 v=[('A', 'Mes [n] de 12: [x] clientes, $[x] que entraron, [−x] kg y [lo más grande del mes].', 'MES [n] / 12', 'El marcador del mes.'),
    ('B', 'Así se ve un mes de construir negocios a los 18, en 60 segundos.', 'MES [n]', 'Clips rápidos del mes.')],
 esc=['Marcador del mes · Plano abierto en el escritorio.', 'Lo mejor del mes (3 clips).', 'El error del mes.', 'Dónde vas en la pregunta del acto.', 'Lo que sigue.', '“Todavía no. Pero voy.”'],
 broll='Lo mejor de todo lo que grabaste en el mes.', cta='El video completo está en YouTube.',
 cap='Mes [n] de 12 de mi año 18: clientes, dinero, kilos y lo que aprendí.', tags='#emprender #año18 #resumen',
 hist=['Carrusel con el marcador del mes', 'Link al video largo de YouTube'],
 port='MES [n] / 12', prueba='Todos los números del mes, del marcador de tu app.')

# ===== Reserva: piezas listas para meter a la cola =====
R = []
def res(**k):
    R.append(k)
res(id='r1', lane='D', serie='Hecho por mí', tit='Así hago cada video yo solo', obj='Autoridad', prod='De cine', set='cine', dur='60 s',
 loop=('¿Cuánto tarda un video de 45 segundos?', 'El tiempo total, al final.'),
 v=[('A', 'Nadie me graba, nadie me edita. Así hago cada video yo solo, de la idea a publicarlo.', 'TODO LO HAGO YO', 'Tú poniendo el tripié.'),
    ('B', 'Un video de 45 segundos me cuesta [x] horas. Te enseño en qué se van.', '45 s = [x] h', 'El timeline de edición.')],
 esc=['Jueves · El guion en la app.', 'Sábado · Armas la luz y el tripié (cámara rápida).', 'Grabas · Tomas y errores.', 'Editas · La Mac en cámara rápida.', 'Publicas · 8 PM.', 'Cierre · El tiempo total.'],
 broll='Tus manos en todo el proceso.', cta='Si quieres empezar a grabar tu proceso, guárdalo.',
 cap='Así hago cada video yo solo: guion, luz, cámara, edición y publicación, con lo que tengo.', tags='#creadordecontenido #detrasdecamaras #emprender',
 hist=['Tu set armado', 'Pregunta: ¿qué quieres ver de cómo lo hago?'], port='TODO LO HAGO YO', prueba='Tu proceso real.')
res(id='r2', lane='D', serie='La lista', tit='Mis metas del año y qué tan lejos estoy', obj='Conexión', prod='De cine', set='cine', dur='45 s',
 loop=('¿Qué tan lejos estoy?', 'La distancia de cada meta, al final.'),
 v=[('A', 'Estas son mis metas del año. Hoy estoy así de lejos de cada una.', 'LA LISTA', 'La lista en la pizarra.'),
    ('B', 'Quiero [meta] antes de cumplir 19. Hoy tengo [x]. Esto es lo que falta.', '[meta] · hoy: [x]', 'La meta en la pantalla.')],
 esc=['Pizarra · Cada meta.', 'Qué tan lejos, con número.', 'El siguiente paso.', 'Cierre.'], broll='Fotos de las metas.', cta='¿Cuál es tu meta del año?',
 cap='Mis metas del año 18 y qué tan lejos estoy de cada una.', tags='#metas #emprender #año18', hist=['Encuesta: ¿cuál crees que cumplo primero?'], port='LA LISTA', prueba='Tus metas reales.')
res(id='r3', lane='D', serie='Domingo de sistema', tit='Así planeo mi semana en 15 minutos', obj='Autoridad', prod='De cine', set='pantalla', dur='45 s',
 loop=('¿Qué hago primero el lunes?', 'La primera tarea del lunes, al final.'),
 v=[('A', 'Así planeo mi semana en 15 minutos cada domingo.', '15 MINUTOS', 'Un reloj de 15:00.')],
 esc=['Pantalla · La semana pasada.', 'Lo que no salió.', 'El plan nuevo.', 'La primera tarea del lunes.'], broll='Tu escritorio en la noche.', cta='Guárdalo para tu domingo.',
 cap='Cómo planeo mi semana en 15 minutos: escuela, gym y negocios.', tags='#productividad #planeacion #rutina', hist=['Tu plan real'], port='15 MIN', prueba='Tu plan real.')
res(id='r4', lane='L', serie='IA para negocios', tit='Le marqué a un negocio y me contestó una IA', obj='Alcance', prod='Crudo cuidado', set='pantalla', dur='40 s',
 loop=('¿Se nota que es IA?', 'La respuesta, al final.'),
 v=[('A', 'IA [nn]/30: le marqué a un negocio y me contestó una inteligencia artificial. Escucha.', '¿Es humano?', 'El celular marcando.')],
 esc=['Llamada en altavoz al agente de voz de prueba.', 'Pantalla · Cómo funciona.', 'A cámara · Para qué negocio sirve y cuánto cuesta ($10,000 a $20,000).'], broll='El celular en la mesa.',
 cta='Escríbeme DEMO.', cap='Agente de voz con inteligencia artificial que contesta las llamadas de un negocio.', tags='#ia #agentedevoz #negocios', hist=['Encuesta: ¿se notó?'], port='ME CONTESTÓ UNA IA',
 prueba='Un agente de voz tuyo funcionando.')
res(id='r5', lane='L', serie='POV: 18 años', tit='POV: le explicas a un dueño de 50 qué es un bot', obj='Alcance', prod='Crudo cuidado', set='camara', dur='20 s',
 loop=('¿Lo entendió?', 'Su respuesta, al final.'),
 v=[('A', 'POV: tienes 18 y le explicas a un dueño de 50 qué es un chatbot.', 'POV: 18 vs 50', 'Tú explicando con las manos.')],
 esc=['Recrea con tus palabras una plática que sí pasó.'], broll='—', cta='Etiqueta a alguien que necesita un bot.', cap='POV: tienes 18 años y vendes inteligencia artificial a negocios.', tags='#pov #emprender #ia',
 hist=['La plática real, contada'], port='POV', prueba='Que haya pasado de verdad.')
res(id='r6', lane='L', serie='Lo apliqué', tit='Leí una idea y la apliqué en mis ventas', obj='Autoridad', prod='Crudo cuidado', set='camara', dur='45 s',
 loop=('¿Funcionó?', 'El resultado, al final.'),
 v=[('A', 'Leí que [idea]. La apliqué esta semana en mis ventas y pasó esto.', 'LO APLIQUÉ', 'El libro en tu escritorio.')],
 esc=['La idea.', 'Cómo la aplicaste.', 'Qué pasó, con número.'], broll='El libro, tus notas.', cta='¿Qué libro me recomiendas?', cap='Apliqué una idea de [libro] en mis ventas.', tags='#libros #ventas #emprender',
 hist=['La página subrayada'], port='LO APLIQUÉ', prueba='Que la hayas aplicado de verdad.')
res(id='r7', lane='L', serie='Tarjetas NFC', tit='La tarjeta que pide reseñas sola', obj='Alcance', prod='Crudo cuidado', set='pantalla', dur='30 s',
 loop=('¿Qué pasa cuando la acercas al celular?', 'Lo ves al final.'),
 v=[('A', 'Esta tarjeta le pide reseñas de Google a los clientes de un negocio. Solo la acercas al celular.', 'Acércala', 'La tarjeta tocando el iPhone.')],
 esc=['Desde arriba · La tarjeta y el celular.', 'Se abre Google Maps para dejar reseña.', 'A cámara · Para qué negocio sirve.'], broll='La tarjeta en un mostrador.', cta='Escríbeme si la quieres para tu negocio.',
 cap='Tarjeta NFC para pedir reseñas de Google a tus clientes.', tags='#nfc #reseñas #negocioslocales', hist=['Encuesta: ¿la usarías?'], port='ACÉRCALA', prueba='Una tarjeta real funcionando.')
res(id='r8', lane='M', serie='De 91 a 80', tit='Mi meal prep del domingo', obj='Alcance', prod='Crudo cuidado', set='pantalla', dur='30 s',
 loop=('¿Cuánto tardo?', 'El tiempo total, al final.'),
 v=[('A', 'Mi comida de toda la semana en [x] minutos.', '[x] MIN', 'Los tuppers vacíos.')],
 esc=['Desde arriba · Cocinas en cámara rápida.', 'Los tuppers llenos.', 'Macros por tupper si los mediste.'], broll='La cocina.', cta='Guárdalo para tu domingo.',
 cap='Meal prep del domingo para bajar de peso: mi comida de la semana en [x] minutos.', tags='#mealprep #bajardepeso #gym', hist=['Lo que compraste'], port='MEAL PREP', prueba='Tu meal prep real.')
res(id='r9', lane='M', serie='Tienda desde cero', tit='Lo que nadie te dice de tener socio a los 18', obj='Conexión', prod='Crudo cuidado', set='camara', dur='45 s',
 loop=('¿Nos hemos peleado?', 'La respuesta honesta, al final.'),
 v=[('A', 'Lo que nadie te dice de tener un socio a los 18.', 'SOCIO A LOS 18', 'Tú y Uziel chocando la mano.')],
 esc=['Las reglas que tienen.', 'La vez que no estuvieron de acuerdo.', 'Cómo deciden.'], broll='Ustedes trabajando.', cta='Etiqueta a tu socio.', cap='Tener socio a los 18: lo que nadie te dice.', tags='#socios #emprender #negocios',
 hist=['Pregunta: ¿tendrías socio?'], port='SOCIO A LOS 18', prueba='El sí de Uziel.')
res(id='r10', lane='M', serie='Comodín de tendencia', tit='Tendencia a mi manera', obj='Alcance', prod='Crudo cuidado', set='camara', dur='15–30 s',
 loop=('Usa el giro de la tendencia como pregunta.', 'Ciérrala con un dato tuyo real.'),
 v=[('A', '[La frase de la tendencia], pero con mis números: [dato real].', '[tendencia]', 'El primer segundo igual al de la tendencia.')],
 esc=['Copia el formato, no el contenido.', 'El dato real tuyo.', 'Tu sello: marcador, Día [x] o “Todavía no. Pero voy.”'], broll='—', cta='—',
 cap='[Escribe como búsqueda.]', tags='[3 o 4]', hist=['—'], port='—', prueba='Solo si pasa el filtro: ¿lo puedo contar con mi historia y mis números?')

LANES = {'L': ('Lunes', 'Construir negocios'), 'M': ('Miércoles', 'Tienda o cuerpo'), 'D': ('Domingo', 'Semana XX · Año 18')}

# ---------------- YouTube mensual ----------------
YT_INTRO = 'Un video largo al mes, el último domingo, el mismo día que el reel de cierre. De 10 a 15 minutos, grabado en el escritorio de cine con tomas de todo el mes.'
YT_ESTRUCTURA = [
 ('0:00', 'Apertura en frío', 'El número más fuerte del mes, sin presentación. “Este mes entraron $[x] y casi tiro la tienda.”'),
 ('0:30', 'El marcador', 'El mes completo en la pizarra: clientes, dinero que entró y salió, kilos, videos y seguidores.'),
 ('2:00', 'Negocio', 'Lo que pasó con Vantia: demos, clientes, el no más fuerte. Con tomas del mes.'),
 ('5:00', 'Tienda', 'Gastos, ventas, la decisión con Uziel.'),
 ('7:30', 'Cuerpo', 'Báscula, foto del día 1 contra hoy, lo que cambiaste.'),
 ('9:30', 'El error del mes', 'Lo que te costó y lo que haces distinto.'),
 ('11:00', 'Lo que sigue', 'La meta del mes que entra y dónde vas en la pregunta del acto.'),
 ('12:30', 'Cierre', '“Todavía no. Pero voy.” Y el adelanto del siguiente mes, para dejar un bucle abierto.'),
]
YT = [
 ('Mes 1', 'Enero', '¿Puede un estudiante de 18 conseguir clientes, lanzar una tienda y cambiar su cuerpo al mismo tiempo?', ['Mes 1 de 12: [x] clientes, $[x] y una tienda lanzada', 'Le di 365 días a mis negocios. Esto pasó en el primer mes'], 'Tu cara seria + “MES 1” + la cifra más fuerte'),
 ('Mes 2', 'Febrero', 'Las primeras series ganadoras y el primer cliente (si llegó).', ['Mes 2: mi primer cliente (o por qué todavía no)', 'Lo que gané y perdí en mi segundo mes emprendiendo a los 18'], '“MES 2” + $[x] en rojo'),
 ('Mes 3', 'Marzo', 'La báscula del 31 de marzo: ¿llegaste a 80?', ['¿Llegué a 80 kg? Mes 3 de mi año 18', '90 días de negocios, gym y escuela: los números'], 'Báscula + “¿80?”'),
 ('Mes 4', 'Abril', 'Acto 2: ¿llega Vantia a 10 clientes antes del 31 de mayo?', ['Me faltan [x] clientes para mi meta de mayo', 'Mes 4: el mes más difícil hasta ahora'], '“[x]/10 CLIENTES”'),
 ('Mes 5', 'Mayo', 'El marcador del 31 de mayo.', ['¿Llegué a 10 clientes?', 'Mes 5: el resultado de mi meta más grande'], '“10?” + tu cara'),
 ('Mes 6', 'Junio', 'Terminas la escuela.', ['Terminé la escuela con una agencia y una tienda', 'Mes 6: mitad del año, todos los números'], '“MITAD” + 182/365'),
 ('Mes 7', 'Julio', 'Acto 3: ¿la tienda escala o cambian de modelo?', ['¿Escalamos la tienda o la cerramos?', 'Mes 7: la decisión más cara del año'], '“¿ESCALAR?”'),
 ('Mes 8', 'Agosto', 'El producto que podría volverse marca.', ['El producto que podría ser nuestra marca', 'Mes 8 de 12: números de la tienda'], 'El producto + “¿MARCA?”'),
 ('Mes 9', 'Septiembre', 'El cierre del acto 3.', ['Mes 9: lo que cambió en 9 meses', '9 meses después: antes y después'], 'Día 1 vs día 270'),
 ('Mes 10', 'Octubre', 'Acto 4: ¿te ganas el viaje?', ['¿Me gano el viaje a Londres?', 'Mes 10: faltan 60 días'], '“60 DÍAS”'),
 ('Mes 11', 'Noviembre', 'La recta final.', ['Mes 11: lo que me falta para cumplir', 'El mes en que casi lo dejo todo'], '“FALTA [x]”'),
 ('Mes 12', 'Diciembre', 'Día 365: Londres o el video de por qué no.', ['Día 365: ¿lo logré?', 'Un año documentando todo a los 18: el final'], '“365” + tu cara'),
]

# ---------------- Sistema para actualizar el plan ----------------
NICHO_Q = [('ama', 'Lo amas', 'Lo disfrutas tanto que lo harías sin que nadie lo viera'), ('bueno', 'Eres bueno', 'Eres bueno o mejor que la mayoría de tu edad'),
           ('quiere', 'La gente lo quiere', 'La gente lo busca: Trends sube a 5 años y hay preguntas reales'), ('paga', 'Te pagan', 'Alguien paga por eso: clientes, ventas o patrocinios')]
NICHO_P = [('neg', 'Construir negocios (Vantia, IA, webs)'), ('tienda', 'Tienda desde cero'), ('cuerpo', 'Cuerpo: de 91 a 80'), ('sistema', 'El sistema: rutina y números'), ('vida', 'Vida en Tepic a los 18')]
ACTUALIZAR_MD = '''**Cada domingo (15 minutos, antes de grabar):** anota en Videos y métricas las vistas a las 48 horas de los tres reels, mira qué serie quedó arriba de tu promedio y revisa la cola de abajo. Si algo cambió en tu vida esa semana, cambia el gancho de la siguiente pieza: es tu historia, el guion se adapta a ella y no al revés.

**En cada puerta (9 y 24 videos):** la serie que supera tu promedio dos veces seguidas se queda; la que no, cambia de gancho una vez y, si no mejora, sale. Lo que trae mensajes con DEMO sube de peso aunque tenga menos vistas.

**Una vez al mes, el último domingo:** haz el chequeo de nicho de abajo, mira tendencias y decide si un comodín de tendencia entra a la cola.

**Cuando algo explota (el doble de tu promedio):** haz la parte 2 en los siguientes 7 días. Mándala a la cola con “Agregar pieza” y súbela al primer lugar de su día. Las series por partes hacen que la gente te siga para ver la siguiente.'''
TENDENCIAS_MD = '''- **TikTok Creative Center** (sección Tendencias, país México): sonidos y hashtags que suben esta semana.
- **Reels de Instagram:** los audios con la flechita ↗ están creciendo.
- **Google Trends**, últimos 5 años: si una palabra de tu nicho sube año con año, es tema; si baja, no.
- **Preguntas reales:** Reddit, comentarios de tus referentes y tus propios mensajes. Cada pregunta repetida es un video.
- **El filtro:** una tendencia solo entra si la puedes contar con tu historia y tus números, y si lleva uno de tus sellos. Máximo una de cada seis piezas. Copias el formato, nunca el contenido.'''
DIANA_EVOL_MD = '''Tu nicho se va a mover y está bien: se mueve con datos, no con antojos. El orden es de lo amplio a lo preciso.

1. **Amplio (hoy):** emprender a los 18 con números. Compites con todo el mundo, pero te deja probar.
2. **Sub-nicho:** cuando un pilar gane el chequeo dos meses seguidos, ese pilar toma el lunes y el miércoles. Ejemplo: “negocios con IA desde Tepic”.
3. **La intersección:** lo que amas, en lo que eres bueno, lo que la gente quiere y por lo que te pagan, todo a la vez. Ahí eres de los pocos. Ejemplo: “le hago webs e IA a negocios locales y te enseño cuánto gano”.

Lo que no cambia aunque cambie el nicho: Año 18, el marcador del domingo, tus sellos y tus números reales.'''
