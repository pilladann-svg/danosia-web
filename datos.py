# -*- coding: utf-8 -*-
"""Contenido de la web de ventas de danosia.app. Todo de tú, sin precios ni nombres de clientes.

Para cambiar un texto, se cambia aquí y se vuelve a correr `python -I build.py`.
"""

DOMINIO = 'https://danosia.app'
WA_NUMERO = '593999271863'   # número DANOS, donde atiende Danna (nunca el personal)
WA_TEXTO = 'Hola, quiero agendar la demostración sin costo'

NEGOCIO = {
    'nombre': 'Danos IA',
    'correo': 'hola@danosia.app',
    'ciudad': 'Quito',
    'pais': 'Ecuador',
    'telefono': '+593999271863',
    'tel_txt': '099 927 1863',
    'instagram': 'https://www.instagram.com/danos_ia/',
}

PORTADA = {
    'title': 'Asistente de WhatsApp con IA para tu negocio | Danos IA',
    'description': ('Un asistente con IA que contesta tu WhatsApp al instante, agenda citas y te avisa en el '
                    'celular, en tu mismo número. Pide tu demostración sin costo en Quito.'),
}

# Casos reales, sin nombres. Las cifras salen de datos reales (ver el spec, sección 9).
CASOS = [
    {'tipo': 'Asistente de WhatsApp', 'titulo': 'Consultorio dental', 'donde': 'Salud · Quito',
     'cifra': '10 solicitudes el 1.er mes',
     'texto': ('Una asistente atiende el WhatsApp del consultorio, responde precios y horarios y propone la cita. '
               'La dueña aprueba con un toque desde su celular.')},
    {'tipo': 'App en el celular', 'titulo': 'Vivero y tienda de plantas', 'donde': 'Comercio · Quito',
     'cifra': '90 ventas y 80 seguimientos',
     'texto': ('Registra ventas, talleres y mantenimientos desde el celular, con la ficha de cada cliente '
               'y el recordatorio de saldos cada mes.')},
    {'tipo': 'Proceso automático', 'titulo': 'Cooperativa de ahorro', 'donde': 'Finanzas · Quito',
     'cifra': 'hasta 32 socios en seguimiento al día',
     'texto': ('El reporte de cartera se convierte cada día en listas de cobranza por responsable, con historial '
               'de gestiones, fotos de las visitas e informe en PDF.')},
    {'tipo': 'Agente de IA', 'titulo': 'Danna, nuestra asistente', 'donde': 'Servicios · Danos IA',
     'cifra': 'pruébalo ahora',
     'texto': ('Atiende nuestro WhatsApp y esta web, explica el servicio y agenda la demostración sola. '
               'Escríbele en el chat de la esquina.')},
]

FAQ_PORTADA = [
    ('¿Cuánto cuesta el asistente?',
     'Depende de tu negocio: cuántos canales atiendes, cuántos mensajes recibes y si necesitas agenda o algo a '
     'medida. Por eso empezamos con la demostración y el diagnóstico sin costo, y después te enviamos la propuesta '
     'por escrito, con la instalación y el mantenimiento mensual.'),
    ('¿Tengo que cambiar de número?',
     'No. El asistente trabaja en tu mismo número con la API oficial de WhatsApp Business y la coexistencia: '
     'tú sigues usando la app de WhatsApp Business en tu celular como siempre. Si hoy usas el WhatsApp normal, '
     'te ayudamos a pasarte con una copia de seguridad de tus chats.'),
    ('¿Y si la IA responde algo mal?',
     'Solo responde con la información de tu negocio que revisamos contigo. Lo importante, como citas, precios '
     'especiales o quejas, no sale sin tu aprobación, y si el cliente pide hablar con una persona te avisa al '
     'instante. Puedes entrar al panel y responder tú cuando quieras.'),
    ('¿Sirve para mi tipo de negocio?',
     'Si recibes preguntas repetidas por WhatsApp o das citas, casi seguro que sí: consultorios, tiendas, '
     'restaurantes, talleres, viveros y negocios de servicios. En la demostración lo vemos con ejemplos de tu '
     'propio negocio.'),
    ('¿Qué pasa en la demostración y diagnóstico sin costo?',
     'Es una reunión de 45 minutos, en persona en Quito o por videollamada. Te mostramos el asistente funcionando, '
     'revisamos qué tareas se repiten en tu negocio y te decimos con honestidad qué conviene automatizar primero. '
     'No tienes que comprar nada.'),
    ('¿DANOS IA trabaja con WhatsApp de forma oficial?',
     'Sí. Empresa verificada por Meta y proveedor de tecnología aprobado por Meta: el asistente usa la API oficial '
     'de WhatsApp Business, no aplicaciones no oficiales que ponen en riesgo tu número.'),
    ('¿Mis datos y los de mis clientes están seguros?',
     'Se guardan en un servidor propio de DANOS IA, con los datos delicados cifrados, y solo tú y nuestro equipo '
     'tienen acceso. No los vendemos ni los usamos para otra cosa. El detalle está en la política de privacidad.'),
]

