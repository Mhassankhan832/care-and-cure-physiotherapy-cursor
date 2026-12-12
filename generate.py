#!/usr/bin/env python3
"""Generate Care & Cure static site. Run: python3 generate.py"""
import os, html
ROOT = os.path.dirname(os.path.abspath(__file__))
WA = "https://wa.me/923369900452"
PHONE = "03369900452"
EMAIL = "carecurephysiotherapyrehabilit@gmail.com"

def wa_link(text):
    from urllib.parse import quote
    return WA + "?text=" + quote(text)

LOGO_SVG = """<svg class="logo-mark" viewBox="0 0 64 64" role="img" aria-label="Care and Cure logo"><circle cx="32" cy="32" r="30" fill="#0b2240"/><path d="M14 44c6-10 12-14 18-14s12 4 18 14" fill="none" stroke="#2e8b57" stroke-width="5" stroke-linecap="round"/><path d="M32 14v22" stroke="#8fe0ae" stroke-width="5" stroke-linecap="round"/><circle cx="32" cy="20" r="3.2" fill="#fff"/><circle cx="32" cy="28" r="3.2" fill="#fff"/><circle cx="32" cy="36" r="3.2" fill="#fff"/><path d="M20 12l12-5 12 5-12 5z" fill="#c9a227"/></svg>"""
WA_SVG = """<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3C9.4 3 4 8.3 4 14.9c0 2.6.8 5 2.3 7.1L4 29l7.2-2.2c1.5.8 3.1 1.2 4.8 1.2 6.6 0 12-5.3 12-11.9S22.6 3 16 3zm5.9 16.7c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.4-.7-2.9-1.1-4.7-4-4.9-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .6l-.4.6-.4.5c-.1.1-.3.3-.1.6.2.3.8 1.4 1.8 2.2 1.2 1.1 2.3 1.5 2.6 1.6.3.1.5.1.7-.1l1-1.2c.2-.3.4-.2.7-.1l2.1 1c.3.2.5.3.6.4 0 .1 0 .7-.2 1.3z"/></svg>"""

NAV = [("Home","/"),("About","/about"),("Services","/services"),("Conditions","/conditions"),
       ("Workshops","/workshops"),("Camps","/camps"),("Careers","/careers"),("Contact","/contact")]

SCHEMA = """<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Physiotherapy","name":"Care & Cure Physiotherapy & Rehabilitation Institute","slogan":"Care Today, Cure Tomorrow","telephone":"+923369900452","email":"%s","address":{"@type":"PostalAddress","addressLocality":"DHA Phase 2 Extension","addressRegion":"Karachi","addressCountry":"PK"},"areaServed":"Karachi","medicalSpecialty":"Physiotherapy","availableService":[{"@type":"MedicalTherapy","name":"Home Physiotherapy"},{"@type":"MedicalTherapy","name":"Qualified Nursing Staff"},{"@type":"MedicalTherapy","name":"Professional Nursing Attendants"}]}
</script>""" % EMAIL

def page(slug, title, desc, body, active=""):
    nav = "".join(f'<li><a href="{u}"{" class=\"active\"" if u==active else ""}>{n}</a></li>' for n,u in NAV)
    canonical = "https://care-and-cure-physiotherapy-cursor.vercel.app" + ("" if slug=="index" else "/"+slug)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Care &amp; Cure Physiotherapy &amp; Rehabilitation Institute">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#0b2240">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/styles.css">
{SCHEMA}
</head>
<body>
<div class="topbar"><div class="wrap">
<span>📍 DHA Phase 2 Extension, Karachi — home services across Karachi</span>
<span>Call / WhatsApp: <a href="tel:+923369900452">{PHONE}</a> &nbsp;·&nbsp; <a href="mailto:{EMAIL}">{EMAIL}</a></span>
</div></div>
<header class="site"><div class="wrap header-in">
<a class="logo" href="/" aria-label="Care and Cure home">{LOGO_SVG}<span><span class="logo-name">Care <span>&amp; Cure</span></span><br><span class="logo-sub">Physiotherapy &amp; Rehabilitation Institute</span></span></a>
<button class="menu-btn" aria-expanded="false" aria-label="Open menu">☰ Menu</button>
<nav class="main" aria-label="Main navigation"><ul>{nav}</ul></nav>
<div class="header-cta"><a class="btn btn-outline" href="tel:+923369900452">📞 {PHONE}</a><a class="btn btn-green" href="/book">Book Consultation</a></div>
</div></header>
<main>
{body}
</main>
<footer class="site"><div class="wrap">
<div class="footer-grid">
<div>{LOGO_SVG}<h3>Care &amp; Cure</h3><p>Care &amp; Cure Physiotherapy &amp; Rehabilitation Institute — high-quality, accessible, evidence-based rehabilitation at our DHA clinic and at your home across Karachi.</p><p><strong>Care Today, Cure Tomorrow.</strong></p></div>
<div><h3>Services</h3><ul>
<li><a href="/services#physiotherapy">Physiotherapy Home Services</a></li>
<li><a href="/services#nursing">Qualified Nursing Staff</a></li>
<li><a href="/services#attendants">Nursing Attendants</a></li>
<li><a href="/conditions">Conditions We Treat</a></li>
<li><a href="/book">Book Consultation</a></li></ul></div>
<div><h3>Institute</h3><ul>
<li><a href="/about">About Us</a></li>
<li><a href="/workshops">Workshops &amp; Training</a></li>
<li><a href="/camps">Free Medical Camps</a></li>
<li><a href="/camps#setup">Clinical Setup Consultation</a></li>
<li><a href="/careers">Careers — We're Hiring</a></li></ul></div>
<div><h3>Contact</h3><ul>
<li>📍 DHA Phase 2 Extension, Karachi</li>
<li>📞 <a href="tel:+923369900452">{PHONE}</a></li>
<li>💬 <a href="{WA}">WhatsApp {PHONE}</a></li>
<li>✉️ <a href="mailto:{EMAIL}">{EMAIL}</a></li></ul>
<p><a class="btn btn-wa" href="{wa_link('Assalam-o-Alaikum, I would like to ask about Care & Cure services.')}">Chat on WhatsApp</a></p></div>
</div>
<div class="footer-bottom"><span>© <span id="year">2026</span> Care &amp; Cure Physiotherapy &amp; Rehabilitation Institute. All rights reserved.</span><span>Healing Through Care, Excellence Through Rehabilitation</span></div>
</div></footer>
<a class="wa-float" href="{wa_link('Assalam-o-Alaikum, I would like to book a consultation with Care & Cure.')}" target="_blank" rel="noopener" aria-label="Chat with Care and Cure on WhatsApp">{WA_SVG}</a>
<div class="mobile-bar"><a href="tel:+923369900452">📞 Call</a><a href="{WA}" target="_blank" rel="noopener">💬 WhatsApp</a><a href="/book">Book Now</a></div>
<script src="/assets/app.js" defer></script>
</body>
</html>
"""

def hero_page(eyebrow, h1, lead, crumb):
    return f"""<section class="page-hero"><div class="wrap">
<div class="crumbs"><a href="/">Home</a> › {crumb}</div>
<span class="eyebrow">{eyebrow}</span><h1>{h1}</h1><p>{lead}</p>
<div class="hero-ctas"><a class="btn btn-wa" href="{wa_link('Assalam-o-Alaikum, I would like to book a consultation with Care & Cure.')}">💬 Book on WhatsApp</a><a class="btn btn-white" href="/book">Book Consultation</a></div>
</div></section>"""

def cta_band(title="Your Health, Our Priority", text="Tell us about the patient and the problem — we will guide you to the right service and confirm the price on WhatsApp before any visit."):
    return f"""<section class="section"><div class="wrap"><div class="cta-band">
<div><h2>{title}</h2><p>{text}</p></div>
<div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-white" href="/book">Book Consultation</a><a class="btn btn-navy" href="{wa_link('Assalam-o-Alaikum, please share the price and details for your services.')}">Get Price on WhatsApp</a></div>
</div></div></section>"""

PHYSIO = ["Stroke Rehabilitation","Paralysis Management","Back & Neck Pain","Shoulder Pain & Frozen Shoulder","Knee Pain & Arthritis","Sports Injuries","Post-Surgical Rehabilitation","Sciatica","Balance & Mobility Training","Geriatric Physiotherapy","Posture Correction","Pain Management"]
NURSING = ["Home Nursing Care","Post-Operative Care","Patient Monitoring","Medication Management","Elderly Care"]
ATTENDANT = ["Bedridden Patient Care","Daily Living Assistance","Personal Hygiene Support","Mobility & Transfer Assistance","Long-Term Home Care"]
AREAS = ["DHA Phase 1–8","DHA Phase 2 Extension","Clifton","PECHS","Bahadurabad","Gulshan-e-Iqbal","Gulistan-e-Johar","North Nazimabad","Nazimabad","Federal B. Area","Malir Cantt","Korangi","Saddar","Garden","KDA Scheme","Askari","Falcon Complex","Creek Vista","Emaar","Other areas in Karachi"]

def checklist(items):
    return '<ul class="checklist">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

SERVICES_OPTS = ["Physiotherapy Home Service","Clinic Physiotherapy","Online Consultation","Qualified Nursing Staff","Professional Nursing Attendant","Rehabilitation Program","Workshop / Training","Clinical Setup Consultation","Free Medical Camp"]
CONDITIONS_OPTS = PHYSIO + ["Elderly / Geriatric Care","Post-Operative Care","Bedridden Patient Care","Other / Not Sure"]

def booking_form():
    svc = "".join(f'<option>{s}</option>' for s in SERVICES_OPTS)
    cond = "".join(f'<option>{s}</option>' for s in CONDITIONS_OPTS)
    areas = "".join(f'<option>{a}</option>' for a in AREAS)
    return f"""<form id="booking-form" class="form-card" aria-label="Book a consultation">
