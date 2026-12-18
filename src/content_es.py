# Texto en español. Cada página es una función que recibe la ruta raíz (para imágenes).
WA = "https://wa.me/529932183205"
MAP = "https://www.google.com/maps/search/?api=1&query=Planta+CAWSA+SA+de+CV+C%C3%A1rdenas+Tabasco"

def home(r):
    return f"""
<section class="hero" style="background-image:url('{r}img/hero-muestra.jpg')"><div class="wrap">
<h1>Planta de tratamiento de residuos de manejo especial y peligrosos</h1>
<p>Transformando residuos en soluciones seguras. Tratamiento y disposición final con autorizaciones de ASEA y certificación ISO&nbsp;14001, en Tabasco.</p>
<div class="acts"><a class="btn" href="contacto.html">Comunícate ahora</a><a class="btn ghost" href="permisos-y-autorizaciones.html">Ver permisos</a></div>
</div></section>

<section><div class="wrap two">
<div><h2>Nosotros</h2>
<p class="lead">En CAWSA, S.A. de C.V. somos una empresa especializada en el tratamiento y disposición final de residuos de manejo especial, como los recortes de perforación.</p>
<p>Nuestra operación está respaldada por la certificación ISO&nbsp;14001, que garantiza nuestro compromiso con la gestión ambiental responsable.</p></div>
<img src="{r}img/fosa-tratamiento.jpg" alt="Fosa de tratamiento de residuos en la planta CAWSA">
</div></section>

<section class="soft"><div class="wrap">
<h2>Servicios</h2>
<p class="lead">Tres líneas de servicio, cada una amparada por su autorización correspondiente.</p>
<div class="cards">
<div class="card"><img src="{r}img/excavadora.jpg" alt="Excavadora moviendo material en la planta"><div>
<span class="tag">Autorización ASEA</span><h3>Acondicionamiento y disposición final de residuos de manejo especial</h3>
<ul><li>Lodos y recortes de perforación base agua</li><li>Lodos y recortes de perforación base aceite</li></ul></div></div>
<div class="card"><img src="{r}img/pipa-descarga.jpg" alt="Pipa descargando residuos en la planta"><div>
<span class="tag">Autorización Bienestar</span><h3>Tratamiento de residuos de manejo especial</h3>
<ul><li>Lodos bentónicos</li><li>Aguas aceitosas (fuera del sector hidrocarburos)</li><li>Aguas de contacto con residuos bentónicos</li><li>Aguas residuales industriales no peligrosas</li><li>Aguas provenientes de pruebas hidrostáticas</li></ul></div></div>
<div class="card"><img src="{r}img/operador.jpg" alt="Operador con equipo de protección en la planta"><div>
<span class="tag">Autorización ASEA</span><h3>Tratamiento de residuos peligrosos</h3>
<ul><li>Lodos y recortes de perforación base aceite</li><li>Aguas aceitosas</li><li>Suelos contaminados con hidrocarburos</li><li>Materiales semejantes a suelos</li></ul></div></div>
</div></div></section>

<section><div class="wrap">
<h2>Cómo trabajamos</h2>
<div class="steps">
<div><b>1</b><h3>Extracción y preparación del material contaminado</h3></div>
<div><b>2</b><h3>Tratamiento y limpieza</h3></div>
<div><b>3</b><h3>Disposición final de residuos tratados</h3></div>
</div></div></section>

<section class="darkband"><div class="wrap facts">
<div><b>2013</b>Año de fundación</div>
<div><b>ISO 14001</b>Gestión ambiental certificada</div>
<div><b>Tabasco</b>Ubicación estratégica para el sector energético</div>
</div></section>

<section class="soft"><div class="wrap">
<h2>Nuestros clientes confían en nosotros</h2>
<div class="quotes">
<blockquote><p>“La atención del personal es excelente, cuentan con instalaciones de primera y en el servicio en planta los protocolos de ingreso de personal y unidades brindan la confianza de seguridad en el lugar. Además, cuentan con procesos de tratamiento de residuos que se alinean a las normativas ambientales vigentes que necesitamos.”</p><cite>Constructora y Comercializadora Maya</cite></blockquote>
<blockquote><p>“Es un verdadero placer contar con un aliado confiable y socialmente responsable con las directrices que exige la industria petrolera en la región. Sus esfuerzos al cumplir en tiempo y forma con el desarrollo de sus procesos son un sello de calidad. El alto compromiso de sus colaboradores es una suma de excelente trabajo en equipo.”</p><cite>Burgos Drilling</cite></blockquote>
</div></div></section>
"""

PERMITS = [
    ("ASEA", "Agencia de Seguridad, Energía y Ambiente", "Autorización para el tratamiento de residuos peligrosos para actividades del sector hidrocarburos."),
    ("ASEA", "Agencia de Seguridad, Energía y Ambiente", "Autorización para el manejo de residuos peligrosos, modalidad G: tratamiento de suelos contaminados."),
    ("ASEA", "Agencia de Seguridad, Energía y Ambiente", "Autorización de un sitio de disposición final de residuos de manejo especial provenientes del sector hidrocarburos."),
    ("CONAGUA", "Comisión Nacional del Agua", "Título de concesión para descarga de aguas residuales."),
    ("SEMADES", "Secretaría de Medio Ambiente y Desarrollo Sostenible", "Autorización para el tratamiento de residuos de manejo especial."),
]

