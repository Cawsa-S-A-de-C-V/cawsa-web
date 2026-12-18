# English text. Each page is a function that receives the root path (for images).
WA = "https://wa.me/529932183205"
MAP = "https://www.google.com/maps/search/?api=1&query=Planta+CAWSA+SA+de+CV+C%C3%A1rdenas+Tabasco"

def home(r):
    return f"""
<section class="hero" style="background-image:url('{r}img/hero-muestra.jpg')"><div class="wrap">
<h1>Treatment plant for special-handling and hazardous waste</h1>
<p>Turning waste into safe solutions. Treatment and final disposal under ASEA authorisations and ISO&nbsp;14001 certification, in Tabasco, Mexico.</p>
<div class="acts"><a class="btn" href="contact.html">Get in touch</a><a class="btn ghost" href="permits.html">See our permits</a></div>
</div></section>

<section><div class="wrap two">
<div><h2>About us</h2>
<p class="lead">CAWSA, S.A. de C.V. specialises in the treatment and final disposal of special-handling waste, such as drill cuttings.</p>
<p>Our operation is backed by ISO&nbsp;14001 certification, which underpins our commitment to responsible environmental management.</p></div>
<img src="{r}img/fosa-tratamiento.jpg" alt="Waste treatment pit at the CAWSA plant">
</div></section>

<section class="soft"><div class="wrap">
<h2>Services</h2>
<p class="lead">Three service lines, each covered by its own authorisation.</p>
<div class="cards">
<div class="card"><img src="{r}img/excavadora.jpg" alt="Excavator moving material at the plant"><div>
<span class="tag">ASEA authorisation</span><h3>Conditioning and final disposal of special-handling waste</h3>
<ul><li>Water-based drilling muds and cuttings</li><li>Oil-based drilling muds and cuttings</li></ul></div></div>
<div class="card"><img src="{r}img/pipa-descarga.jpg" alt="Tanker discharging waste at the plant"><div>
<span class="tag">Bienestar authorisation</span><h3>Treatment of special-handling waste</h3>
<ul><li>Bentonite muds</li><li>Oily water (outside the hydrocarbons sector)</li><li>Water in contact with bentonite waste</li><li>Non-hazardous industrial wastewater</li><li>Water from hydrostatic testing</li></ul></div></div>
<div class="card"><img src="{r}img/operador.jpg" alt="Operator in protective equipment at the plant"><div>
<span class="tag">ASEA authorisation</span><h3>Treatment of hazardous waste</h3>
<ul><li>Oil-based drilling muds and cuttings</li><li>Oily water</li><li>Hydrocarbon-contaminated soil</li><li>Soil-like materials</li></ul></div></div>
</div></div></section>

<section><div class="wrap">
<h2>How we work</h2>
<div class="steps">
<div><b>1</b><h3>Extraction and preparation of contaminated material</h3></div>
<div><b>2</b><h3>Treatment and cleaning</h3></div>
<div><b>3</b><h3>Final disposal of treated waste</h3></div>
</div></div></section>

<section class="darkband"><div class="wrap facts">
<div><b>2013</b>Year founded</div>
<div><b>ISO 14001</b>Certified environmental management</div>
<div><b>Tabasco</b>Strategic location for the energy sector</div>
</div></section>

<section class="soft"><div class="wrap">
<h2>Our clients trust us</h2>
<div class="quotes">
<blockquote><p>“The staff are excellent, the facilities are first-class, and the plant's entry protocols for people and vehicles give real confidence in site safety. Their waste treatment processes also meet the current environmental regulations we need.”</p><cite>Constructora y Comercializadora Maya</cite></blockquote>
<blockquote><p>“It is a real pleasure to have a reliable, socially responsible partner that meets the standards the oil industry demands in the region. Their effort to deliver their processes on time and in full is a mark of quality, and their team's strong commitment adds up to excellent teamwork.”</p><cite>Burgos Drilling</cite></blockquote>
</div>
<p class="lead" style="font-size:14px;margin-top:14px">Testimonials translated from Spanish.</p>
</div></section>
"""

PERMITS = [
    ("ASEA", "Safety, Energy and Environment Agency (federal)", "Authorisation to treat hazardous waste from hydrocarbons-sector activities."),
    ("ASEA", "Safety, Energy and Environment Agency (federal)", "Authorisation to handle hazardous waste, category G: treatment of contaminated soil."),
    ("ASEA", "Safety, Energy and Environment Agency (federal)", "Authorisation of a final disposal site for special-handling waste from the hydrocarbons sector."),
    ("CONAGUA", "National Water Commission (federal)", "Concession title for wastewater discharge."),
    ("SEMADES", "Secretariat of Environment and Sustainable Development", "Authorisation to treat special-handling waste."),
]