<h3>Book a Consultation</h3>
<p class="form-note">Fill this short form — it opens WhatsApp with your details ready to send to <strong>{PHONE}</strong>. Nothing is stored on this website. This request does not confirm the booking; our team confirms on WhatsApp. For emergencies, please call 1122 or go to the nearest hospital.</p>
<div class="form-grid">
<div class="field"><label for="service">Service needed *</label><select id="service" required><option value="">Select a service</option>{svc}</select></div>
<div class="field"><label for="condition">Condition / problem *</label><select id="condition" required><option value="">Select condition</option>{cond}</select></div>
<div class="field"><label for="patient-name">Patient name *</label><input id="patient-name" required autocomplete="name" placeholder="Full name"></div>
<div class="field"><label for="patient-age">Patient age</label><input id="patient-age" type="number" min="0" max="120" placeholder="e.g. 65"></div>
<div class="field"><label for="phone">Phone / WhatsApp *</label><input id="phone" required type="tel" autocomplete="tel" placeholder="03XX XXXXXXX"></div>
<div class="field"><label for="area">Area in Karachi *</label><select id="area" required><option value="">Select area</option>{areas}</select></div>
<div class="field full"><label>Preferred setting *</label><div class="radio-row">
<label class="radio-pill"><input type="radio" name="setting" value="At Home" checked>🏠 At Home</label>
<label class="radio-pill"><input type="radio" name="setting" value="At Clinic (DHA Phase 2 Extension)">🏥 At Clinic</label>
<label class="radio-pill"><input type="radio" name="setting" value="Online Consultation">💻 Online Consultation</label></div></div>
<div class="field"><label for="gender">Staff gender preference</label><select id="gender"><option>No preference</option><option>Female staff preferred</option><option>Male staff preferred</option></select></div>
<div class="field"><label for="time">Preferred time</label><select id="time"><option>Morning</option><option>Afternoon</option><option>Evening</option><option>Flexible — please suggest</option></select></div>
<div class="field"><label for="date">Preferred date</label><input id="date" type="date"></div>
<div class="field"><label for="notes">Notes (doctor's advice, recent surgery, etc.)</label><input id="notes" placeholder="Anything we should know"></div>
</div>
<p style="margin-top:20px"><button type="submit" class="btn btn-wa" style="width:100%">💬 Continue on WhatsApp — Get Price &amp; Confirm</button></p>
<p class="form-note center">Prefer to talk? Call <a href="tel:+923369900452"><strong>{PHONE}</strong></a></p>
</form>"""

def pillars():
    return f"""<div class="grid3">
<article class="card pillar"><div class="ic">🦵</div><h3>Physiotherapy Home Services</h3>
<p>Expert physiotherapy at your doorstep — assessment, a personalised treatment plan, and guided recovery in the comfort of your home.</p>
{checklist(PHYSIO)}
<a class="btn btn-green" href="/book?service=Physiotherapy%20Home%20Service">Book Home Physio</a></article>
<article class="card pillar"><div class="ic">🩺</div><h3>Qualified Nursing Staff</h3>
<p>Trained, qualified nursing care at home for patients who need clinical support, monitoring and safe recovery after treatment or surgery.</p>
{checklist(NURSING)}
<p><strong>Safe &amp; reliable care</strong> with timely support and compassionate service.</p>
<a class="btn btn-navy" href="/book?service=Qualified%20Nursing%20Staff">Book Nursing Care</a></article>
<article class="card pillar"><div class="ic">🤲</div><h3>Professional Nursing Attendants</h3>
<p>Dependable attendants for daily care, dignity and comfort — so families get support and patients get personalised attention.</p>
{checklist(ATTENDANT)}
<p><strong>Comfort of your home</strong>, with patient, respectful daily assistance.</p>
<a class="btn btn-green" href="/book?service=Professional%20Nursing%20Attendant">Book an Attendant</a></article>
</div>"""

def faq(items):
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in items)

HOME_FAQ = [
 ("Do you provide physiotherapy at home in Karachi?","Yes. Our physiotherapy home services cover patients across Karachi, with our institute based in DHA Phase 2 Extension. Share your area on WhatsApp and we will confirm availability and the price before any visit."),
 ("Can I choose a female physiotherapist or nurse?","Yes — tell us your preference in the booking form (female, male, or no preference) and we will do our best to match the right staff member for the patient."),
 ("How much does it cost?","Prices depend on the service, condition, area and visit plan, so we confirm the exact price on WhatsApp before booking. Tap “Get Price on WhatsApp” and share the patient details — no obligation."),
 ("Do you offer online consultation?","Yes. Choose “Online Consultation” in the booking form and our team will arrange a WhatsApp-based consultation to understand the problem and guide the next step."),
 ("What is the difference between nursing staff and a nursing attendant?","Qualified nursing staff provide clinical care such as post-operative care, patient monitoring and medication management. Nursing attendants support daily living — hygiene, mobility, transfers and long-term home care for bedridden or elderly patients."),
 ("How do I book?","Fill the short booking form on this page or message us directly on WhatsApp at 03369900452. Our team will confirm the service, price, staff and time on WhatsApp."),
]

def home_body():
    chips = "".join(f'<a class="chip" href="/conditions">{c}</a>' for c in PHYSIO)
    areas = "".join(f'<span class="area">{a}</span>' for a in AREAS[:-1])
    return f"""
<section class="hero"><div class="wrap">
<div>
<span class="eyebrow">Expert Care • Professional Service • At Your Doorstep</span>
<h1>Physiotherapy, nursing &amp; rehabilitation — <span class="accent">at your home in Karachi</span></h1>
<p class="lead">Care &amp; Cure Physiotherapy &amp; Rehabilitation Institute brings expert, evidence-based care to your doorstep and to our clinic in DHA Phase 2 Extension. Restoring Movement, Enhancing Lives.</p>
<div class="hero-ctas"><a class="btn btn-wa" href="{wa_link('Assalam-o-Alaikum, I would like to book a consultation with Care & Cure.')}">💬 Book on WhatsApp</a><a class="btn btn-white" href="/book">Book Consultation</a><a class="btn btn-outline" href="tel:+923369900452">📞 {PHONE}</a></div>
<ul class="hero-ticks"><li>Home, clinic &amp; online options</li><li>Female / male staff preference</li><li>Price confirmed on WhatsApp first</li><li>Personalised treatment plans</li></ul>
</div>
<div class="hero-card"><span class="tag">Care Today, Cure Tomorrow</span>
<h3>One institute. Complete care under one roof.</h3>
<p>Physiotherapy, qualified nursing and professional attendants — coordinated for the patient, so the family deals with one trusted team.</p>
<div class="quick-grid">
<div class="quick"><b>🦵 Home Physiotherapy</b><span>Stroke, pain, mobility &amp; recovery</span></div>
<div class="quick"><b>🩺 Nursing Staff</b><span>Post-op, monitoring &amp; elderly care</span></div>
<div class="quick"><b>🤲 Attendants</b><span>Daily care &amp; bedridden support</span></div>
<div class="quick"><b>💻 Online Consultation</b><span>Guidance from anywhere</span></div>
</div>
<p style="margin-top:18px"><a class="btn btn-green" href="/services">Explore All Services →</a></p>
</div>
</div></section>

<section class="trustbar"><div class="wrap">
<div class="trust"><div class="ic">🏠</div><div><b>Comfort of Your Home</b><span>Care at your doorstep across Karachi</span></div></div>
<div class="trust"><div class="ic">🎯</div><div><b>Personalised Treatment</b><span>A plan built around the patient</span></div></div>
<div class="trust"><div class="ic">🛡️</div><div><b>Safe &amp; Reliable Care</b><span>Professional, compassionate service</span></div></div>
<div class="trust"><div class="ic">⏰</div><div><b>Timely Support</b><span>Quick response on WhatsApp</span></div></div>
</div></section>

<section class="section"><div class="wrap">
<div class="center"><span class="eyebrow">Our Services</span><h2>Three pillars of care, one trusted institute</h2>
<p class="lead">Whether the patient needs physiotherapy, clinical nursing, or daily attendant support, Care &amp; Cure coordinates the right care at home, at our DHA clinic, or online.</p></div>
<div style="height:26px"></div>{pillars()}
</div></section>

<section class="section alt"><div class="wrap">
<div class="split"><div>
<span class="eyebrow">Conditions We Treat</span><h2>Point to the problem — we will guide the recovery</h2>
<p class="lead">From stroke rehabilitation and paralysis management to back pain, frozen shoulder and knee arthritis, our physiotherapy focuses on pain relief, strength, balance and confident movement.</p>
<div class="chips">{chips}</div>
<p style="margin-top:22px"><a class="btn btn-navy" href="/conditions">See All Conditions →</a></p>
</div>
<div class="visual"><div class="big" aria-hidden="true">🧍</div>
<div class="body-map">
<a href="/conditions">Neck &amp; Shoulder<span>Back &amp; neck pain · frozen shoulder</span></a>
<a href="/conditions">Back &amp; Sciatica<span>Posture · pain management</span></a>
<a href="/conditions">Knee &amp; Joints<span>Knee pain · arthritis</span></a>
<a href="/conditions">Stroke &amp; Paralysis<span>Neuro rehabilitation</span></a>
<a href="/conditions">Balance &amp; Mobility<span>Geriatric physiotherapy</span></a>
<a href="/conditions">Sports &amp; Surgery<span>Injury · post-surgical rehab</span></a>
</div></div></div>
</div></section>

<section class="section"><div class="wrap">
<div class="center"><span class="eyebrow">How It Works</span><h2>Booked in minutes, confirmed on WhatsApp</h2></div>
<div style="height:24px"></div>
<div class="steps">
<div class="step"><h3>Share the problem</h3><p>Fill the short form or message us on WhatsApp with the service, condition and your area in Karachi.</p></div>
<div class="step"><h3>We confirm the plan</h3><p>Our team confirms the right service, staff preference, time — and the exact price — before any visit.</p></div>
<div class="step"><h3>Care begins</h3><p>Treatment starts at home, at our DHA Phase 2 Extension clinic, or through an online consultation.</p></div>
<div class="step"><h3>Better recovery</h3><p>Personalised attention, guided exercises and follow-up support keep recovery moving in the right direction.</p></div>
</div></div></section>

<section class="section mint"><div class="wrap"><div class="split">
<div><span class="eyebrow">Why Care &amp; Cure</span><h2>Healing Through Care, Excellence Through Rehabilitation</h2>
<p class="lead">We combine home physiotherapy, clinic-based treatment, qualified nursing and attendant care with education, workshops and community camps — accessible, evidence-based care for Karachi families.</p>
{checklist(["Expert Care","Personalized Treatment","Better Recovery","Safe & Reliable Care","Comfort of Your Home","Personalized Attention","Timely Support","Compassionate Service"])}
</div>
<div class="grid2" style="gap:16px">
<div class="card"><div class="ic">🏥</div><h3>Clinic + Home</h3><p>Visit us in DHA Phase 2 Extension, or we come to you anywhere in Karachi.</p></div>
<div class="card"><div class="ic">👩‍⚕️</div><h3>Staff Preference</h3><p>Request female or male staff — your family's comfort matters.</p></div>
<div class="card"><div class="ic">💬</div><h3>WhatsApp-First</h3><p>Price, timing and details confirmed clearly before we visit.</p></div>
<div class="card"><div class="ic">🎓</div><h3>Institute &amp; Training</h3><p>Workshops, certification and clinical setup consultation.</p></div>
</div></div></div></section>

<section class="section alt"><div class="wrap">
<div class="center"><span class="eyebrow">Institute &amp; Community</span><h2>More than treatment — education and community care</h2></div>
<div style="height:24px"></div>
<div class="grid3">
<article class="card"><div class="ic">🎓</div><h3>Workshops &amp; Training</h3><p>Professional workshops, training and certification programs that raise the standard of physiotherapy education and practice.</p><a href="/workshops"><strong>Explore training →</strong></a></article>
<article class="card"><div class="ic">⛺</div><h3>Free Medical Camps</h3><p>Community camps that bring screening, guidance and rehabilitation awareness to people who need it most.</p><a href="/camps"><strong>About our camps →</strong></a></article>
<article class="card"><div class="ic">🏗️</div><h3>Clinical Setup Consultation</h3><p>Guidance for setting up physiotherapy and rehabilitation clinical services the right way, from day one.</p><a href="/camps#setup"><strong>Request consultation →</strong></a></article>
</div></div></section>

<section class="section navy"><div class="wrap center">
<span class="eyebrow">Areas We Serve</span><h2>Home services across Karachi</h2>
<p>Based in DHA Phase 2 Extension and serving patients across Karachi. Share your area on WhatsApp and we will confirm availability.</p>
<div class="areas" style="margin-top:22px">{areas}</div>
</div></section>

<section class="section"><div class="wrap"><div class="split" style="align-items:start">
<div><span class="eyebrow">FAQ</span><h2>Questions families ask us</h2>{faq(HOME_FAQ)}</div>
<div id="book">{booking_form()}</div>
</div></div></section>
{cta_band()}
"""

def about_body():
    return hero_page("About the Institute","Care Today, Cure Tomorrow",
      "Care & Cure Physiotherapy & Rehabilitation Institute provides high-quality rehabilitation and physiotherapy — at home, at our clinic in DHA Phase 2 Extension, Karachi, and through education that lifts the whole profession.","About") + f"""
<section class="section"><div class="wrap"><div class="split">
<div><span class="eyebrow">Who We Are</span><h2>Accessible, evidence-based care for Karachi families</h2>
<p class="lead">We bring together home physiotherapy sessions, clinic-based treatments, qualified nursing staff, professional nursing attendants, educational workshops and certification programs under one roof.</p>
<p>Our belief is simple: recovery is better when care is personal. Every patient receives personalised attention, a clear treatment plan, and compassionate, timely support — in the comfort of home or at our institute.</p>
<p>Alongside patient care, we are committed to excellence in physiotherapy education and practice through professional training, clinical setup consultation and free medical camps for the community.</p>
{checklist(["Expert Care","Personalized Treatment","Better Recovery","Safe & Reliable Care","Compassionate Service"])}
</div>
<div class="visual"><div class="big" aria-hidden="true">🌿</div>
<h3 class="center">Restoring Movement, Enhancing Lives</h3>
<p class="center">Healing Through Care, Excellence Through Rehabilitation — that is the standard behind every visit, every session and every program we run.</p>
<div class="quick-grid">
<div class="quick"><b>🏠 Home Services</b><span>Across Karachi</span></div>
<div class="quick"><b>🏥 DHA Clinic</b><span>Phase 2 Extension</span></div>
<div class="quick"><b>💻 Online</b><span>Consultation option</span></div>
<div class="quick"><b>🎓 Institute</b><span>Training &amp; camps</span></div>
</div></div></div></div></section>
<section class="section alt"><div class="wrap">
<div class="center"><span class="eyebrow">What We Do</span><h2>Complete care, coordinated by one team</h2></div>
<div style="height:24px"></div>{pillars()}
</div></section>
<section class="section mint"><div class="wrap center">
<span class="eyebrow">Our Promise</span><h2>Your Health, Our Priority</h2>
<p class="lead">Expert care, professional service, at your doorstep. Tell us about the patient — we will guide you honestly to the right service and confirm the price on WhatsApp before any visit.</p>
<p><a class="btn btn-green" href="/book">Book a Consultation</a></p>
</div></section>
{cta_band()}"""

def services_body():
    return hero_page("Our Services","Physiotherapy, nursing & attendant care — at home, clinic or online",
      "Three pillars of care, coordinated by one institute in DHA Phase 2 Extension, Karachi. Get the exact price on WhatsApp before you book.","Services") + f"""
<section class="section"><div class="wrap">
<div id="physiotherapy"></div>{pillars()}
</div></section>
<section class="section alt"><div class="wrap"><div class="grid3">
<article class="card"><div class="ic">🔄</div><h3>Rehabilitation Programs</h3><p>Structured rehabilitation programs that rebuild strength, balance, mobility and confidence step by step.</p><a href="/book?service=Rehabilitation%20Program"><strong>Ask about rehab programs →</strong></a></article>
<article class="card"><div class="ic">🎓</div><h3>Workshops &amp; Training</h3><p>Professional workshops, training and certification for physiotherapy education and practice.</p><a href="/workshops"><strong>Explore training →</strong></a></article>
<article class="card"><div class="ic">⛺</div><h3>Camps &amp; Setup Consultation</h3><p>Free medical camps for the community, plus clinical setup consultation for new services.</p><a href="/camps"><strong>See camps &amp; consultation →</strong></a></article>
</div>
<div id="nursing"></div><div id="attendants"></div>
</div></section>
<section class="section"><div class="wrap"><div class="split" style="align-items:start">
<div><span class="eyebrow">Not Sure Which Service?</span><h2>Tell us the problem — we will match the care</h2>
<p class="lead">Clinical needs such as post-operative care, monitoring and medication management belong with qualified nursing staff. Daily living, hygiene and mobility support belong with a professional attendant. Pain, weakness and movement problems belong with physiotherapy — often combined.</p>
{faq([("Can physiotherapy and nursing be combined?","Yes. Many patients recover best with a coordinated plan — for example physiotherapy for mobility plus nursing or attendant support for daily care. Message us and we will suggest the right combination."),
("Is online consultation available?","Yes. Choose Online Consultation in the booking form for guidance before starting home or clinic treatment."),
("How is the price decided?","By service, condition, area and visit plan. We confirm the exact price on WhatsApp before any visit — tap Get Price on WhatsApp.")])}
</div><div>{booking_form()}</div>
</div></div></section>
{cta_band()}"""

CONDITION_CARDS = [
 ("🧠","Stroke Rehabilitation","Guided neuro-rehabilitation to rebuild movement, balance and independence after stroke, at home or in clinic."),
 ("🦽","Paralysis Management","Structured therapy and daily-care support to maintain mobility, prevent stiffness and improve quality of life."),
 ("🔙","Back & Neck Pain","Assessment-led treatment for back and neck pain, posture problems and desk-related strain."),
 ("💪","Shoulder Pain & Frozen Shoulder","Progressive mobility and strengthening to restore comfortable shoulder movement."),
 ("🦵","Knee Pain & Arthritis","Pain management, strengthening and mobility training for knee pain and arthritis."),
 ("🏃","Sports Injuries","Rehabilitation for sports injuries — from pain relief to safe return to activity."),
 ("🩹","Post-Surgical Rehabilitation","Planned recovery after surgery to restore strength, range of motion and confidence."),
 ("⚡","Sciatica","Targeted physiotherapy for sciatic pain, leg symptoms and movement limitation."),
 ("⚖️","Balance & Mobility Training","Balance, gait and mobility training to reduce fall risk and move with confidence."),
 ("👵","Geriatric Physiotherapy","Gentle, personalised physiotherapy for older adults — strength, mobility and independence."),
 ("🧍","Posture Correction","Posture assessment and corrective exercise for work, study and daily life."),
 ("🌿","Pain Management","Evidence-based pain management combining therapy, exercise and education."),
]

def conditions_body():
    cards = "".join(f"""<article class="card"><div class="ic">{ic}</div><h3>{t}</h3><p>{d}</p>
<a href="/book?service=Physiotherapy%20Home%20Service"><strong>Book for this condition →</strong></a></article>""" for ic,t,d in CONDITION_CARDS)
    return hero_page("Conditions","Conditions we treat with physiotherapy & rehabilitation",
      "Home physiotherapy, clinic treatment and online guidance for pain, weakness, balance and recovery — across Karachi.","Conditions") + f"""
<section class="section"><div class="wrap"><div class="grid3">{cards}</div></div></section>
<section class="section mint"><div class="wrap center">
<span class="eyebrow">Not Listed?</span><h2>Describe the problem on WhatsApp</h2>
<p class="lead">If the patient's condition is not listed here, message us anyway. We will honestly tell you whether physiotherapy, nursing, attendant care — or a combination — is the right next step.</p>
<p><a class="btn btn-wa" href="{wa_link('Assalam-o-Alaikum, I want to ask about treatment for a patient. Here is the problem: ')}">💬 Ask on WhatsApp</a></p>
</div></section>
{cta_band()}"""

def workshops_body():
    return hero_page("Workshops & Training","Professional workshops, training & certification",
      "Excellence in physiotherapy education and practice — learning opportunities for students and professionals who want to raise their clinical standard.","Workshops & Training") + f"""
<section class="section"><div class="wrap"><div class="grid3">
<article class="card"><div class="ic">🎓</div><h3>Professional Workshops</h3><p>Focused, practical workshops on rehabilitation and physiotherapy topics for clinicians and students.</p>{checklist(["Hands-on clinical learning","Evidence-based practice","Professional development"])}</article>
<article class="card"><div class="ic">📜</div><h3>Training &amp; Certification</h3><p>Structured training and certification programs that build confident, competent rehabilitation professionals.</p>{checklist(["Structured curriculum","Skills-based training","Certification pathway"])}</article>
<article class="card"><div class="ic">🤝</div><h3>For Institutions</h3><p>Training support and clinical guidance for teams and organisations building rehabilitation services.</p>{checklist(["Team training","Clinical guidance","Setup consultation"])}</article>
</div></div></section>
<section class="section alt"><div class="wrap"><div class="split" style="align-items:start">
<div><span class="eyebrow">Register Interest</span><h2>Ask about upcoming workshops</h2>
<p class="lead">Workshop dates, topics and seats are shared on WhatsApp. Message us with your name, qualification and the training you are interested in.</p>
{faq([("Who can join the workshops?","Physiotherapy students and professionals interested in rehabilitation education and practice. Share your background on WhatsApp and we will guide you to the right program."),
("How do I register?","Message us on WhatsApp at 03369900452 with the workshop or training you want. Our team will share the schedule and registration details.")])}
</div><div>{booking_form()}</div>
</div></div></section>
{cta_band("Learn with Care & Cure","Message us on WhatsApp to hear about upcoming workshops, training and certification programs.")}"""

def camps_body():
    return hero_page("Camps & Consultation","Free medical camps & clinical setup consultation",
      "Community care beyond the clinic — free medical camps for Karachi, and expert consultation for setting up rehabilitation services.","Camps & Consultation") + f"""
<section class="section"><div class="wrap"><div class="grid2">
<article class="card pillar"><div class="ic">⛺</div><h3>Free Medical Camps</h3>
<p>Our free medical camps bring screening, physiotherapy guidance and rehabilitation awareness to the community — because accessible care should reach everyone.</p>
{checklist(["Community screening & guidance","Physiotherapy & rehabilitation advice","Awareness for families & caregivers"])}
<p>To hear about the next camp, or to invite a camp to your community or organisation, message us on WhatsApp.</p>
<a class="btn btn-green" href="{wa_link('Assalam-o-Alaikum, I would like details about your free medical camps.')}">Ask About Camps</a></article>
<article class="card pillar" id="setup"><div class="ic">🏗️</div><h3>Clinical Setup Consultation</h3>
<p>Planning a physiotherapy or rehabilitation service? Get practical consultation on setting up clinical services the right way — patient flow, services, staffing and standards.</p>
{checklist(["Service & program planning","Staffing & role guidance","Quality & patient-care standards"])}
<p>Share your plan on WhatsApp and our team will arrange a consultation.</p>
<a class="btn btn-navy" href="{wa_link('Assalam-o-Alaikum, I would like a clinical setup consultation.')}">Request Consultation</a></article>
</div></div></section>
<section class="section mint"><div class="wrap center">
<span class="eyebrow">Community First</span><h2>Care that reaches beyond our walls</h2>
<p class="lead">From free camps to professional training, Care &amp; Cure is building rehabilitation care that Karachi can rely on — at home, in clinic, and in the community.</p>
<p><a class="btn btn-wa" href="{wa_link('Assalam-o-Alaikum, I would like to discuss a camp / setup consultation.')}">💬 Talk to Us on WhatsApp</a></p>
</div></section>
{cta_band()}"""

def careers_body():
    roles = [
      ("🦵","Physiotherapist","Join our physiotherapy team delivering home and clinic-based rehabilitation across Karachi.",
       ["Home & clinic physiotherapy","Stroke, pain, mobility & post-surgical rehab","Personalised treatment plans"],
       "Assalam-o-Alaikum, I would like to apply for the Physiotherapist position at Care & Cure. My name is ___, qualification ___, experience ___, area in Karachi ___."),
      ("🩺","Nursing Staff","Qualified nursing staff (male / female) for home nursing care in Karachi.",
       ["BSN required","Minimum 1 year experience","Karachi only","Male / female both can apply"],
       "Assalam-o-Alaikum, I would like to apply for the Nursing Staff position at Care & Cure. My name is ___, I have a BSN, experience ___, area in Karachi ___."),
      ("🤲","Nursing Attendant","Professional nursing attendants (male / female) for daily patient care at home in Karachi.",
       ["Minimum 1 year experience","Karachi only","Male / female both can apply","Bedridden, elderly & daily-living care"],
       "Assalam-o-Alaikum, I would like to apply for the Nursing Attendant position at Care & Cure. My name is ___, experience ___, area in Karachi ___."),
    ]
    cards = "".join(f"""<article class="card pillar"><div class="ic">{ic}</div><h3>{t}</h3><p>{d}</p>{checklist(req)}
<a class="btn btn-wa" href="{wa_link(msg)}">💬 Apply on WhatsApp</a></article>""" for ic,t,d,req,msg in roles)
    return hero_page("Careers","We're hiring — join the Care & Cure team",
      "Physiotherapist, Nursing Staff (BSN) and Nursing Attendant roles in Karachi. Apply in one WhatsApp message.","Careers") + f"""
<section class="section"><div class="wrap">
<div class="center"><span class="eyebrow">Open Roles</span><h2>Grow your career with an institute that cares</h2>
<p class="lead">Work with a team that values expert care, compassionate service and professional growth — with training and workshop opportunities along the way.</p></div>
<div style="height:24px"></div><div class="grid3">{cards}</div>
</div></section>
<section class="section alt"><div class="wrap"><div class="split">
<div><span class="eyebrow">How to Apply</span><h2>Apply on WhatsApp in one message</h2>
{checklist(["Tap Apply on WhatsApp for your role","Share your name, qualification and experience","Tell us your area in Karachi","Our team will reply with the next steps"])}
</div>
<div class="visual"><div class="big" aria-hidden="true">🌱</div><h3 class="center">Care Today, Cure Tomorrow</h3>
<p class="center">If you believe in healing through care and excellence through rehabilitation, we would like to hear from you.</p>
<p class="center"><a class="btn btn-green" href="{wa_link('Assalam-o-Alaikum, I would like to apply for a job at Care & Cure.')}">💬 Apply Now — {PHONE}</a></p></div>
</div></div></section>
{cta_band("Questions about a role?","Message us on WhatsApp and our team will guide you about the role, requirements and next steps.")}"""

def book_body():
    return hero_page("Book Consultation","Book your consultation — home, clinic or online",
      "Fill the short form and it opens WhatsApp with your details ready. We confirm the service, staff, time and exact price on WhatsApp before any visit.","Book Consultation") + f"""
<section class="section"><div class="wrap"><div class="split" style="align-items:start">
<div>{booking_form()}</div>
<div>
<span class="eyebrow">Before You Book</span><h2>What happens next?</h2>
<div class="steps" style="grid-template-columns:1fr">
<div class="step"><h3>We reply on WhatsApp</h3><p>Our team reviews the service, condition and area, and confirms availability.</p></div>
<div class="step"><h3>Price confirmed first</h3><p>You receive the exact price and staff details before confirming — no surprises.</p></div>
<div class="step"><h3>Care begins</h3><p>At home across Karachi, at our DHA Phase 2 Extension clinic, or online.</p></div>
</div>
<p style="margin-top:18px"><strong>Prefer to call?</strong> <a href="tel:+923369900452">{PHONE}</a><br>
<strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div></div></div></section>"""

def contact_body():
    areas = "".join(f'<span class="area">{a}</span>' for a in AREAS[:-1])
    return hero_page("Contact","Talk to Care & Cure today",
      "Call, WhatsApp or email us — or book a consultation and we will confirm everything on WhatsApp.","Contact") + f"""
<section class="section"><div class="wrap"><div class="grid3">
<article class="card"><div class="ic">📞</div><h3>Call Us</h3><p><a href="tel:+923369900452"><strong>{PHONE}</strong></a></p><p>For booking, prices and service guidance.</p></article>
<article class="card"><div class="ic">💬</div><h3>WhatsApp</h3><p><a href="{WA}"><strong>{PHONE}</strong></a></p><p>Fastest way to book and get the exact price.</p></article>
<article class="card"><div class="ic">✉️</div><h3>Email</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p><p>For training, camps and setup consultation enquiries.</p></article>
</div>
<div style="height:22px"></div>
<div class="card"><h3>📍 Location</h3><p><strong>Care &amp; Cure Physiotherapy &amp; Rehabilitation Institute</strong><br>DHA Phase 2 Extension, Karachi — serving patients across Karachi with home services at your doorstep.</p>
<p><a class="btn btn-navy" href="https://www.google.com/maps/search/?api=1&query=DHA+Phase+2+Extension+Karachi" target="_blank" rel="noopener">Open DHA Phase 2 Extension in Maps →</a></p></div>
</div></section>
<section class="section navy"><div class="wrap center">
<span class="eyebrow">Areas We Serve</span><h2>Home services across Karachi</h2>
<div class="areas" style="margin-top:20px">{areas}</div>
</div></section>
<section class="section"><div class="wrap"><div class="split" style="align-items:start">
<div><span class="eyebrow">Book</span><h2>Or book right here</h2><p class="lead">The form opens WhatsApp with your details ready to send — we confirm price and timing before any visit.</p></div>
<div>{booking_form()}</div>
</div></div></section>"""

PAGES = [
 ("index","Care & Cure Physiotherapy Karachi | Home Physio, Nursing & Attendants — DHA",
  "Care & Cure Physiotherapy & Rehabilitation Institute, DHA Phase 2 Extension Karachi. Home physiotherapy, qualified nursing staff & attendants across Karachi. Book on WhatsApp 03369900452.",
  home_body, "/"),
 ("about","About Us | Care & Cure Physiotherapy & Rehabilitation Institute Karachi",
  "About Care & Cure — high-quality, evidence-based physiotherapy, nursing, rehabilitation, workshops and free medical camps in DHA Phase 2 Extension, Karachi.",
  about_body, "/about"),
 ("services","Services | Home Physiotherapy, Nursing Staff & Attendants in Karachi",
  "Physiotherapy home services, qualified nursing staff and professional nursing attendants in Karachi. Get price on WhatsApp 03369900452.",
  services_body, "/services"),
 ("conditions","Conditions We Treat | Stroke, Back Pain, Frozen Shoulder, Knee & More",
  "Physiotherapy in Karachi for stroke rehabilitation, paralysis, back & neck pain, frozen shoulder, knee arthritis, sciatica, sports injuries and geriatric care.",
  conditions_body, "/conditions"),
 ("workshops","Workshops, Training & Certification | Care & Cure Institute Karachi",
  "Professional physiotherapy workshops, training and certification programs at Care & Cure Physiotherapy & Rehabilitation Institute, Karachi.",
  workshops_body, "/workshops"),
 ("camps","Free Medical Camps & Clinical Setup Consultation | Care & Cure Karachi",
  "Free medical camps and clinical setup consultation by Care & Cure Physiotherapy & Rehabilitation Institute, DHA Phase 2 Extension, Karachi.",
  camps_body, "/camps"),
 ("careers","Careers — Hiring Physiotherapist, Nursing Staff (BSN) & Attendants, Karachi",
  "Care & Cure is hiring: Physiotherapist, Nursing Staff (BSN, 1yr, Karachi) and Nursing Attendant (1yr, Karachi). Apply on WhatsApp 03369900452.",
  careers_body, "/careers"),
 ("book","Book Consultation | Home, Clinic or Online — Care & Cure Karachi",
  "Book a physiotherapy, nursing or attendant consultation in Karachi. Home, DHA clinic or online. Price confirmed on WhatsApp 03369900452.",
  book_body, "/book"),
 ("contact","Contact | Care & Cure Physiotherapy, DHA Phase 2 Extension Karachi",
  "Contact Care & Cure Physiotherapy & Rehabilitation Institute, DHA Phase 2 Extension Karachi. Call/WhatsApp 03369900452.",
  contact_body, "/contact"),
]

def main():
    for slug, title, desc, fn, active in PAGES:
        out = os.path.join(ROOT, slug + ".html")
        with open(out, "w", encoding="utf-8") as f:
            f.write(page(slug, title, desc, fn(), active))
        print("wrote", slug + ".html")
    base = "https://care-and-cure-physiotherapy-cursor.vercel.app"
    urls = "".join(f"<url><loc>{base}{'' if s=='index' else '/'+s}</loc></url>\n" for s, *_ in PAGES)
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n")
    print("done")


# ================= PREMIUM REDESIGN LAYER =================
# Overrides templates below; all content/facts above are preserved.
def px(pid, w=1200):
    return f"https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&w={w}"
IMG = {
 "hero":(20860618,"Two physiotherapists providing treatment at a modern rehabilitation clinic"),
 "physio":(20860584,"Physiotherapist helping a patient with leg exercises in a clinic"),
 "nursing":(6129236,"Healthcare professional assisting a patient in bed"),
 "attendant":(7551667,"Caregiver supporting an elderly patient at home"),
 "knee":(20860595,"Physiotherapist assisting a patient with knee pain treatment"),
 "neck":(20860599,"Physiotherapist treating neck pain in a clinic"),
 "why":(20860588,"Physiotherapist helping a patient exercise during rehabilitation"),
 "consult":(6129446,"Doctor consulting with a patient in a medical office"),
 "hands":(17408384,"A younger hand gently holding an elderly person's hand"),
 "desk":(7578798,"Healthcare professional consulting across a desk"),
 "about":(20860610,"Physiotherapist assisting a patient in a rehabilitation session"),
 "about2":(20860625,"Physiotherapist and patient stretching a leg together"),
 "services":(20860588,"Physiotherapist helping a patient with leg exercises indoors"),
 "conditions":(5793918,"Physiotherapist guiding a woman through therapeutic exercises"),
 "aged":(5790824,"Elderly care and support at home"),
 "leg":(20860579,"Physiotherapist working with a patient on a treatment table"),
 "back":(20860586,"Physiotherapist assisting a patient with back pain"),
}
def img(key, cls="", w=1200, eager=False, sizes="(max-width: 900px) 100vw, 50vw"):
    pid, alt = IMG[key]
    srcset = f"{px(pid,600)} 600w, {px(pid,900)} 900w, {px(pid,1400)} 1400w"
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img class="{cls}" src="{px(pid,w)}" srcset="{srcset}" sizes="{sizes}" '
            f'alt="{html.escape(alt)}" {load} decoding="async">')
_PATHS = {
 "home":'<path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V21h14V9.5"/><path d="M9.5 21v-6h5v6"/>',
 "shield":'<path d="M12 3l7 3v5c0 4.5-3 8.2-7 10-4-1.8-7-5.5-7-10V6z"/><path d="m9 12 2 2 4-4"/>',
 "heart":'<path d="M12 20.5S4 15.5 4 9.8A4.6 4.6 0 0 1 12 6a4.6 4.6 0 0 1 8 3.8c0 5.7-8 10.7-8 10.7z"/>',
 "clock":'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
 "phone":'<path d="M5 4h4l2 5-2.5 1.5a12 12 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
 "mail":'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 "pin":'<path d="M12 21s-7-5.6-7-11a7 7 0 0 1 14 0c0 5.4-7 11-7 11z"/><circle cx="12" cy="10" r="2.6"/>',
 "check":'<path d="m4.5 12.5 5 5 10-11"/>',
 "activity":'<path d="M3 12h4l2.5-6 4 12L16 12h5"/>',
 "steth":'<path d="M6 3v5a4 4 0 0 0 8 0V3"/><path d="M6 3H4.5M14 3h1.5"/><path d="M10 12v3a5 5 0 0 0 10 0v-1"/><circle cx="20" cy="11" r="2"/>',
 "hands":'<path d="M7 11.5V6a1.8 1.8 0 0 1 3.6 0v4"/><path d="M10.6 10V4.8a1.8 1.8 0 0 1 3.6 0V10"/><path d="M14.2 10V6a1.8 1.8 0 0 1 3.6 0v6.5c0 4.5-3 8.5-7.3 8.5S4.5 17.8 3.6 14l-1-3.8A1.8 1.8 0 0 1 6 9l1 2.5"/>',
 "grad":'<path d="M2.5 9.5 12 5l9.5 4.5L12 14z"/><path d="M6.5 11.5V16c0 1.7 2.5 3 5.5 3s5.5-1.3 5.5-3v-4.5"/><path d="M21.5 9.5V15"/>',
 "flag":'<path d="M5 21V4"/><path d="M5 4h12l-2.5 4L17 12H5"/>',
 "building":'<rect x="5" y="3" width="14" height="18" rx="1"/><path d="M12 7v6M9 10h6"/><path d="M9.5 21v-3h5v3"/>',
 "users":'<circle cx="9" cy="8" r="3.5"/><path d="M3 20c0-3.3 2.7-5.5 6-5.5s6 2.2 6 5.5"/><path d="M16 5.2a3.5 3.5 0 0 1 0 5.9M18.5 14.9c1.7.8 2.8 2.4 2.8 4.6"/>',
 "calendar":'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 "video":'<rect x="3" y="6" width="13" height="12" rx="2"/><path d="m16 10.5 5-3v9l-5-3"/>',
 "leaf":'<path d="M5 19C5 10 11 4.5 20 4c.5 9-5 15-14 15"/><path d="M5 19c0-5 3-9.5 8-12"/>',
 "brain":'<path d="M9 4a3 3 0 0 0-3 3 3.5 3.5 0 0 0-1 6.8A3.5 3.5 0 0 0 8.5 20H10V5.5A3 3 0 0 0 9 4z"/><path d="M15 4a3 3 0 0 1 3 3 3.5 3.5 0 0 1 1 6.8A3.5 3.5 0 0 1 15.5 20H14V5.5A3 3 0 0 1 15 4z"/>',
 "zap":'<path d="M13 2 4.5 13.5H11L9.5 22 19 9.5h-6.5z"/>',
 "scale":'<path d="M12 3v18M5 21h14"/><path d="M12 6H6m6 0h6"/><path d="M6 6 3.5 12a3.6 3.6 0 0 0 5 0zM18 6l-2.5 6a3.6 3.6 0 0 0 5 0z"/>',
 "run":'<circle cx="14.5" cy="4.5" r="1.8"/><path d="M12.5 8 9 11l2 3-1 6M9 11l-3.5 1.5M11 14l3.5 2 1 4.5M12.5 8l3 2 3 .5"/>',
 "bandage":'<rect x="3" y="8.5" width="18" height="7" rx="3.5" transform="rotate(-30 12 12)"/><path d="M10 10.5v3M8.5 12h3"/>',
 "wheel":'<circle cx="13" cy="5" r="2"/><path d="M13 8v5h5l2.5 5"/><path d="M15.5 15.5a5.5 5.5 0 1 1-6.8-6.3"/>',
 "target":'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/>',
 "refresh":'<path d="M20 12a8 8 0 1 1-2.3-5.6"/><path d="M20 3v4.5h-4.5"/>',
 "award":'<circle cx="12" cy="9" r="5.5"/><path d="m8.8 13.5-2 7.5 5.2-3 5.2 3-2-7.5"/>',
 "chat":'<path d="M21 12a8 8 0 0 1-8 8H4l2.2-3.1A8 8 0 1 1 21 12z"/><path d="M8.5 11h.01M12 11h.01M15.5 11h.01" stroke-width="2.6"/>',
 "arrow":'<path d="M4 12h15M13.5 5.5 20 12l-6.5 6.5"/>',
 "menu":'<path d="M4 7h16M4 12h16M4 17h16"/>',
}
def icon(name, cls="ic-svg"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{_PATHS[name]}</svg>')

def page(slug, title, desc, body, active=""):
    nav = "".join(f'<li><a href="{u}"{" class=\"active\"" if u==active else ""}>{n}</a></li>' for n,u in NAV)
    canonical = "https://care-and-cure-physiotherapy-cursor.vercel.app" + ("" if slug=="index" else "/"+slug)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Care &amp; Cure Physiotherapy &amp; Rehabilitation Institute">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{px(IMG['hero'][0],1200)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b2240">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://images.pexels.com">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600;9..144,700&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/styles.css">
{SCHEMA}
</head>
<body>
<div class="topbar"><div class="wrap">
<span class="tb-item">{icon("pin","ic-sm")} DHA Phase 2 Extension, Karachi — home services across Karachi</span>
<span class="tb-item tb-right">{icon("phone","ic-sm")} <a href="tel:+923369900452">{PHONE}</a> <span class="tb-dot">·</span> {icon("mail","ic-sm")} <a href="mailto:{EMAIL}">{EMAIL}</a></span>
</div></div>
<header class="site"><div class="wrap header-in">
<a class="logo" href="/" aria-label="Care and Cure home">{LOGO_SVG}<span><span class="logo-name">Care <span>&amp; Cure</span></span><span class="logo-sub">Physiotherapy &amp; Rehabilitation Institute</span></span></a>
<button class="menu-btn" aria-expanded="false" aria-label="Open menu">{icon("menu")} Menu</button>
<nav class="main" aria-label="Main navigation"><ul>{nav}</ul></nav>
<div class="header-cta"><a class="btn btn-ghost" href="tel:+923369900452">{icon("phone","ic-sm")} {PHONE}</a><a class="btn btn-green" href="/book">Book Consultation</a></div>
</div></header>
<main>
{body}
</main>
<footer class="site"><div class="wrap">
<div class="footer-grid">
<div class="footer-brand"><a class="logo logo-light" href="/">{LOGO_SVG}<span><span class="logo-name">Care <span>&amp; Cure</span></span><span class="logo-sub">Physiotherapy &amp; Rehabilitation Institute</span></span></a>
<p>High-quality, accessible, evidence-based rehabilitation at our DHA clinic and at your home across Karachi.</p>
<p class="footer-slogan">Care Today, Cure Tomorrow.</p></div>
<div><h3>Services</h3><ul>
<li><a href="/services#physiotherapy">Physiotherapy Home Services</a></li>
<li><a href="/services#nursing">Qualified Nursing Staff</a></li>
<li><a href="/services#attendants">Nursing Attendants</a></li>
<li><a href="/conditions">Conditions We Treat</a></li>
<li><a href="/book">Book Consultation</a></li></ul></div>
<div><h3>Institute</h3><ul>
<li><a href="/about">About Us</a></li>
<li><a href="/workshops">Workshops &amp; Training</a></li>
<li><a href="/camps">Free Medical Camps</a></li>
<li><a href="/camps#setup">Clinical Setup Consultation</a></li>
<li><a href="/careers">Careers — We're Hiring</a></li></ul></div>
<div><h3>Contact</h3><ul class="footer-contact">
<li>{icon("pin","ic-sm")} DHA Phase 2 Extension, Karachi</li>
<li>{icon("phone","ic-sm")} <a href="tel:+923369900452">{PHONE}</a></li>
<li>{icon("chat","ic-sm")} <a href="{WA}">WhatsApp {PHONE}</a></li>
<li>{icon("mail","ic-sm")} <a href="mailto:{EMAIL}">{EMAIL}</a></li></ul>
<p><a class="btn btn-wa" href="{wa_link('Assalam-o-Alaikum, I would like to ask about Care & Cure services.')}">{WA_SVG} Chat on WhatsApp</a></p></div>
</div>
<div class="footer-bottom"><span>© <span id="year">2026</span> Care &amp; Cure Physiotherapy &amp; Rehabilitation Institute. All rights reserved.</span><span>Healing Through Care, Excellence Through Rehabilitation</span></div>
</div></footer>
<a class="wa-float" href="{wa_link('Assalam-o-Alaikum, I would like to book a consultation with Care & Cure.')}" target="_blank" rel="noopener" aria-label="Chat with Care and Cure on WhatsApp">{WA_SVG}</a>
<div class="mobile-bar"><a href="tel:+923369900452">{icon("phone","ic-sm")} Call</a><a href="{WA}" target="_blank" rel="noopener">{icon("chat","ic-sm")} WhatsApp</a><a href="/book">Book Now</a></div>
<script src="/assets/app.js" defer></script>
</body>
</html>
"""

def hero_page(eyebrow, h1, lead, crumb, img_key="about"):
    return f"""<section class="page-hero"><div class="wrap page-hero-in">
<div class="reveal">
<div class="crumbs"><a href="/">Home</a> <span>/</span> {crumb}</div>
<span class="eyebrow">{eyebrow}</span><h1>{h1}</h1><p class="lead">{lead}</p>
<div class="hero-ctas"><a class="btn btn-wa" href="{wa_link('Assalam-o-Alaikum, I would like to book a consultation with Care & Cure.')}">{WA_SVG} Book on WhatsApp</a><a class="btn btn-navy" href="/book">Book Consultation</a></div>
</div>
<div class="page-hero-media reveal">{img(img_key, w=1000, eager=True)}<div class="media-badge">{icon("pin","ic-sm")} DHA Phase 2 Extension, Karachi</div></div>
</div></section>"""

def cta_band(title="Your Health, Our Priority", text="Tell us about the patient and the problem — we will guide you to the right service and confirm the price on WhatsApp before any visit."):
    return f"""<section class="section cta-section"><div class="wrap"><div class="cta-band reveal">
<div><span class="eyebrow eyebrow-light">Care &amp; Cure</span><h2>{title}</h2><p>{text}</p></div>
<div class="cta-actions"><a class="btn btn-white" href="/book">Book Consultation</a><a class="btn btn-outline-light" href="{wa_link('Assalam-o-Alaikum, please share the price and details for your services.')}">Get Price on WhatsApp</a></div>
</div></div></section>"""

def checklist(items):
    return '<ul class="checklist">' + "".join(f"<li>{icon('check','ic-sm')}<span>{i}</span></li>" for i in items) + "</ul>"

def booking_form():
    svc = "".join(f'<option>{s}</option>' for s in SERVICES_OPTS)
    cond = "".join(f'<option>{s}</option>' for s in CONDITIONS_OPTS)
    areas = "".join(f'<option>{a}</option>' for a in AREAS)
    return f"""<form id="booking-form" class="form-card reveal" aria-label="Book a consultation">
<div class="form-head"><span class="form-badge">{icon("calendar")}</span><div><h3>Book a Consultation</h3><p>Home, clinic or online — price confirmed on WhatsApp first.</p></div></div>
<p class="form-note">Fill this short form — it opens WhatsApp with your details ready to send to <strong>{PHONE}</strong>. Nothing is stored on this website. This request does not confirm the booking; our team confirms on WhatsApp. For emergencies, please call 1122 or go to the nearest hospital.</p>
<div class="form-grid">
<div class="field"><label for="service">Service needed *</label><select id="service" required><option value="">Select a service</option>{svc}</select></div>
<div class="field"><label for="condition">Condition / problem *</label><select id="condition" required><option value="">Select condition</option>{cond}</select></div>
<div class="field"><label for="patient-name">Patient name *</label><input id="patient-name" required autocomplete="name" placeholder="Full name"></div>
<div class="field"><label for="patient-age">Patient age</label><input id="patient-age" type="number" min="0" max="120" placeholder="e.g. 65"></div>
<div class="field"><label for="phone">Phone / WhatsApp *</label><input id="phone" required type="tel" autocomplete="tel" placeholder="03XX XXXXXXX"></div>
<div class="field"><label for="area">Area in Karachi *</label><select id="area" required><option value="">Select area</option>{areas}</select></div>
<div class="field full"><label>Preferred setting *</label><div class="radio-row">
<label class="radio-pill"><input type="radio" name="setting" value="At Home" checked>{icon("home","ic-sm")} At Home</label>
<label class="radio-pill"><input type="radio" name="setting" value="At Clinic (DHA Phase 2 Extension)">{icon("building","ic-sm")} At Clinic</label>
<label class="radio-pill"><input type="radio" name="setting" value="Online Consultation">{icon("video","ic-sm")} Online Consultation</label></div></div>
<div class="field"><label for="gender">Staff gender preference</label><select id="gender"><option>No preference</option><option>Female staff preferred</option><option>Male staff preferred</option></select></div>
<div class="field"><label for="time">Preferred time</label><select id="time"><option>Morning</option><option>Afternoon</option><option>Evening</option><option>Flexible — please suggest</option></select></div>
<div class="field"><label for="date">Preferred date</label><input id="date" type="date"></div>
<div class="field"><label for="notes">Notes (doctor's advice, recent surgery, etc.)</label><input id="notes" placeholder="Anything we should know"></div>
</div>
<button type="submit" class="btn btn-wa btn-submit">{WA_SVG} Continue on WhatsApp — Get Price &amp; Confirm</button>
<p class="form-note center">Prefer to talk? Call <a href="tel:+923369900452"><strong>{PHONE}</strong></a></p>
</form>"""

def pillar_card(img_key, ic, chip, title, desc, items, extra, href, btn, btn_cls="btn-green"):
    return f"""<article class="card pillar reveal">
<div class="card-media">{img(img_key, w=900, sizes="(max-width: 900px) 100vw, 33vw")}<span class="card-chip">{icon(ic,"ic-sm")} {chip}</span></div>
<div class="card-body"><h3>{title}</h3><p>{desc}</p>{checklist(items)}{extra}
<a class="btn {btn_cls}" href="{href}">{btn} {icon("arrow","ic-sm")}</a></div></article>"""

def pillars():
    return '<div class="grid3">' + \
      pillar_card("physio","activity","Home Physiotherapy","Physiotherapy Home Services",
        "Expert physiotherapy at your doorstep — assessment, a personalised treatment plan, and guided recovery in the comfort of your home.",
        PHYSIO, "", "/book?service=Physiotherapy%20Home%20Service", "Book Home Physio") + \
      pillar_card("nursing","steth","Qualified Nursing","Qualified Nursing Staff",
        "Trained, qualified nursing care at home for patients who need clinical support, monitoring and safe recovery after treatment or surgery.",
        NURSING, "<p class=\"card-note\"><strong>Safe &amp; reliable care</strong> with timely support and compassionate service.</p>",
        "/book?service=Qualified%20Nursing%20Staff", "Book Nursing Care", "btn-navy") + \
      pillar_card("attendant","hands","Daily Care","Professional Nursing Attendants",
        "Dependable attendants for daily care, dignity and comfort — so families get support and patients get personalised attention.",
        ATTENDANT, "<p class=\"card-note\"><strong>Comfort of your home</strong>, with patient, respectful daily assistance.</p>",
        "/book?service=Professional%20Nursing%20Attendant", "Book an Attendant") + "</div>"

def faq(items):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in items) + "</div>"

