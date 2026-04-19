"""
ProgresoVenezuela.com — Dashboard Informativo
Información clave para venezolanos y empresas que hacen negocios con Venezuela.
Actualizado: Abril 2026
"""
import streamlit as st
from datetime import date

st.set_page_config(
    page_title="ProgresoVenezuela.com — Dashboard",
    page_icon="🇻🇪",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ══════════════════════════════════════════════════════════════════
# CSS
# ══════════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:wght@700;900&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif !important; }
.stApp { background-color: #07090f; }
h1,h2,h3 { font-family: 'Playfair Display', serif !important; color: #fef9ef !important; }
.stTabs [data-baseweb="tab-list"] {
    background: #0d1421; border: 1px solid #1e2d4a;
    border-radius: 14px; padding: 5px; gap: 3px;
}
.stTabs [data-baseweb="tab"] {
    color: #64748b; border-radius: 10px; font-weight: 600;
    font-size: 14px; padding: 10px 18px;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg,#1d4ed8,#2563eb) !important;
    color: #fff !important;
}
.stExpander { background: #0d1421 !important; border: 1px solid #1e2d4a !important; border-radius: 14px !important; }
details summary { color: #e2e8f0 !important; font-size: 15px !important; font-weight: 600 !important; }
.stLinkButton a { border-radius: 10px !important; font-weight: 600 !important; }
hr { border-color: #1e2d4a !important; }
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════
# DATA — update these values regularly
# ══════════════════════════════════════════════════════════════════
BCV_USD   = 481.22
BCV_EUR   = 568.52
BCV_DATE  = "Lunes 20 Abril 2026"
INFLACION = "13.1%"  # marzo 2026
PIB_VAR   = "+7.07%"  # IV trim 2025 vs IV trim 2024
RESERVAS  = "13,700"  # millones USD

OFAC_LICENCIAS = [
    {
        "gl": "GL 57", "fecha": "14 Abr 2026", "color": "#10b981",
        "titulo": "Banca venezolana — BCV y 3 bancos más",
        "desc": "Levanta sanciones al Banco Central de Venezuela, Banco Universal, "
                "Banco Digital de los Trabajadores y Banco del Tesoro. Autoriza "
                "transacciones y servicios financieros con estas entidades.",
        "url": "https://ofac.treasury.gov/recent-actions/20260414",
    },
    {
        "gl": "GL 56", "fecha": "14 Abr 2026", "color": "#10b981",
        "titulo": "Negociaciones comerciales con el Gobierno de Venezuela",
        "desc": "Autoriza negociaciones de contratos contingentes con el Gobierno de "
                "Venezuela. La ejecución de contratos requiere autorización adicional de OFAC.",
        "url": "https://ofac.treasury.gov/recent-actions/20260414",
    },
    {
        "gl": "GL 55", "fecha": "27 Mar 2026", "color": "#3b82f6",
        "titulo": "Contratos contingentes — Sector minero de Venezuela",
        "desc": "Autoriza negociaciones y celebración de contratos contingentes para "
                "inversión en el sector minero venezolano (oro, diamantes, minerales críticos).",
        "url": "https://ofac.treasury.gov/recent-actions/20260327_33",
    },
    {
        "gl": "GL 54", "fecha": "27 Mar 2026", "color": "#3b82f6",
        "titulo": "Bienes y servicios para operaciones mineras en Venezuela",
        "desc": "Autoriza el suministro de ciertos bienes y servicios necesarios para "
                "operaciones mineras en Venezuela.",
        "url": "https://ofac.treasury.gov/recent-actions/20260327_33",
    },
    {
        "gl": "GL 51A", "fecha": "27 Mar 2026", "color": "#3b82f6",
        "titulo": "Minerales venezolanos incluyendo oro",
        "desc": "Amplía la GL 51 para incluir minerales estratégicos venezolanos. Autoriza "
                "actividades relacionadas con oro y otros minerales de origen venezolano.",
        "url": "https://ofac.treasury.gov/recent-actions/20260327_33",
    },
    {
        "gl": "GL 52", "fecha": "18 Mar 2026", "color": "#8b5cf6",
        "titulo": "Transacciones con PdVSA",
        "desc": "Autoriza transacciones con Petróleos de Venezuela S.A. (PdVSA) y sus "
                "filiales para entidades estadounidenses establecidas, incluyendo nuevos "
                "contratos de exploración y producción.",
        "url": "https://sanctionsnews.bakermckenzie.com/ofac-issues-amended-and-new-general-licenses-tied-to-the-venezuelan-energy-sector/",
    },
    {
        "gl": "GL 46B", "fecha": "13 Mar 2026", "color": "#f59e0b",
        "titulo": "Petróleo y petroquímicos venezolanos",
        "desc": "Reemplaza GL 46A. Amplía la autorización para incluir productos "
                "petroquímicos venezolanos (fertilizantes, químicos precursores). Cubre "
                "importación a EE.UU. por entidades estadounidenses establecidas.",
        "url": "https://ofac.treasury.gov/sanctions-programs-and-country-information/venezuela-related-sanctions",
    },
    {
        "gl": "GL 48A", "fecha": "13 Mar 2026", "color": "#f59e0b",
        "titulo": "Bienes y servicios al sector energético de Venezuela",
        "desc": "Amplía GL 48 para incluir petroquímicos y electricidad. Autoriza el "
                "suministro de bienes, tecnología y servicios a Venezuela.",
        "url": "https://ofac.treasury.gov/sanctions-programs-and-country-information/venezuela-related-sanctions",
    },
    {
        "gl": "GL 50A", "fecha": "18 Feb 2026", "color": "#64748b",
        "titulo": "Operaciones petroleras — empresas extranjeras autorizadas",
        "desc": "Autoriza a Chevron, BP, Shell, Eni, Repsol, Maurel & Prom y otras "
                "empresas específicas a operar en el sector de petróleo y gas de Venezuela.",
        "url": "https://ofac.treasury.gov/sanctions-programs-and-country-information/venezuela-related-sanctions",
    },
    {
        "gl": "GL 47", "fecha": "3 Feb 2026", "color": "#64748b",
        "titulo": "Venta de diluyentes de origen estadounidense a Venezuela",
        "desc": "Autoriza la venta de diluyentes originados en EE.UU. para ser utilizados "
                "en la mezcla y transporte de petróleo venezolano.",
        "url": "https://ofac.treasury.gov/sanctions-programs-and-country-information/venezuela-related-sanctions",
    },
    {
        "gl": "GL 46", "fecha": "29 Ene 2026", "color": "#64748b",
        "titulo": "Petróleo venezolano — primer licencia de la era post-Maduro",
        "desc": "Primera licencia general emitida en 2026. Autoriza a empresas "
                "estadounidenses establecidas antes del 29 de enero de 2025 a comerciar "
                "petróleo venezolano.",
        "url": "https://www.mayerbrown.com/en/insights/publications/2026/01/ofac-issues-new-general-license-authorizing-established-us-companies-to-engage-in-trade-of-venezuelan-oil-and-related-activities",
    },
]

EMBAJADA_NOTICIAS = [
    {
        "fecha": "Abr 2026", "urgente": True,
        "titulo": "Visa B1/B2 requiere fianza de hasta $15,000 para venezolanos",
        "desc": "Desde el 21 de enero de 2026, ciudadanos venezolanos que califiquen para "
                "visa B1/B2 deben pagar una fianza de hasta $15,000. El oficial consular "
                "informa el monto en la entrevista. No usar sitios de terceros.",
        "url": "https://ve.usembassy.gov/visas/",
    },
    {
        "fecha": "Abr 2026", "urgente": True,
        "titulo": "Servicios consulares de visa SUSPENDIDOS en Caracas",
        "desc": "La Embajada de EE.UU. en Caracas tiene suspendidos todos los servicios "
                "de visa (inmigrante y no inmigrante). Las visas se tramitan en la Embajada "
                "de EE.UU. en Bogotá, Colombia. Los ciudadanos deben aplicar desde fuera de Venezuela.",
        "url": "https://ve.usembassy.gov/visas/",
    },
    {
        "fecha": "30 Mar 2026", "urgente": False,
        "titulo": "Embajada de EE.UU. en Caracas reabre formalmente tras 7 años",
        "desc": "El Departamento de Estado anunció la reanudación formal de operaciones. "
                "Un equipo de diplomáticos trabaja en Caracas desde enero. La sección "
                "consular aún está en restauración — servicios regulares siguen en Bogotá.",
        "url": "https://www.state.gov/releases/office-of-the-spokesperson/2026/03/resumption-of-operations-at-u-s-embassy-caracas",
    },
    {
        "fecha": "Abr 2026", "urgente": False,
        "titulo": "Visa electrónica venezolana para ciudadanos de EE.UU.",
        "desc": "Venezuela introdujo un nuevo proceso de visa electrónica para ciudadanos "
                "estadounidenses. Solicitar en el sitio web del Ministerio de Relaciones "
                "Exteriores venezolano. Visa aprobada llega por correo electrónico.",
        "url": "https://ve.usembassy.gov/venezuela-electronic-visa-application-process-update/",
    },
    {
        "fecha": "Vigente", "urgente": False,
        "titulo": "Aviso de Viaje Nivel 3 — Reconsidere viajar a Venezuela",
        "desc": "El Departamento de Estado mantiene el nivel 3 (Reconsidere el viaje). "
                "Riesgos: crimen, secuestro, grupos terroristas en zonas fronterizas. "
                "Viaje nocturno entre ciudades es peligroso. Servicios consulares limitados.",
        "url": "https://travel.state.gov/content/travel/en/traveladvisories/traveladvisories/venezuela-travel-advisory.html",
    },
]

AN_NOTICIAS = [
    {
        "fecha": "Abr 2026",
        "titulo": "Academia de Ciencias Políticas exige elecciones — plazo constitucional venció el 3 de abril",
        "desc": "El plazo del artículo 234 de la Constitución expiró el 3 de abril sin "
                "que la Asamblea Nacional convocara elecciones. Juristas constitucionalistas "
                "exigen aplicar el artículo 233 y convocar presidenciales en 30 días.",
        "url": "https://www.infobae.com/venezuela/2026/04/17/la-academia-de-ciencias-politicas-y-sociales-de-venezuela-pide-restablecer-el-orden-constitucional-y-llamar-a-elecciones/",
    },
    {
        "fecha": "Abr 2026",
        "titulo": "Nueva Ley de Minas aprobada — abre sector a inversión extranjera",
        "desc": "La Asamblea Nacional aprobó una nueva Ley de Minas diseñada para atraer "
                "capital internacional al sector minero (oro, diamantes, bauxita, coltán). "
                "Complementa las licencias OFAC para el sector aurífero.",
        "url": "https://cnnespanol.cnn.com/venezuela",
    },
    {
        "fecha": "Abr 2026",
        "titulo": "Larry Devoe nombrado nuevo Fiscal General — reemplaza a Tarek William Saab",
        "desc": "Venezuela confirmó a Larry Devoe como Fiscal General, reemplazando a uno "
                "de los funcionarios más controversiales del chavismo. El cambio es parte "
                "de los ajustes institucionales bajo el gobierno de Delcy Rodríguez.",
        "url": "https://cnnespanol.cnn.com/venezuela",
    },
    {
        "fecha": "17 Abr 2026",
        "titulo": "Rodríguez anuncia aumento salarial para el 1 de mayo",
        "desc": "La presidenta interina anunció un incremento del ingreso mínimo para el "
                "Día del Trabajador. El salario mínimo actual es de ~$0.27/mes frente a "
                "una canasta básica familiar estimada en $645.",
        "url": "https://cnnespanol.cnn.com/venezuela",
    },
    {
        "fecha": "Mar 2026",
        "titulo": "Ley de Amnistía — Asamblea Nacional evalúa alcances",
        "desc": "La Asamblea Nacional evalúa el alcance de la Ley de Amnistía promovida "
                "por el gobierno de Rodríguez. El Foro Penal reporta que más de 503 presos "
                "políticos siguen detenidos. Las liberaciones han disminuido en abril.",
        "url": "https://www.asambleanacional.gob.ve/",
    },
]

# ══════════════════════════════════════════════════════════════════
# HEADER
# ══════════════════════════════════════════════════════════════════
st.markdown("""
<div style="background:linear-gradient(135deg,#0a1628,#07090f);
    border-bottom:2px solid #1e3a5f;padding:24px 28px 20px;
    border-radius:0 0 16px 16px;margin-bottom:20px">
  <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:12px">
    <div style="display:flex;align-items:center;gap:16px">
      <span style="font-size:52px">🇻🇪</span>
      <div>
        <div style="font-family:'Playfair Display',serif;font-size:2rem;
            font-weight:900;color:#fef9ef;line-height:1.1">
          Progreso<span style="color:#3b82f6">Venezuela</span>
          <span style="color:#334155;font-size:1rem">.com</span>
        </div>
        <div style="font-size:13px;color:#64748b;margin-top:3px">
          Dashboard informativo · Venezuela &amp; EE.UU. · Actualizado 20 Abril 2026
        </div>
      </div>
    </div>
    <div style="display:flex;gap:8px;flex-wrap:wrap">
      <span style="font-size:12px;color:#10b981;background:rgba(16,185,129,0.1);
          border:1px solid rgba(16,185,129,0.3);padding:5px 12px;border-radius:20px;font-weight:700">
          ● OFAC: 57+ Licencias Activas</span>
      <span style="font-size:12px;color:#3b82f6;background:rgba(59,130,246,0.1);
          border:1px solid rgba(59,130,246,0.25);padding:5px 12px;border-radius:20px;font-weight:700">
          🏛️ Embajada EE.UU. Abierta</span>
      <span style="font-size:12px;color:#fbbf24;background:rgba(251,191,36,0.1);
          border:1px solid rgba(251,191,36,0.25);padding:5px 12px;border-radius:20px;font-weight:700">
          💵 BCV: Bs. 481.22/USD</span>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════
# KPI ROW
# ══════════════════════════════════════════════════════════════════
k1, k2, k3, k4, k5 = st.columns(5)
kpis = [
    (k1, "💵 USD/BCV", f"Bs. {BCV_USD:,.2f}", BCV_DATE, "#fbbf24"),
    (k2, "🇪🇺 EUR/BCV", f"Bs. {BCV_EUR:,.2f}", BCV_DATE, "#60a5fa"),
    (k3, "📈 Inflación Mar'26", INFLACION, "INPC mensual BCV", "#f87171"),
    (k4, "📊 PIB IV'25", PIB_VAR, "vs IV trim 2024", "#34d399"),
    (k5, "🏦 Reservas Int.", f"${RESERVAS}M", "BCV (16 abr 2026)", "#a78bfa"),
]
for col, label, val, sub, color in kpis:
    with col:
        st.markdown(
            "<div style='background:#0d1421;border:1px solid #1e2d4a;border-radius:14px;"
            "padding:16px;text-align:center'>"
            "<div style='font-size:12px;color:#64748b;margin-bottom:6px'>" + label + "</div>"
            "<div style='font-size:1.4rem;font-weight:700;color:" + color + ";font-family:monospace'>"
            + val + "</div>"
            "<div style='font-size:11px;color:#334155;margin-top:4px'>" + sub + "</div>"
            "</div>",
            unsafe_allow_html=True
        )

st.markdown("---")

# ══════════════════════════════════════════════════════════════════
# MAIN TABS
# ══════════════════════════════════════════════════════════════════
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "⚖️  OFAC & Sanciones",
    "🏛️  Embajada EE.UU.",
    "💵  BCV & Economía",
    "🏛  Asamblea Nacional",
    "🔍  Búsqueda SDN",
])

# ── TAB 1: OFAC ──────────────────────────────────────────────────
with tab1:
    st.markdown("### ⚖️ Licencias Generales OFAC — Venezuela 2026")
    st.markdown(
        "<div style='background:rgba(59,130,246,0.08);border:1px solid rgba(59,130,246,0.25);"
        "border-radius:12px;padding:14px 18px;margin-bottom:20px;font-size:14px;color:#93c5fd'>"
        "ℹ️ Las Licencias Generales (GL) de OFAC autorizan actividades que de otro modo estarían "
        "prohibidas por las sanciones a Venezuela. Cualquier empresa o persona de EE.UU. puede "
        "actuar bajo estas licencias sin necesidad de solicitar autorización individual. "
        "Siempre verifique el texto completo de cada licencia antes de actuar."
        "</div>",
        unsafe_allow_html=True
    )

    # Quick action buttons
    c1, c2, c3 = st.columns(3)
    with c1:
        st.link_button("📋 Todas las Licencias Venezuela (OFAC)",
                       "https://ofac.treasury.gov/sanctions-programs-and-country-information/venezuela-related-sanctions",
                       use_container_width=True)
    with c2:
        st.link_button("🔍 Buscar en Lista SDN (sancionados)",
                       "https://sanctionssearch.ofac.treas.gov/",
                       use_container_width=True)
    with c3:
        st.link_button("❓ Preguntas Frecuentes OFAC Venezuela",
                       "https://ofac.treasury.gov/faqs/topic/1541",
                       use_container_width=True)

    st.markdown("#### 📅 Últimas Licencias Emitidas (más recientes primero)")

    for lic in OFAC_LICENCIAS:
        with st.expander(f"**{lic['gl']}** — {lic['titulo']}  ·  {lic['fecha']}"):
            st.markdown(
                "<div style='background:#0d1421;border-left:4px solid " + lic['color'] + ";"
                "border-radius:0 12px 12px 0;padding:16px;margin-bottom:14px'>"
                "<p style='color:#cbd5e1;font-size:15px;line-height:1.8;margin:0'>"
                + lic['desc'] + "</p>"
                "</div>",
                unsafe_allow_html=True
            )
            st.link_button("📄 Ver Licencia Oficial (inglés)", lic["url"], use_container_width=True)

    st.markdown("---")
    st.markdown("#### ⚠️ Reglas Clave de Cumplimiento")
    reglas = [
        ("🚫", "Siempre verifique contrapartes en la lista SDN antes de cualquier transacción."),
        ("📋", "Las licencias GL no eximen de cumplir con otras regulaciones (BIS, FinCEN, etc.)."),
        ("🏦", "Los pagos deben pasar por bancos que cumplan con los términos de la licencia aplicable."),
        ("📝", "Algunas GL requieren reportes periódicos a OFAC. Lea los términos completos."),
        ("👤", "Las entidades chinas y sus afiliadas están explícitamente excluidas de varias licencias."),
        ("⚖️", "Para dudas específicas, consulte un abogado especializado en sanciones OFAC."),
    ]
    r1, r2 = st.columns(2)
    for i, (icon, regla) in enumerate(reglas):
        with (r1 if i % 2 == 0 else r2):
            st.markdown(
                "<div style='background:#0d1421;border:1px solid #1e2d4a;border-radius:12px;"
                "padding:14px;margin-bottom:10px;display:flex;gap:12px;align-items:flex-start'>"
                "<span style='font-size:20px;flex-shrink:0'>" + icon + "</span>"
                "<span style='font-size:14px;color:#94a3b8;line-height:1.7'>" + regla + "</span>"
                "</div>",
                unsafe_allow_html=True
            )

# ── TAB 2: EMBAJADA ───────────────────────────────────────────────
with tab2:
    st.markdown("### 🏛️ Embajada de EE.UU. en Caracas — Noticias y Servicios")

    # Status banner
    st.markdown(
        "<div style='background:rgba(16,185,129,0.1);border:1px solid rgba(16,185,129,0.35);"
        "border-radius:12px;padding:14px 18px;margin-bottom:20px'>"
        "<div style='font-size:15px;font-weight:700;color:#34d399;margin-bottom:4px'>"
        "🟢 Embajada Abierta — Reabrió el 30 de marzo de 2026</div>"
        "<div style='font-size:13px;color:#6ee7b7'>"
        "Encargada de Negocios: Laura F. Dogu · "
        "Dirección: Calle F con Calle Suapure, Urb. Colinas de Valle Arriba, Caracas · "
        "Tel: +58 (212) 975-6411"
        "</div></div>",
        unsafe_allow_html=True
    )

    # Warning banner for consular
    st.markdown(
        "<div style='background:rgba(239,68,68,0.1);border:1px solid rgba(239,68,68,0.3);"
        "border-radius:12px;padding:14px 18px;margin-bottom:20px'>"
        "<div style='font-size:15px;font-weight:700;color:#fca5a5;margin-bottom:4px'>"
        "🔴 IMPORTANTE: Servicios de Visa SUSPENDIDOS en Caracas</div>"
        "<div style='font-size:13px;color:#fca5a5'>"
        "Todos los trámites de visa se realizan en la Embajada de EE.UU. en Bogotá, Colombia. "
        "Venezolanos con visa B1/B2 deben pagar fianza de hasta $15,000 desde enero 21, 2026."
        "</div></div>",
        unsafe_allow_html=True
    )

    ec1, ec2, ec3, ec4 = st.columns(4)
    with ec1:
        st.link_button("🌐 Sitio Oficial Embajada", "https://ve.usembassy.gov/", use_container_width=True)
    with ec2:
        st.link_button("📋 Información de Visas", "https://ve.usembassy.gov/visas/", use_container_width=True)
    with ec3:
        st.link_button("✈️ Aviso de Viaje (Nivel 3)", "https://travel.state.gov/content/travel/en/traveladvisories/traveladvisories/venezuela-travel-advisory.html", use_container_width=True)
    with ec4:
        st.link_button("📰 Noticias Embajada", "https://ve.usembassy.gov/news/", use_container_width=True)

    st.markdown("#### 📰 Alertas y Noticias Recientes")
    for noticia in EMBAJADA_NOTICIAS:
        urgente_html = (
            "<span style='font-size:11px;font-weight:800;color:#ef4444;"
            "background:rgba(239,68,68,0.15);border:1px solid rgba(239,68,68,0.4);"
            "padding:2px 10px;border-radius:10px;margin-right:8px'>🔴 URGENTE</span>"
            if noticia["urgente"] else
            "<span style='font-size:11px;font-weight:800;color:#64748b;"
            "background:rgba(100,116,139,0.1);border:1px solid #1e2d4a;"
            "padding:2px 10px;border-radius:10px;margin-right:8px'>" + noticia["fecha"] + "</span>"
        )
        with st.expander(noticia["titulo"]):
            st.markdown(
                "<div style='margin-bottom:12px'>" + urgente_html + "</div>"
                "<p style='color:#94a3b8;font-size:15px;line-height:1.8;margin-bottom:14px'>"
                + noticia["desc"] + "</p>",
                unsafe_allow_html=True
            )
            st.link_button("🔗 Ver Fuente Oficial (inglés)", noticia["url"], use_container_width=True)

    st.markdown("---")
    st.markdown("#### 📞 Contactos de Emergencia")
    e1, e2, e3 = st.columns(3)
    with e1:
        st.markdown(
            "<div style='background:#0d1421;border:1px solid #1e2d4a;border-radius:12px;padding:18px;text-align:center'>"
            "<div style='font-size:28px;margin-bottom:8px'>🆘</div>"
            "<div style='font-size:14px;font-weight:700;color:#fef9ef;margin-bottom:6px'>Emergencias Ciudadanos EE.UU.</div>"
            "<div style='font-size:15px;font-weight:700;color:#3b82f6'>+1 (202) 501-4444</div>"
            "<div style='font-size:12px;color:#64748b;margin-top:4px'>Desde fuera de Venezuela</div>"
            "</div>",
            unsafe_allow_html=True
        )
    with e2:
        st.markdown(
            "<div style='background:#0d1421;border:1px solid #1e2d4a;border-radius:12px;padding:18px;text-align:center'>"
            "<div style='font-size:28px;margin-bottom:8px'>📞</div>"
            "<div style='font-size:14px;font-weight:700;color:#fef9ef;margin-bottom:6px'>Embajada en Bogotá (Visas)</div>"
            "<div style='font-size:15px;font-weight:700;color:#3b82f6'>+57 (1) 275-2000</div>"
            "<div style='font-size:12px;color:#64748b;margin-top:4px'>Tramites consulares Venezuela</div>"
            "</div>",
            unsafe_allow_html=True
        )
    with e3:
        st.markdown(
            "<div style='background:#0d1421;border:1px solid #1e2d4a;border-radius:12px;padding:18px;text-align:center'>"
            "<div style='font-size:28px;margin-bottom:8px'>🌐</div>"
            "<div style='font-size:14px;font-weight:700;color:#fef9ef;margin-bottom:6px'>STEP — Registro de Viajeros</div>"
            "<div style='font-size:13px;font-weight:600;color:#10b981;margin-bottom:8px'>Regístrese si viaja a Venezuela</div>"
            "</div>",
            unsafe_allow_html=True
        )
        st.link_button("📝 Registrarse en STEP", "https://step.state.gov/", use_container_width=True)

# ── TAB 3: BCV ───────────────────────────────────────────────────
with tab3:
    st.markdown("### 💵 Banco Central de Venezuela — Tasas y Economía")

    st.markdown(
        "<div style='background:rgba(251,191,36,0.08);border:1px solid rgba(251,191,36,0.25);"
        "border-radius:12px;padding:12px 18px;margin-bottom:20px;font-size:13px;color:#fcd34d'>"
        "ℹ️ Las tasas mostradas son del BCV (tasa oficial). Se actualizan cada día hábil. "
        "Para tasas en tiempo real visita el sitio oficial del BCV."
        "</div>",
        unsafe_allow_html=True
    )

    # Exchange rates grid
    st.markdown("#### 📊 Tasas de Cambio Oficiales BCV")
    tasas = [
        ("🇺🇸 USD / Bolívar", f"Bs. {BCV_USD:,.2f}", BCV_DATE, "#fbbf24"),
        ("🇪🇺 EUR / Bolívar", f"Bs. {BCV_EUR:,.2f}", BCV_DATE, "#60a5fa"),
        ("🇨🇳 CNY / Bolívar", "Bs. 70.42",  "17 Abr 2026",  "#ef4444"),
        ("🇹🇷 TRY / Bolívar", "Bs. 10.73",  "17 Abr 2026",  "#a78bfa"),
    ]
    tc = st.columns(4)
    for col, (label, val, fecha, color) in zip(tc, tasas):
        with col:
            st.markdown(
                "<div style='background:#0d1421;border:1px solid #1e2d4a;border-radius:14px;"
                "padding:20px;text-align:center'>"
                "<div style='font-size:13px;color:#64748b;margin-bottom:8px'>" + label + "</div>"
                "<div style='font-size:1.8rem;font-weight:700;color:" + color + ";font-family:monospace'>"
                + val + "</div>"
                "<div style='font-size:11px;color:#334155;margin-top:6px'>" + fecha + "</div>"
                "</div>",
                unsafe_allow_html=True
            )

    # Quick converter
    st.markdown("---")
    st.markdown("#### 🧮 Calculadora Rápida USD ↔ Bolívares")
    conv_col1, conv_col2 = st.columns(2)
    with conv_col1:
        usd_monto = st.number_input("Dólares (USD):", min_value=0.0, value=100.0, step=10.0, key="usd_in")
        bs_result = usd_monto * BCV_USD
        st.markdown(
            "<div style='background:#0d1421;border:1px solid #1e2d4a;border-radius:12px;"
            "padding:16px;text-align:center;margin-top:8px'>"
            "<div style='font-size:12px;color:#64748b'>Tu familiar recibe</div>"
            "<div style='font-size:1.8rem;font-weight:700;color:#fbbf24;font-family:monospace'>"
            f"Bs. {bs_result:,.2f}</div>"
            "<div style='font-size:12px;color:#475569'>Tasa BCV Oficial</div>"
            "</div>",
            unsafe_allow_html=True
        )
    with conv_col2:
        bs_monto = st.number_input("Bolívares (Bs.):", min_value=0.0, value=50000.0, step=1000.0, key="bs_in")
        usd_result = bs_monto / BCV_USD if BCV_USD > 0 else 0
        st.markdown(
            "<div style='background:#0d1421;border:1px solid #1e2d4a;border-radius:12px;"
            "padding:16px;text-align:center;margin-top:8px'>"
            "<div style='font-size:12px;color:#64748b'>Equivale a</div>"
            "<div style='font-size:1.8rem;font-weight:700;color:#34d399;font-family:monospace'>"
            f"$ {usd_result:,.2f} USD</div>"
            "<div style='font-size:12px;color:#475569'>Tasa BCV Oficial</div>"
            "</div>",
            unsafe_allow_html=True
        )

    # Tabla de referencia
    st.markdown("---")
    st.markdown("#### 📋 Tabla de Referencia Rápida")
    montos = [10, 20, 50, 100, 200, 500, 1000, 2000]
    cols_t = st.columns(len(montos))
    for col, m in zip(cols_t, montos):
        with col:
            st.markdown(
                "<div style='background:#0d1421;border:1px solid #1e2d4a;border-radius:10px;"
                "padding:12px 6px;text-align:center'>"
                "<div style='font-size:14px;font-weight:700;color:#60a5fa'>$" + str(m) + "</div>"
                "<div style='font-size:12px;color:#fbbf24;font-family:monospace'>"
                f"Bs.{m * BCV_USD:,.0f}</div>"
                "</div>",
                unsafe_allow_html=True
            )

    st.markdown("---")
    st.markdown("#### 📈 Indicadores Económicos — Marzo 2026")
    ie1, ie2, ie3, ie4 = st.columns(4)
    indicadores = [
        (ie1, "📈 Inflación mensual", "13.1%", "INPC Marzo 2026"),
        (ie2, "📊 Inflación acumulada 2026", "71.8%", "Índice BCV"),
        (ie3, "🏦 Reservas Internacionales", "$13,700M", "BCV 16 Abr 2026"),
        (ie4, "📉 Variación PIB IV'25", "+7.07%", "vs IV Trim 2024"),
    ]
    for col, label, val, sub in indicadores:
        with col:
            st.markdown(
                "<div style='background:#0d1421;border:1px solid #1e2d4a;border-radius:12px;"
                "padding:16px;text-align:center'>"
                "<div style='font-size:12px;color:#64748b;margin-bottom:6px'>" + label + "</div>"
                "<div style='font-size:1.3rem;font-weight:700;color:#fef9ef;font-family:monospace'>"
                + val + "</div>"
                "<div style='font-size:11px;color:#334155;margin-top:4px'>" + sub + "</div>"
                "</div>",
                unsafe_allow_html=True
            )

    st.markdown("---")
    bc1, bc2, bc3 = st.columns(3)
    with bc1:
        st.link_button("🏦 BCV — Tipo de Cambio Oficial", "https://www.bcv.org.ve/", use_container_width=True)
    with bc2:
        st.link_button("📊 TCambio — Calculadora BCV", "https://www.tcambio.app/", use_container_width=True)
    with bc3:
        st.link_button("💱 Monitor de Divisas Venezuela", "https://monitordolarvzla.com/", use_container_width=True)

# ── TAB 4: ASAMBLEA NACIONAL ──────────────────────────────────────
with tab4:
    st.markdown("### 🏛 Asamblea Nacional — Noticias y Legislación")

    st.markdown(
        "<div style='background:rgba(139,92,246,0.08);border:1px solid rgba(139,92,246,0.25);"
        "border-radius:12px;padding:12px 18px;margin-bottom:20px;font-size:13px;color:#c4b5fd'>"
        "ℹ️ La Asamblea Nacional de Venezuela bajo el gobierno interino de Delcy Rodríguez "
        "continúa sesionando. Las noticias legislativas tienen impacto directo en las "
        "operaciones comerciales y en el proceso de transición política."
        "</div>",
        unsafe_allow_html=True
    )

    for noticia in AN_NOTICIAS:
        with st.expander(noticia["titulo"]):
            st.markdown(
                "<div style='background:#0d1421;border:1px solid #1e2d4a;border-radius:10px;"
                "padding:14px;margin-bottom:12px'>"
                "<span style='font-size:12px;color:#64748b;font-weight:700'>"
                "📅 " + noticia["fecha"] + "</span>"
                "<p style='color:#94a3b8;font-size:15px;line-height:1.8;margin:10px 0 0 0'>"
                + noticia["desc"] + "</p>"
                "</div>",
                unsafe_allow_html=True
            )
            st.link_button("🔗 Leer Más", noticia["url"], use_container_width=True)

    st.markdown("---")
    st.markdown("#### 🔗 Fuentes Legislativas y de Noticias")
    n1, n2, n3, n4 = st.columns(4)
    with n1:
        st.link_button("🏛 Asamblea Nacional Oficial", "https://www.asambleanacional.gob.ve/", use_container_width=True)
    with n2:
        st.link_button("📺 CNN Español — Venezuela", "https://cnnespanol.cnn.com/venezuela", use_container_width=True)
    with n3:
        st.link_button("📰 Infobae Venezuela", "https://www.infobae.com/venezuela/", use_container_width=True)
    with n4:
        st.link_button("📻 El Nacional", "https://www.elnacional.com", use_container_width=True)

    n5, n6, n7, n8 = st.columns(4)
    with n5:
        st.link_button("🎙️ Tal Cual Digital", "https://talcualdigital.com", use_container_width=True)
    with n6:
        st.link_button("📡 Efecto Cocuyo", "https://efectococuyo.com", use_container_width=True)
    with n7:
        st.link_button("🌐 Analítica.com", "https://analitica.com", use_container_width=True)
    with n8:
        st.link_button("📰 VPI TV", "https://vpitv.com", use_container_width=True)

# ── TAB 5: SDN SEARCH ─────────────────────────────────────────────
with tab5:
    st.markdown("### 🔍 Búsqueda en la Lista SDN — Empresas y Personas Sancionadas")

    st.markdown(
        "<div style='background:rgba(239,68,68,0.08);border:1px solid rgba(239,68,68,0.3);"
        "border-radius:12px;padding:16px 20px;margin-bottom:20px'>"
        "<div style='font-size:16px;font-weight:700;color:#fca5a5;margin-bottom:8px'>"
        "⚠️ Verificación OBLIGATORIA antes de hacer negocios con Venezuela</div>"
        "<div style='font-size:14px;color:#fca5a5;line-height:1.8'>"
        "Antes de cualquier transacción comercial con Venezuela, toda empresa o persona de "
        "EE.UU. debe verificar que su contraparte NO aparezca en la lista SDN (Specially "
        "Designated Nationals). Operar con una entidad sancionada puede resultar en multas "
        "civiles de hasta $1 millón y cargos criminales."
        "</div></div>",
        unsafe_allow_html=True
    )

    # Big search button
    st.markdown("#### 🔎 Herramienta Oficial de Búsqueda OFAC")
    st.markdown(
        "<div style='background:#0d1421;border:2px solid rgba(59,130,246,0.4);"
        "border-radius:16px;padding:28px;text-align:center;margin-bottom:20px'>"
        "<div style='font-size:48px;margin-bottom:12px'>🔍</div>"
        "<div style='font-size:1.3rem;font-weight:700;color:#fef9ef;margin-bottom:8px'>"
        "Sistema de Búsqueda Oficial OFAC — SDN &amp; Listas Consolidadas</div>"
        "<div style='font-size:14px;color:#64748b;margin-bottom:16px'>"
        "Busca por nombre de persona, empresa, país, número de cédula o pasaporte. "
        "Disponible 24/7. Gratuito. Fuente oficial del gobierno de EE.UU."
        "</div>"
        "</div>",
        unsafe_allow_html=True
    )
    st.link_button("🔍 Abrir Búsqueda OFAC SDN (inglés)",
                   "https://sanctionssearch.ofac.treas.gov/",
                   use_container_width=True)

    st.markdown("---")
    st.markdown("#### 📋 ¿Qué buscar y cómo interpretar los resultados?")
    pasos = [
        ("1️⃣", "Ingresa el nombre", "Escribe el nombre completo de la persona o empresa. Prueba variantes y abreviaturas comunes."),
        ("2️⃣", "Selecciona el programa", "Filtra por 'VENEZUELA' en el menú de programas para resultados más relevantes."),
        ("3️⃣", "Verifica el resultado", "Si el nombre aparece con score 100%, la entidad está sancionada. Score menor puede ser coincidencia parcial."),
        ("4️⃣", "Consulta las licencias", "Si la entidad aparece, verifica si alguna Licencia General (GL) autoriza la transacción específica."),
        ("5️⃣", "Documenta tu verificación", "Guarda evidencia de la búsqueda con fecha. OFAC puede requerir demostrar debida diligencia."),
        ("6️⃣", "Consulta un abogado", "Para transacciones complejas o de alto valor, consulta un especialista en cumplimiento OFAC."),
    ]
    p1, p2 = st.columns(2)
    for i, (num, titulo, desc) in enumerate(pasos):
        with (p1 if i % 2 == 0 else p2):
            st.markdown(
                "<div style='background:#0d1421;border:1px solid #1e2d4a;border-radius:12px;"
                "padding:16px;margin-bottom:10px;display:flex;gap:12px;align-items:flex-start'>"
                "<span style='font-size:22px;flex-shrink:0'>" + num + "</span>"
                "<div><div style='font-size:14px;font-weight:700;color:#fef9ef;margin-bottom:4px'>"
                + titulo + "</div>"
                "<div style='font-size:13px;color:#64748b;line-height:1.65'>" + desc + "</div>"
                "</div></div>",
                unsafe_allow_html=True
            )

    st.markdown("---")
    st.markdown("#### 🔗 Recursos Adicionales de Cumplimiento")
    rc1, rc2, rc3, rc4 = st.columns(4)
    with rc1:
        st.link_button("📋 OFAC Venezuela — Programa completo",
                       "https://ofac.treasury.gov/sanctions-programs-and-country-information/venezuela-related-sanctions",
                       use_container_width=True)
    with rc2:
        st.link_button("❓ Preguntas Frecuentes OFAC",
                       "https://ofac.treasury.gov/faqs/topic/1541",
                       use_container_width=True)
    with rc3:
        st.link_button("📞 Contactar OFAC directamente",
                       "https://ofac.treasury.gov/contact-ofac",
                       use_container_width=True)
    with rc4:
        st.link_button("📰 Acciones Recientes OFAC",
                       "https://ofac.treasury.gov/recent-actions",
                       use_container_width=True)

# ══════════════════════════════════════════════════════════════════
# FOOTER
# ══════════════════════════════════════════════════════════════════
st.markdown("---")
st.markdown(
    "<div style='text-align:center;padding:20px;color:#334155;font-size:12px;line-height:1.9'>"
    "<div style='font-size:16px;font-weight:700;color:#fef9ef;margin-bottom:4px'>"
    "🇻🇪 ProgresoVenezuela.com</div>"
    "<div style='color:#475569;margin-bottom:6px'>Tu Portal al Progreso de Venezuela · Miami, Florida</div>"
    "<div>📧 info@progresovenezuela.com</div>"
    "<div style='margin-top:8px;color:#1e2d4a'>"
    "Solo informativo. No constituye asesoramiento legal o financiero. "
    "Para cumplimiento OFAC, consulte siempre un abogado especializado. "
    "Fuentes: OFAC Treasury, Depto. de Estado EE.UU., Banco Central de Venezuela, "
    "CNN Español, Infobae, Asamblea Nacional de Venezuela."
    "</div></div>",
    unsafe_allow_html=True
)