# Testimonios: ocultos hasta tener permiso por escrito. Cada uno: {'texto', 'quien', 'negocio'}.
TESTIMONIOS_REALES = []

_COSTO = ('Depende de cuántos mensajes recibes y de si necesitas recordatorios o algo a medida. En la '
          'demostración sin costo lo vemos contigo y luego te enviamos la propuesta por escrito.')

RUBROS = [
    {
        'ruta': '/consultorios/', 'nombre': 'Consultorios y clínicas', 'corto': 'Consultorios',
        'singular': 'un consultorio',
        'h1': 'Asistente de WhatsApp con IA para consultorios en Quito',
        'title': 'Asistente de WhatsApp para consultorios en Quito | Danos IA',
        'description': ('Asistente con IA para el WhatsApp de tu consultorio en Quito: responde precios y horarios, '
                        'propone citas de tu calendario y tú las confirmas con un toque.'),
        'intro': ('El asistente de DANOS IA contesta el WhatsApp de tu consultorio al instante: responde precios, '
                  'horarios y ubicación, propone citas en los horarios libres de tu Google Calendar y te avisa en el '
                  'celular para que confirmes con un toque. Funciona en tu mismo número y nada se agenda sin tu '
                  'aprobación.'),
        'tareas': [
            'Responder precios de tratamientos, horarios y cómo llegar, también de noche y el fin de semana.',
            'Proponer citas en los huecos libres de tu agenda y pedir los datos del paciente.',
            'Recordar la cita al paciente unas horas antes para que no falte.',
            'Avisarte cuando alguien pide un especialista, tiene una urgencia o quiere hablar contigo.',
            'Guardar a cada paciente con su historial de conversaciones y citas en tu panel.',
        ],
        'h2_conversacion': '¿Cómo se agenda una cita con el asistente?',
        'texto_conversacion': ('El paciente escribe como siempre. El asistente le ofrece horarios libres, toma sus '
                               'datos y te envía la solicitud al celular con los botones Confirmar y No disponible. '
                               'Cuando confirmas, el paciente recibe el mensaje y la cita queda en tu calendario.'),
        'conversacion': [
            ('cliente', 'Hola, buenas tardes. ¿Tienen turno para una limpieza esta semana?'),
            ('asistente', '¡Hola! Claro. Tengo libre el jueves a las 10:00 o el viernes a las 15:30. ¿Cuál te queda mejor?'),
            ('cliente', 'El jueves a las 10.'),
            ('asistente', 'Perfecto. ¿Me confirmas tu nombre completo? Apenas la doctora apruebe la cita, te escribo.'),
        ],
        'caso': 'Consultorio dental', 'caso2': None,
        'faq': [
            ('¿El asistente puede dar diagnósticos o recetas?',
             'No. Solo da información de tu consultorio, como servicios, precios, horarios y ubicación, y agenda. '
             'Si un paciente pregunta algo clínico o tiene una urgencia, te lo pasa a ti al instante.'),
            ('¿Qué pasa si un día no atiendo?',
             'Le indicas tus días libres, vacaciones o semanas con otro horario, y solo ofrece los horarios en los '
             'que sí atiendes.'),
            ('¿Funciona con varios especialistas?',
             'Sí. Explica qué especialistas tienes y pide la cita para cada uno; tú o el especialista confirman el '
             'horario antes de que se agende.'),
            ('¿Cuánto cuesta para un consultorio?', _COSTO),
        ],
        'wa_texto': 'Hola, quiero agendar la demostración sin costo para mi consultorio',
    },
    {
        'ruta': '/tiendas/', 'nombre': 'Tiendas y comercios', 'corto': 'Tiendas',
        'singular': 'una tienda',
        'h1': 'Asistente de WhatsApp con IA para tiendas en Quito',
        'title': 'Asistente de WhatsApp para tiendas en Quito | Danos IA',
        'description': ('Asistente con IA para el WhatsApp de tu tienda en Quito: responde precios, pagos y envíos, '
                        'toma pedidos y te los pasa para confirmar. No pierdas más ventas.'),
        'intro': ('El asistente de DANOS IA atiende el WhatsApp de tu tienda al instante: responde precios, formas de '
                  'pago, horarios y envíos con la información que tú le das, toma el pedido con los datos del '
                  'cliente y te lo pasa para que lo confirmes. Así no pierdes ventas por contestar tarde, ni de noche '
                  'ni mientras atiendes en el local.'),
        'tareas': [
            'Responder precios, formas de pago, horarios y costos de envío.',
            'Compartir el enlace de tu catálogo o de tus redes cuando alguien pregunta qué tienes.',
            'Tomar el pedido con nombre, dirección y forma de entrega, y pasártelo para confirmar.',
            'Escribir a quienes preguntaron y no compraron, con un seguimiento amable.',
            'Registrar a cada cliente y sus compras para saber quién vuelve y cada cuánto.',
        ],
        'h2_conversacion': '¿Cómo atiende un pedido el asistente?',
        'texto_conversacion': ('El cliente pregunta por WhatsApp o Instagram. El asistente responde con tus precios, '
                               'toma los datos del pedido y te avisa en el celular. Tú confirmas la disponibilidad y la '
                               'entrega, y el cliente nunca se queda esperando una respuesta.'),
        'conversacion': [
            ('cliente', 'Hola, ¿hacen envíos a Cumbayá?'),
            ('asistente', '¡Hola! Sí, hacemos envíos a Cumbayá de lunes a sábado. ¿Qué producto te interesa?'),
            ('cliente', 'La lámpara que publicaron ayer.'),
            ('asistente', 'Buena elección. Te paso con el equipo para confirmar la disponibilidad y el costo del envío; te escriben en unos minutos.'),
        ],
        'caso': 'Vivero y tienda de plantas', 'caso2': None,
        'faq': [
            ('¿El asistente puede cobrar por mí?',
             'No recibe pagos. Puede dar tus datos de transferencia o el enlace de pago que ya usas, y tú confirmas '
             'el pago antes de enviar el pedido.'),
            ('¿Funciona también en Instagram?',
             'Sí. El asistente puede atender WhatsApp, Instagram, Messenger y el chat de tu web, y todo llega al '
             'mismo panel.'),
            ('¿Qué pasa si preguntan por algo que no vendo?',
             'Le dices qué ofreces y qué no. Si no sabe la respuesta, no inventa: le dice al cliente que te consulta '
             'y te pasa la conversación.'),
            ('¿Cuánto cuesta para una tienda?', _COSTO),
        ],
        'wa_texto': 'Hola, quiero agendar la demostración sin costo para mi tienda',
    },
    {
        'ruta': '/restaurantes/', 'nombre': 'Restaurantes y cafeterías', 'corto': 'Restaurantes',
        'singular': 'un restaurante',
        'h1': 'Asistente de WhatsApp con IA para restaurantes en Quito',
        'title': 'Asistente de WhatsApp para restaurantes en Quito | Danos IA',
        'description': ('Asistente con IA para el WhatsApp de tu restaurante en Quito: comparte el menú, responde '
                        'horarios y toma reservas y pedidos que tú confirmas con un toque.'),
        'intro': ('El asistente de DANOS IA contesta el WhatsApp de tu restaurante en la hora pico: comparte el menú '
                  'del día, responde horarios y si hay parqueadero, toma reservas para la fecha y la hora que el '
                  'cliente pide y te avisa para que las confirmes. Tú cocinas y atiendes; los mensajes no se quedan '
                  'sin respuesta.'),
        'tareas': [
            'Compartir el menú del día, los precios y las promociones.',
            'Tomar reservas con número de personas, fecha y hora, y pasártelas para confirmar.',
            'Responder horarios, ubicación, parqueadero y si aceptan tarjeta.',
            'Recibir pedidos para retirar o a domicilio con los datos de entrega.',
            'Recordar la reserva al cliente el mismo día.',
        ],
        'h2_conversacion': '¿Cómo toma una reserva el asistente?',
        'texto_conversacion': ('El cliente pide la mesa por WhatsApp. El asistente toma el número de personas, el día, '
                               'la hora y el nombre, y te envía la reserva al celular. Con tu confirmación, el cliente '
                               'recibe la respuesta y la reserva queda anotada en tu panel.'),
        'conversacion': [
            ('cliente', 'Buenas, ¿tienen mesa para 6 el sábado a las 13:00?'),
            ('asistente', '¡Hola! Te ayudo con la reserva para 6 personas el sábado a las 13:00. ¿A nombre de quién la anoto?'),
            ('cliente', 'De Andrés.'),
            ('asistente', 'Listo, Andrés. Te confirmo en unos minutos, apenas el restaurante apruebe la mesa.'),
        ],
        'caso': 'Danna, nuestra asistente', 'caso2': 'Consultorio dental',
        'faq': [
            ('¿Puede tomar pedidos a domicilio?',
             'Sí. Toma el pedido, la dirección y la forma de pago y te lo pasa para que lo confirmes. Si ya trabajas '
             'con aplicaciones de entrega, puede indicarles a tus clientes cómo pedir por ahí.'),
            ('¿Cómo sabe el menú del día?',
             'Lo actualizas tú en tu panel o nos lo envías, y el asistente lo usa para responder. Si algo se acabó, '
             'lo cambias y listo.'),
            ('¿Qué hace con las quejas?',
             'No discute: pide disculpas, toma los datos y te avisa al instante para que respondas tú.'),
            ('¿Cuánto cuesta para un restaurante?', _COSTO),
        ],
        'wa_texto': 'Hola, quiero agendar la demostración sin costo para mi restaurante',
    },
    {
        'ruta': '/talleres/', 'nombre': 'Talleres y servicios técnicos', 'corto': 'Talleres',
        'singular': 'un taller',
        'h1': 'Asistente de WhatsApp con IA para talleres en Quito',
        'title': 'Asistente de WhatsApp para talleres en Quito | Danos IA',
        'description': ('Asistente con IA para el WhatsApp de tu taller en Quito: pregunta el problema, explica tus '
                        'servicios y agenda revisiones que tú confirmas desde el celular.'),
        'intro': ('El asistente de DANOS IA atiende el WhatsApp de tu taller mientras trabajas: pregunta qué le pasa '
                  'al vehículo o al equipo, explica tus servicios y horarios, agenda la revisión en un horario libre '
                  'y te avisa en el celular para que la confirmes. Así no se te escapan clientes por tener las manos '
                  'ocupadas.'),
        'tareas': [
            'Preguntar el problema, la marca, el modelo y el año antes de que llegue el cliente.',
            'Agendar revisiones y mantenimientos en tus horarios libres.',
            'Explicar tus servicios, garantías y formas de pago.',
            'Recordar el próximo mantenimiento a los clientes que ya vinieron.',
            'Pasarte las cotizaciones que necesitan tu revisión, con los datos ya ordenados.',
        ],
        'h2_conversacion': '¿Cómo agenda una revisión el asistente?',
        'texto_conversacion': ('El cliente cuenta el problema por WhatsApp. El asistente hace las preguntas que tú '
                               'harías, ofrece un horario libre y te envía el resumen al celular. Cuando llega al '
                               'taller, ya sabes qué revisar.'),
        'conversacion': [
            ('cliente', 'Hola, mi carro hace un ruido al frenar. ¿Lo pueden revisar?'),
            ('asistente', 'Hola. Claro, podemos revisarlo. ¿Qué marca y modelo es, y de qué año?'),
            ('cliente', 'Un Chevrolet Aveo 2015.'),
            ('asistente', 'Gracias. Tengo libre mañana a las 9:00 o a las 14:00 para la revisión de frenos. ¿Cuál prefieres?'),
        ],
        'caso': 'Danna, nuestra asistente', 'caso2': 'Consultorio dental',
        'faq': [
            ('¿Puede dar precios de reparaciones?',
             'Da los precios fijos que tú le indiques, como un cambio de aceite o una revisión. Para lo que necesita '
             'verse en el taller, explica que el precio se confirma al revisar.'),
            ('¿Sirve para servicios técnicos a domicilio?',
             'Sí. Pregunta el problema, toma la dirección y propone la visita en tus horarios libres; tú la confirmas '
             'desde el celular.'),
            ('¿Y si un cliente insiste en hablar conmigo?',
             'Te avisa al instante con el resumen de la conversación, y respondes desde tu WhatsApp o desde el panel.'),
            ('¿Cuánto cuesta para un taller?', _COSTO),
        ],
        'wa_texto': 'Hola, quiero agendar la demostración sin costo para mi taller',
    },
    {
        'ruta': '/viveros/', 'nombre': 'Viveros y venta de plantas', 'corto': 'Viveros',
        'singular': 'un vivero',
        'h1': 'Asistente de WhatsApp con IA para viveros en Quito',
        'title': 'Asistente de WhatsApp para viveros en Quito | Danos IA',
        'description': ('Asistente con IA y app en el celular para viveros en Quito: responde precios y envíos, toma '
                        'pedidos y registra ventas y seguimientos de tus clientes sin papel.'),
        'intro': ('El asistente de DANOS IA responde el WhatsApp de tu vivero cuando estás regando o atendiendo: da '
                  'precios, tamaños, horarios y cómo llegar, toma pedidos y entregas a domicilio y recuerda a tus '
                  'clientes los talleres, mantenimientos o saldos pendientes. Con una app sencilla, además registras '
                  'ventas y seguimientos desde el celular.'),
        'tareas': [
            'Responder precios, tamaños, horarios de atención y cómo llegar.',
            'Explicar cuidados básicos con la información que tú le das.',
            'Tomar pedidos y entregas a domicilio con los datos del cliente.',
            'Recordar talleres, mantenimientos y saldos pendientes.',
            'Registrar ventas y seguimientos desde el celular con una app hecha para tu vivero.',
        ],
        'h2_conversacion': '¿Cómo atiende a un cliente el asistente?',
        'texto_conversacion': ('El cliente pregunta por una planta o un regalo. El asistente responde con tu '
                               'información, pregunta para cuándo lo necesita y si lo retira o se lo envías, y te pasa '
                               'el pedido listo para confirmar.'),
        'conversacion': [
            ('cliente', 'Hola, ¿tienen suculentas para regalo?'),
            ('asistente', '¡Hola! Sí, tenemos suculentas en maceta de varios tamaños. ¿Para cuándo lo necesitas, y lo retiras o te lo enviamos?'),
            ('cliente', 'Para el viernes, con envío al norte de Quito.'),
            ('asistente', 'Perfecto. Te paso con el vivero para confirmar el modelo y el costo del envío.'),
        ],
        'caso': 'Vivero y tienda de plantas', 'caso2': None,
        'faq': [
            ('¿El asistente sabe de plantas?',
             'Sabe lo que tú le enseñas: tus plantas, precios y cuidados. Si alguien pregunta algo que no está en tu '
             'información, te lo pasa en lugar de inventar.'),
            ('¿Qué es la app para registrar ventas?',
             'Una app sencilla en el celular, conectada a tus propias hojas de Google, para anotar ventas, talleres y '
             'mantenimientos, ver la ficha de cada cliente y recordar los saldos. Es la que usa el vivero de nuestro '
             'caso.'),
            ('¿Puedo empezar solo con la app o solo con el asistente?',
             'Sí. En el diagnóstico vemos qué te quita más tiempo y empezamos por ahí.'),
            ('¿Cuánto cuesta para un vivero?', _COSTO),
        ],
        'wa_texto': 'Hola, quiero agendar la demostración sin costo para mi vivero',
    },
]

WIDGET = {
    'src': 'https://crm-prueba.danosia.app/widget.js',
    'data-api-key': 'ryWwdEoy2SJ7Z5sEg_eb52TKzbvSx3G66FcQbjT7Bk4',   # pública por diseño (solo abre el chat)
    'data-api-base': 'https://crm-prueba.danosia.app',
    'data-title': 'Danna · DANOS IA',
    'data-greeting': '¡Hola! 👋 Escríbenos y te respondemos al instante.',
    'data-subtitle': 'Asistente virtual · respuestas automáticas',
    'data-brand': '#f05b21',
    'data-privacy-url': 'https://danosia.app/privacidad/',
}