def photo_card(img_key, ic, title, desc, href, link_text):
    return f"""<article class="card photo-card reveal">
<div class="card-media">{img(img_key, w=900, sizes="(max-width: 900px) 100vw, 33vw")}</div>
<div class="card-body"><span class="icon-badge">{icon(ic)}</span><h3>{title}</h3><p>{desc}</p>
<a class="text-link" href="{href}">{link_text} {icon("arrow","ic-sm")}</a></div></article>"""

def icon_card(ic, title, desc, href=None, link_text=None):
    link = f'<a class="text-link" href="{href}">{link_text} {icon("arrow","ic-sm")}</a>' if href else ""
    return f"""<article class="card icon-card reveal"><span class="icon-badge">{icon(ic)}</span><h3>{title}</h3><p>{desc}</p>{link}</article>"""

def home_body():
    chips = "".join(f'<a class="chip" href="/conditions">{c}</a>' for c in PHYSIO)
    areas = "".join(f'<span class="area">{a}</span>' for a in AREAS[:-1])
    ticks = "".join(f"<li>{icon('check','ic-sm')}<span>{t}</span></li>" for t in
        ["Home, clinic & online options","Female / male staff preference","Price confirmed on WhatsApp first","Personalised treatment plans"])
    trust = "".join(f'<div class="trust reveal"><span class="icon-badge">{icon(ic)}</span><div><b>{t}</b><span>{s}</span></div></div>' for ic,t,s in [
        ("home","Comfort of Your Home","Care at your doorstep across Karachi"),
        ("target","Personalised Treatment","A plan built around the patient"),
        ("shield","Safe & Reliable Care","Professional, compassionate service"),
        ("clock","Timely Support","Quick response on WhatsApp")])
    steps = "".join(f'<div class="step reveal"><span class="step-num">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in enumerate([
        ("Share the problem","Fill the short form or message us on WhatsApp with the service, condition and your area in Karachi."),
        ("We confirm the plan","Our team confirms the right service, staff preference, time — and the exact price — before any visit."),
        ("Care begins","Treatment starts at home, at our DHA Phase 2 Extension clinic, or through an online consultation."),
        ("Better recovery","Personalised attention, guided exercises and follow-up support keep recovery moving in the right direction.")]))
    return f"""
<section class="hero"><div class="wrap hero-in">
<div class="hero-copy reveal">
<span class="eyebrow eyebrow-pill">{icon("leaf","ic-sm")} Expert Care · Professional Service · At Your Doorstep</span>
<h1>Physiotherapy, nursing &amp; rehabilitation — <em>at your home in Karachi</em></h1>
<p class="lead">Care &amp; Cure Physiotherapy &amp; Rehabilitation Institute brings expert, evidence-based care to your doorstep and to our clinic in DHA Phase 2 Extension. Restoring Movement, Enhancing Lives.</p>
<div class="hero-ctas"><a class="btn btn-wa" href="{wa_link('Assalam-o-Alaikum, I would like to book a consultation with Care & Cure.')}">{WA_SVG} Book on WhatsApp</a><a class="btn btn-navy" href="/book">Book Consultation</a></div>
<ul class="hero-ticks">{ticks}</ul>
</div>
<div class="hero-media reveal">
<div class="hero-photo">{img("hero", w=1400, eager=True, sizes="(max-width: 900px) 100vw, 48vw")}</div>
<div class="float-card float-top">{icon("pin")}<div><b>DHA Phase 2 Extension</b><span>Clinic + home visits across Karachi</span></div></div>
<div class="float-card float-bottom"><span class="float-ic">{icon("heart")}</span><div><b>Care Today, Cure Tomorrow</b><span>Home · Clinic · Online consultation</span></div></div>
</div>
</div></section>

<section class="trustbar"><div class="wrap trust-in">{trust}</div></section>

<section class="section"><div class="wrap">
<div class="section-head reveal"><span class="eyebrow">Our Services</span><h2>Three pillars of care, one trusted institute</h2>
<p class="lead">Whether the patient needs physiotherapy, clinical nursing, or daily attendant support, Care &amp; Cure coordinates the right care at home, at our DHA clinic, or online.</p></div>
{pillars()}
</div></section>

<section class="section alt"><div class="wrap">
<div class="split split-wide">
<div class="reveal">
<span class="eyebrow">Conditions We Treat</span><h2>Point to the problem — we will guide the recovery</h2>
<p class="lead">From stroke rehabilitation and paralysis management to back pain, frozen shoulder and knee arthritis, our physiotherapy focuses on pain relief, strength, balance and confident movement.</p>
<div class="chips">{chips}</div>
<p class="mt"><a class="btn btn-navy" href="/conditions">See All Conditions {icon("arrow","ic-sm")}</a></p>
</div>
<div class="collage reveal">
<div class="collage-main">{img("knee", w=1000)}</div>
<div class="collage-sub">{img("neck", w=700)}</div>
<div class="collage-badge">{icon("activity")}<span>Evidence-based<br>rehabilitation</span></div>
</div>
</div></div></section>

<section class="section"><div class="wrap">
<div class="section-head reveal"><span class="eyebrow">How It Works</span><h2>Booked in minutes, confirmed on WhatsApp</h2></div>
<div class="steps">{steps}</div>
</div></section>

<section class="section mint"><div class="wrap"><div class="split split-wide">
<div class="split-media reveal">{img("why", w=1100)}<div class="media-badge">{icon("shield","ic-sm")} Safe &amp; reliable care</div></div>
<div class="reveal"><span class="eyebrow">Why Care &amp; Cure</span><h2>Healing Through Care, Excellence Through Rehabilitation</h2>
<p class="lead">We combine home physiotherapy, clinic-based treatment, qualified nursing and attendant care with education, workshops and community camps — accessible, evidence-based care for Karachi families.</p>
{checklist(["Expert Care","Personalized Treatment","Better Recovery","Safe & Reliable Care","Comfort of Your Home","Personalized Attention","Timely Support","Compassionate Service"])}
<div class="mini-grid">
<div class="mini">{icon("building")}<div><b>Clinic + Home</b><span>DHA Phase 2 Extension, or we come to you</span></div></div>
<div class="mini">{icon("users")}<div><b>Staff Preference</b><span>Request female or male staff</span></div></div>
<div class="mini">{icon("chat")}<div><b>WhatsApp-First</b><span>Price &amp; timing confirmed before we visit</span></div></div>
<div class="mini">{icon("grad")}<div><b>Institute &amp; Training</b><span>Workshops, certification &amp; consultation</span></div></div>
</div></div>
</div></div></section>

<section class="section"><div class="wrap">
<div class="section-head reveal"><span class="eyebrow">Institute &amp; Community</span><h2>More than treatment — education and community care</h2></div>
<div class="grid3">
{photo_card("consult","grad","Workshops & Training","Professional workshops, training and certification programs that raise the standard of physiotherapy education and practice.","/workshops","Explore training")}
{photo_card("hands","flag","Free Medical Camps","Community camps that bring screening, guidance and rehabilitation awareness to people who need it most.","/camps","About our camps")}
{photo_card("desk","building","Clinical Setup Consultation","Guidance for setting up physiotherapy and rehabilitation clinical services the right way, from day one.","/camps#setup","Request consultation")}
</div></div></section>

<section class="section areas-section"><div class="wrap"><div class="areas-panel reveal">
<span class="eyebrow eyebrow-light">Areas We Serve</span><h2>Home services across Karachi</h2>
<p>Based in DHA Phase 2 Extension and serving patients across Karachi. Share your area on WhatsApp and we will confirm availability.</p>
<div class="areas">{areas}</div>
</div></div></section>

<section class="section"><div class="wrap"><div class="split split-form">
<div class="reveal"><span class="eyebrow">FAQ</span><h2>Questions families ask us</h2>{faq(HOME_FAQ)}</div>
<div id="book">{booking_form()}</div>
</div></div></section>
{cta_band()}
"""