def permits(r):
    rows = "".join(f'<div class="permit"><div class="who">{a}<small>{b}</small></div><div>{c}</div></div>' for a, b, c in PERMITS)
    return f"""
<section class="hero" style="background-image:url('{r}img/bosque.jpg')"><div class="wrap">
<h1>Permits and authorisations</h1>
<p>We operate under the federal and state authorisations required to manage special-handling and hazardous waste.</p>
<div class="acts"><a class="btn" href="contact.html">Book a consultation</a></div>
</div></section>
<section><div class="wrap">
<h2>Environmental permits</h2>
<p class="lead">Current permits by issuing authority.</p>
<div class="permits">{rows}</div>
</div></section>
"""

def contact(r):
    return f"""
<section class="hero" style="background-image:url('{r}img/bascula.jpg')"><div class="wrap">
<h1>Contact us</h1>
<p>Tell us what waste you need treated and we will advise you on the service and requirements.</p>
<div class="acts"><a class="btn" href="{WA}">Message us on WhatsApp</a></div>
</div></section>
<section><div class="wrap">
<h2>Contact details</h2>
<div class="contact">
<a href="mailto:informes@cawsa.com.mx"><b>Email</b><span>informes@cawsa.com.mx</span></a>
<a href="{WA}"><b>Calls and WhatsApp</b><span>+52 993 218 3205</span></a>
<a href="tel:+529931871258"><b>Calls</b><span>+52 993 187 1258</span></a>
<a href="{MAP}"><b>Plant location</b><span>Cárdenas, Tabasco · Open in Google Maps</span></a>
</div>
</div></section>
"""

def ptar(r):
    return f"""
<section class="hero" style="background-image:url('{r}img/tanque-circular.jpg')"><div class="wrap">
<h1>Wastewater treatment (PTAR)</h1>
<p>A highly trained team and our own facilities for treating wastewater.</p>
<div class="acts"><a class="btn" href="contact.html">Request information</a></div>
</div></section>
<section><div class="wrap two">
<div><h2>Our solution</h2>
<p class="lead">We offer wastewater treatment with a highly trained team and our own facilities.</p>
<p>Our service is designed to give you regulatory compliance, operational efficiency and a responsible environmental image for your business.</p>
<p>Trust us to look after what matters most: your company, your surroundings and your reputation.</p></div>
<img src="{r}img/laboratorio.jpg" alt="Water sample being analysed in the plant laboratory">
</div></section>
<section class="soft"><div class="wrap">
<div class="cards">
<div class="card"><img src="{r}img/patio-tanques.jpg" alt="Water storage tanks at the plant"><div><h3>Our own facilities</h3><p>Infrastructure dedicated to receiving and treating wastewater.</p></div></div>
<div class="card"><img src="{r}img/fosa-tratamiento.jpg" alt="Treatment pit"><div><h3>Regulatory compliance</h3><p>Discharge covered by a CONAGUA concession title.</p></div></div>
</div></div></section>
"""

T = {
    "slug": {"home": "index.html", "permits": "permits.html", "contact": "contact.html", "ptar": "wastewater-treatment.html"},
    "nav": {"home": "Home", "permits": "Permits", "contact": "Contact", "ptar": "Wastewater"},
    "title": {"home": "CAWSA | Special-handling and hazardous waste treatment", "permits": "Permits and authorisations | CAWSA", "contact": "Contact | CAWSA", "ptar": "Wastewater treatment | CAWSA"},
    "desc": {"home": "Treatment and final disposal plant for special-handling and hazardous waste in Tabasco, Mexico, with ASEA authorisations and ISO 14001.", "permits": "CAWSA's permits from ASEA, CONAGUA and SEMADES.", "contact": "Contact CAWSA by email, phone or WhatsApp.", "ptar": "Wastewater treatment service with our own facilities in Tabasco, Mexico."},
    "navlabel": "Main menu", "langlabel": "Language",
    "pages": {"home": home, "permits": permits, "contact": contact, "ptar": ptar},
    "footer": {"about": "Treatment plant for special-handling and hazardous waste in Tabasco, Mexico.", "contact": "Contact", "callswa": "Calls and WhatsApp", "calls": "Calls", "pages": "Pages", "year": "2026", "iso": "ISO 14001 certified"},
}