def permits(r):
    rows = "".join(f'<div class="permit"><div class="who">{a}<small>{b}</small></div><div>{c}</div></div>' for a, b, c in PERMITS)
    return f"""
<section class="hero" style="background-image:url('{r}img/bosque.jpg')"><div class="wrap">
<h1>Permisos y autorizaciones</h1>
<p>Operamos con las autorizaciones federales y estatales que exige el manejo de residuos de manejo especial y peligrosos.</p>
<div class="acts"><a class="btn" href="contacto.html">Reserva una asesoría</a></div>
</div></section>
<section><div class="wrap">
<h2>Impacto ambiental</h2>
<p class="lead">Permisos vigentes por dependencia.</p>
<div class="permits">{rows}</div>
</div></section>
"""

def contact(r):
    return f"""
<section class="hero" style="background-image:url('{r}img/bascula.jpg')"><div class="wrap">
<h1>Contáctanos</h1>
<p>Cuéntanos qué residuo necesitas tratar y te orientamos sobre el servicio y los requisitos.</p>
<div class="acts"><a class="btn" href="{WA}">Escríbenos por WhatsApp</a></div>
</div></section>
<section><div class="wrap">
<h2>Datos de contacto</h2>
<div class="contact">
<a href="mailto:informes@cawsa.com.mx"><b>Correo</b><span>informes@cawsa.com.mx</span></a>
<a href="{WA}"><b>Llamadas y WhatsApp</b><span>993 218 3205</span></a>
<a href="tel:+529931871258"><b>Llamadas</b><span>993 187 1258</span></a>
<a href="{MAP}"><b>Ubicación de la planta</b><span>Cárdenas, Tabasco · Ver en Google Maps</span></a>
</div></div></section>
"""

def ptar(r):
    return f"""
<section class="hero" style="background-image:url('{r}img/tanque-circular.jpg')"><div class="wrap">
<h1>Tratamiento de aguas residuales (PTAR)</h1>
<p>Equipo altamente capacitado e instalaciones propias para el tratamiento de aguas residuales.</p>
<div class="acts"><a class="btn" href="contacto.html">Solicita información</a></div>
</div></section>
<section><div class="wrap two">
<div><h2>Nuestra solución</h2>
<p class="lead">Ofrecemos el servicio de tratamiento de aguas residuales con un equipo altamente capacitado e instalaciones propias.</p>
<p>Nuestra solución está diseñada para brindarte cumplimiento normativo, eficiencia operativa y una imagen empresarial responsable con el medio ambiente.</p>
<p>Confía en nosotros para cuidar lo que más importa: tu empresa, tu entorno y tu reputación.</p></div>
<img src="{r}img/laboratorio.jpg" alt="Análisis de una muestra de agua en el laboratorio de la planta">
</div></section>
<section class="soft"><div class="wrap">
<div class="cards">
<div class="card"><img src="{r}img/patio-tanques.jpg" alt="Tanques de almacenamiento de agua en la planta"><div><h3>Instalaciones propias</h3><p>Infraestructura dedicada a la recepción y tratamiento de aguas residuales.</p></div></div>
<div class="card"><img src="{r}img/fosa-tratamiento.jpg" alt="Fosa de tratamiento"><div><h3>Cumplimiento normativo</h3><p>Descarga amparada por título de concesión de CONAGUA.</p></div></div>
</div></div></section>
"""

T = {
    "slug": {"home": "index.html", "permits": "permisos-y-autorizaciones.html", "contact": "contacto.html", "ptar": "ptar.html"},
    "nav": {"home": "Inicio", "permits": "Permisos", "contact": "Contacto", "ptar": "PTAR"},
    "title": {"home": "CAWSA | Tratamiento de residuos de manejo especial y peligrosos", "permits": "Permisos y autorizaciones | CAWSA", "contact": "Contacto | CAWSA", "ptar": "Tratamiento de aguas residuales | CAWSA"},
    "desc": {"home": "Planta de tratamiento y disposición final de residuos de manejo especial y peligrosos en Tabasco, con autorizaciones de ASEA e ISO 14001.", "permits": "Permisos y autorizaciones de CAWSA ante ASEA, CONAGUA y SEMADES.", "contact": "Contacta a CAWSA: correo, teléfono y WhatsApp.", "ptar": "Servicio de tratamiento de aguas residuales con instalaciones propias en Tabasco."},
    "navlabel": "Menú principal", "langlabel": "Idioma",
    "pages": {"home": home, "permits": permits, "contact": contact, "ptar": ptar},
    "footer": {"about": "Planta de tratamiento de residuos de manejo especial y peligrosos en Tabasco, México.", "contact": "Contacto", "callswa": "Llamadas y WhatsApp", "calls": "Llamadas", "pages": "Páginas", "year": "2026", "iso": "Certificación ISO 14001"},
}