def about_body():
    return hero_page("About the Institute","Care Today, Cure Tomorrow",
      "Care & Cure Physiotherapy & Rehabilitation Institute provides high-quality rehabilitation and physiotherapy — at home, at our clinic in DHA Phase 2 Extension, Karachi, and through education that lifts the whole profession.","About","about") + f"""
<section class="section"><div class="wrap"><div class="split split-wide">
<div class="reveal"><span class="eyebrow">Who We Are</span><h2>Accessible, evidence-based care for Karachi families</h2>
<p class="lead">We bring together home physiotherapy sessions, clinic-based treatments, qualified nursing staff, professional nursing attendants, educational workshops and certification programs under one roof.</p>
<p>Our belief is simple: recovery is better when care is personal. Every patient receives personalised attention, a clear treatment plan, and compassionate, timely support — in the comfort of home or at our institute.</p>
<p>Alongside patient care, we are committed to excellence in physiotherapy education and practice through professional training, clinical setup consultation and free medical camps for the community.</p>
{checklist(["Expert Care","Personalized Treatment","Better Recovery","Safe & Reliable Care","Compassionate Service"])}
</div>
<div class="collage reveal">
<div class="collage-main">{img("about2", w=1000)}</div>
<div class="collage-sub">{img("hands", w=700)}</div>
<div class="collage-badge">{icon("heart")}<span>Restoring Movement,<br>Enhancing Lives</span></div>
</div>
</div></div></section>
<section class="section alt"><div class="wrap">
<div class="section-head reveal"><span class="eyebrow">What We Do</span><h2>Complete care, coordinated by one team</h2></div>
{pillars()}
</div></section>
<section class="section mint"><div class="wrap center reveal">
<span class="eyebrow">Our Promise</span><h2>Your Health, Our Priority</h2>
<p class="lead narrow">Expert care, professional service, at your doorstep. Tell us about the patient — we will guide you honestly to the right service and confirm the price on WhatsApp before any visit.</p>
<p class="mt"><a class="btn btn-green" href="/book">Book a Consultation</a></p>
</div></section>
{cta_band()}"""

def services_body():
    return hero_page("Our Services","Physiotherapy, nursing & attendant care — at home, clinic or online",
      "Three pillars of care, coordinated by one institute in DHA Phase 2 Extension, Karachi. Get the exact price on WhatsApp before you book.","Services","services") + f"""
<section class="section"><div class="wrap">
<div id="physiotherapy"></div>{pillars()}
</div></section>
<section class="section alt"><div class="wrap"><div class="grid3">
{photo_card("why","refresh","Rehabilitation Programs","Structured rehabilitation programs that rebuild strength, balance, mobility and confidence step by step.","/book?service=Rehabilitation%20Program","Ask about rehab programs")}
{photo_card("consult","grad","Workshops & Training","Professional workshops, training and certification for physiotherapy education and practice.","/workshops","Explore training")}
{photo_card("hands","flag","Camps & Setup Consultation","Free medical camps for the community, plus clinical setup consultation for new services.","/camps","See camps & consultation")}
</div>
<div id="nursing"></div><div id="attendants"></div>
</div></section>
<section class="section"><div class="wrap"><div class="split split-form">
<div class="reveal"><span class="eyebrow">Not Sure Which Service?</span><h2>Tell us the problem — we will match the care</h2>
<p class="lead">Clinical needs such as post-operative care, monitoring and medication management belong with qualified nursing staff. Daily living, hygiene and mobility support belong with a professional attendant. Pain, weakness and movement problems belong with physiotherapy — often combined.</p>
{faq([("Can physiotherapy and nursing be combined?","Yes. Many patients recover best with a coordinated plan — for example physiotherapy for mobility plus nursing or attendant support for daily care. Message us and we will suggest the right combination."),
("Is online consultation available?","Yes. Choose Online Consultation in the booking form for guidance before starting home or clinic treatment."),
("How is the price decided?","By service, condition, area and visit plan. We confirm the exact price on WhatsApp before any visit — tap Get Price on WhatsApp.")])}
</div><div>{booking_form()}</div>
</div></div></section>
{cta_band()}"""

CONDITION_ICONS = ["brain","wheel","activity","target","bone","run","bandage","zap","scale","heart","target","leaf"]
# 'bone' path fallback handled below if missing
_PATHS.setdefault("bone", _PATHS["activity"])
def conditions_body():
    cards = "".join(icon_card(CONDITION_ICONS[i], t, d, "/book?service=Physiotherapy%20Home%20Service", "Book for this condition")
                    for i,(_e,t,d) in enumerate(CONDITION_CARDS))
    return hero_page("Conditions","Conditions we treat with physiotherapy & rehabilitation",
      "Home physiotherapy, clinic treatment and online guidance for pain, weakness, balance and recovery — across Karachi.","Conditions","conditions") + f"""
<section class="section"><div class="wrap"><div class="grid3">{cards}</div></div></section>
<section class="section mint"><div class="wrap"><div class="split split-wide">
<div class="split-media reveal">{img("back", w=1100)}<div class="media-badge">{icon("activity","ic-sm")} Pain · Strength · Mobility</div></div>
<div class="reveal"><span class="eyebrow">Not Listed?</span><h2>Describe the problem on WhatsApp</h2>
<p class="lead">If the patient's condition is not listed here, message us anyway. We will honestly tell you whether physiotherapy, nursing, attendant care — or a combination — is the right next step.</p>
<p class="mt"><a class="btn btn-wa" href="{wa_link('Assalam-o-Alaikum, I want to ask about treatment for a patient. Here is the problem: ')}">{WA_SVG} Ask on WhatsApp</a></p>
</div></div></div></section>
{cta_band()}"""

def workshops_body():
    return hero_page("Workshops & Training","Professional workshops, training & certification",
      "Excellence in physiotherapy education and practice — learning opportunities for students and professionals who want to raise their clinical standard.","Workshops & Training","consult") + f"""
<section class="section"><div class="wrap"><div class="grid3">
<article class="card icon-card reveal"><span class="icon-badge">{icon("grad")}</span><h3>Professional Workshops</h3><p>Focused, practical workshops on rehabilitation and physiotherapy topics for clinicians and students.</p>{checklist(["Hands-on clinical learning","Evidence-based practice","Professional development"])}</article>
<article class="card icon-card reveal"><span class="icon-badge">{icon("award")}</span><h3>Training &amp; Certification</h3><p>Structured training and certification programs that build confident, competent rehabilitation professionals.</p>{checklist(["Structured curriculum","Skills-based training","Certification pathway"])}</article>
<article class="card icon-card reveal"><span class="icon-badge">{icon("users")}</span><h3>For Institutions</h3><p>Training support and clinical guidance for teams and organisations building rehabilitation services.</p>{checklist(["Team training","Clinical guidance","Setup consultation"])}</article>
</div></div></section>
<section class="section alt"><div class="wrap"><div class="split split-form">
<div class="reveal"><span class="eyebrow">Register Interest</span><h2>Ask about upcoming workshops</h2>
<p class="lead">Workshop dates, topics and seats are shared on WhatsApp. Message us with your name, qualification and the training you are interested in.</p>
{faq([("Who can join the workshops?","Physiotherapy students and professionals interested in rehabilitation education and practice. Share your background on WhatsApp and we will guide you to the right program."),
("How do I register?","Message us on WhatsApp at 03369900452 with the workshop or training you want. Our team will share the schedule and registration details.")])}
</div><div>{booking_form()}</div>
</div></div></section>
{cta_band("Learn with Care & Cure","Message us on WhatsApp to hear about upcoming workshops, training and certification programs.")}"""

def camps_body():
    return hero_page("Camps & Consultation","Free medical camps & clinical setup consultation",
      "Community care beyond the clinic — free medical camps for Karachi, and expert consultation for setting up rehabilitation services.","Camps & Consultation","aged") + f"""
<section class="section"><div class="wrap"><div class="grid2">
<article class="card pillar reveal">
<div class="card-media">{img("hands", w=1000, sizes="(max-width: 900px) 100vw, 50vw")}<span class="card-chip">{icon("flag","ic-sm")} Community Care</span></div>
<div class="card-body"><h3>Free Medical Camps</h3>
<p>Our free medical camps bring screening, physiotherapy guidance and rehabilitation awareness to the community — because accessible care should reach everyone.</p>
{checklist(["Community screening & guidance","Physiotherapy & rehabilitation advice","Awareness for families & caregivers"])}
<p class="card-note">To hear about the next camp, or to invite a camp to your community or organisation, message us on WhatsApp.</p>
<a class="btn btn-green" href="{wa_link('Assalam-o-Alaikum, I would like details about your free medical camps.')}">Ask About Camps {icon("arrow","ic-sm")}</a></div></article>
<article class="card pillar reveal" id="setup">
<div class="card-media">{img("desk", w=1000, sizes="(max-width: 900px) 100vw, 50vw")}<span class="card-chip">{icon("building","ic-sm")} Consultation</span></div>
<div class="card-body"><h3>Clinical Setup Consultation</h3>
<p>Planning a physiotherapy or rehabilitation service? Get practical consultation on setting up clinical services the right way — patient flow, services, staffing and standards.</p>
{checklist(["Service & program planning","Staffing & role guidance","Quality & patient-care standards"])}
<p class="card-note">Share your plan on WhatsApp and our team will arrange a consultation.</p>
<a class="btn btn-navy" href="{wa_link('Assalam-o-Alaikum, I would like a clinical setup consultation.')}">Request Consultation {icon("arrow","ic-sm")}</a></div></article>
</div></div></section>
<section class="section mint"><div class="wrap center reveal">
<span class="eyebrow">Community First</span><h2>Care that reaches beyond our walls</h2>
<p class="lead narrow">From free camps to professional training, Care &amp; Cure is building rehabilitation care that Karachi can rely on — at home, in clinic, and in the community.</p>
<p class="mt"><a class="btn btn-wa" href="{wa_link('Assalam-o-Alaikum, I would like to discuss a camp / setup consultation.')}">{WA_SVG} Talk to Us on WhatsApp</a></p>
</div></section>
{cta_band()}"""

def careers_body():
    roles = [
      ("leg","activity","Physiotherapist","Join our physiotherapy team delivering home and clinic-based rehabilitation across Karachi.",
       ["Home & clinic physiotherapy","Stroke, pain, mobility & post-surgical rehab","Personalised treatment plans"],
       "Assalam-o-Alaikum, I would like to apply for the Physiotherapist position at Care & Cure. My name is ___, qualification ___, experience ___, area in Karachi ___."),
      ("nursing","steth","Nursing Staff","Qualified nursing staff (male / female) for home nursing care in Karachi.",
       ["BSN required","Minimum 1 year experience","Karachi only","Male / female both can apply"],
       "Assalam-o-Alaikum, I would like to apply for the Nursing Staff position at Care & Cure. My name is ___, I have a BSN, experience ___, area in Karachi ___."),
      ("attendant","hands","Nursing Attendant","Professional nursing attendants (male / female) for daily patient care at home in Karachi.",
       ["Minimum 1 year experience","Karachi only","Male / female both can apply","Bedridden, elderly & daily-living care"],
       "Assalam-o-Alaikum, I would like to apply for the Nursing Attendant position at Care & Cure. My name is ___, experience ___, area in Karachi ___."),
    ]
    cards = "".join(pillar_card(im, ic, "Now Hiring", t, d, req, "", wa_link(msg), "Apply on WhatsApp", "btn-wa")
                    for im,ic,t,d,req,msg in roles)
    return hero_page("Careers","We're hiring — join the Care & Cure team",
      "Physiotherapist, Nursing Staff (BSN) and Nursing Attendant roles in Karachi. Apply in one WhatsApp message.","Careers","desk") + f"""
<section class="section"><div class="wrap">
<div class="section-head reveal"><span class="eyebrow">Open Roles</span><h2>Grow your career with an institute that cares</h2>
<p class="lead">Work with a team that values expert care, compassionate service and professional growth — with training and workshop opportunities along the way.</p></div>
<div class="grid3">{cards}</div>
</div></section>
<section class="section alt"><div class="wrap"><div class="split split-wide">
<div class="reveal"><span class="eyebrow">How to Apply</span><h2>Apply on WhatsApp in one message</h2>
{checklist(["Tap Apply on WhatsApp for your role","Share your name, qualification and experience","Tell us your area in Karachi","Our team will reply with the next steps"])}
</div>
<div class="split-media reveal">{img("why", w=1100)}<div class="media-badge">{icon("leaf","ic-sm")} Care Today, Cure Tomorrow</div></div>
</div></div></section>
{cta_band("Questions about a role?","Message us on WhatsApp and our team will guide you about the role, requirements and next steps.")}"""

def book_body():
    return hero_page("Book Consultation","Book your consultation — home, clinic or online",
      "Fill the short form and it opens WhatsApp with your details ready. We confirm the service, staff, time and exact price on WhatsApp before any visit.","Book Consultation","consult") + f"""
<section class="section"><div class="wrap"><div class="split split-form">
<div>{booking_form()}</div>
<div class="reveal">
<span class="eyebrow">Before You Book</span><h2>What happens next?</h2>
<div class="steps steps-col">
<div class="step"><span class="step-num">01</span><h3>We reply on WhatsApp</h3><p>Our team reviews the service, condition and area, and confirms availability.</p></div>
<div class="step"><span class="step-num">02</span><h3>Price confirmed first</h3><p>You receive the exact price and staff details before confirming — no surprises.</p></div>
<div class="step"><span class="step-num">03</span><h3>Care begins</h3><p>At home across Karachi, at our DHA Phase 2 Extension clinic, or online.</p></div>
</div>
<div class="contact-strip">
<p>{icon("phone","ic-sm")} <strong>Prefer to call?</strong> <a href="tel:+923369900452">{PHONE}</a></p>
<p>{icon("mail","ic-sm")} <strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div>
</div></div></div></section>"""

def contact_body():
    areas = "".join(f'<span class="area">{a}</span>' for a in AREAS[:-1])
    return hero_page("Contact","Talk to Care & Cure today",
      "Call, WhatsApp or email us — or book a consultation and we will confirm everything on WhatsApp.","Contact","hands") + f"""
<section class="section"><div class="wrap"><div class="grid3">
{icon_card("phone","Call Us",f'<a href="tel:+923369900452"><strong>{PHONE}</strong></a><br>For booking, prices and service guidance.')}
{icon_card("chat","WhatsApp",f'<a href="{WA}"><strong>{PHONE}</strong></a><br>Fastest way to book and get the exact price.')}
{icon_card("mail","Email",f'<a href="mailto:{EMAIL}">{EMAIL}</a><br>For training, camps and setup consultation enquiries.')}
</div>
<div class="location-card reveal">
<div class="location-media">{img("aged", w=1000, sizes="(max-width: 900px) 100vw, 45vw")}</div>
<div class="location-body"><span class="icon-badge">{icon("pin")}</span><h3>Our Location</h3>
<p><strong>Care &amp; Cure Physiotherapy &amp; Rehabilitation Institute</strong><br>DHA Phase 2 Extension, Karachi — serving patients across Karachi with home services at your doorstep.</p>
<p class="mt"><a class="btn btn-navy" href="https://www.google.com/maps/search/?api=1&query=DHA+Phase+2+Extension+Karachi" target="_blank" rel="noopener">Open DHA Phase 2 Extension in Maps {icon("arrow","ic-sm")}</a></p></div>
</div>
</div></section>
<section class="section areas-section"><div class="wrap"><div class="areas-panel reveal">
<span class="eyebrow eyebrow-light">Areas We Serve</span><h2>Home services across Karachi</h2>
<div class="areas">{areas}</div>
</div></div></section>
<section class="section"><div class="wrap"><div class="split split-form">
<div class="reveal"><span class="eyebrow">Book</span><h2>Or book right here</h2><p class="lead">The form opens WhatsApp with your details ready to send — we confirm price and timing before any visit.</p></div>
<div>{booking_form()}</div>
</div></div></section>"""


# Rebind page bodies to redesigned functions (PAGES was built before overrides)
_BODY = {"index":home_body,"about":about_body,"services":services_body,"conditions":conditions_body,
         "workshops":workshops_body,"camps":camps_body,"careers":careers_body,"book":book_body,"contact":contact_body}
PAGES = [(slug,title,desc,_BODY[slug],active) for slug,title,desc,_fn,active in PAGES]

if __name__ == "__main__":
    main()
