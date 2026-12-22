import streamlit as st
import pandas as pd
from datetime import datetime
import os
import io
import urllib.parse
import base64

# ==========================================
# CONFIGURACIÓN GENERAL (EDITABLE)
# ==========================================
NOMBRE_ACADEMIA = "Pershing Robots"
NUMERO_WHATSAPP = "51918807368"  # <-- Cambia aquí por tu número real de WhatsApp (mantén el 51)
NOMBRE_TITULAR_YAPE = "Pershing Robots"
CLAVE_ADMIN = "tech2027"         # Contraseña del panel admin
ARCHIVO_DB = "base_datos_alumnos.csv"
ARCHIVO_QR = "qr.png"            # Coincide con el archivo en tu GitHub
ARCHIVO_LOGO = "logo.webp"       # Tu logo oficial en GitHub

st.set_page_config(
    page_title=f"{NOMBRE_ACADEMIA} | Matrículas Verano 2027",
    page_icon=ARCHIVO_LOGO if os.path.exists(ARCHIVO_LOGO) else "🤖",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Función para cargar imágenes locales nítidas en base64 (.webp, .png, .jpg)
def cargar_img_html(ruta_archivo, url_respaldo):
    if os.path.exists(ruta_archivo):
        with open(ruta_archivo, "rb") as f:
            b64 = base64.b64encode(f.read()).decode()
        ruta_lower = ruta_archivo.lower()
        if ruta_lower.endswith(".png"):
            ext = "png"
        elif ruta_lower.endswith(".webp"):
            ext = "webp"
        else:
            ext = "jpeg"
        return f"data:image/{ext};base64,{b64}"
    return url_respaldo

# ==========================================
# DISEÑO VISUAL PRO (DARK + NEÓN + CONFIANZA)
# ==========================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;900&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background-color: #030712;
        background-image: 
            radial-gradient(at 0% 0%, rgba(14, 165, 233, 0.18) 0px, transparent 50%),
            radial-gradient(at 100% 0%, rgba(99, 102, 241, 0.18) 0px, transparent 50%),
            radial-gradient(at 50% 100%, rgba(6, 182, 212, 0.12) 0px, transparent 50%);
        color: #f8fafc;
    }

    .top-bar {
        background: linear-gradient(90deg, #0284c7 0%, #2563eb 50%, #4f46e5 100%);
        color: #ffffff;
        padding: 14px 20px;
        border-radius: 12px;
        text-align: center;
        font-weight: 700;
        font-size: 0.98rem;
        margin-bottom: 24px;
        border: 1px solid rgba(255, 255, 255, 0.2);
        box-shadow: 0 10px 30px -5px rgba(37, 99, 235, 0.5);
    }

    .hero-badge {
        display: inline-block;
        background: rgba(56, 189, 248, 0.15);
        border: 1px solid rgba(56, 189, 248, 0.4);
        color: #38bdf8;
        padding: 6px 14px;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 10px;
    }
    .hero-title {
        font-size: 2.7rem;
        font-weight: 900;
        line-height: 1.15;
        background: linear-gradient(135deg, #ffffff 30%, #38bdf8 70%, #818cf8 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 10px;
    }
    .hero-sub {
        color: #cbd5e1;
        font-size: 1.08rem;
        max-width: 820px;
        line-height: 1.6;
        margin-bottom: 20px;
    }

    .trust-card {
        background: rgba(15, 23, 42, 0.78);
        border: 1px solid rgba(148, 163, 184, 0.18);
        border-radius: 14px;
        padding: 15px;
        text-align: center;
        margin-bottom: 18px;
    }
    .trust-num {
        font-size: 1.35rem;
        font-weight: 900;
        color: #38bdf8;
    }
    .trust-label {
        font-size: 0.84rem;
        color: #94a3b8;
        margin-top: 2px;
    }

    .curso-card {
        background: linear-gradient(180deg, rgba(30, 41, 59, 0.9) 0%, rgba(15, 23, 42, 0.96) 100%);
        border: 1px solid rgba(56, 189, 248, 0.3);
        border-radius: 18px;
        overflow: hidden;
        margin-bottom: 10px;
        box-shadow: 0 12px 32px rgba(0, 0, 0, 0.4);
        transition: transform 0.2s ease, border-color 0.2s ease;
    }
    .curso-card:hover {
        transform: translateY(-4px);
        border-color: #38bdf8;
    }
    .curso-img {
        width: 100%;
        height: 220px;
        object-fit: cover;
        border-bottom: 2px solid rgba(56, 189, 248, 0.35);
    }
    .curso-body {
        padding: 20px;
    }
    .curso-tag {
        display: inline-block;
        background: rgba(16, 185, 129, 0.18);
        color: #34d399;
        border: 1px solid rgba(52, 211, 153, 0.4);
        padding: 3px 10px;
        border-radius: 8px;
        font-size: 0.74rem;
        font-weight: 700;
        margin-bottom: 8px;
    }
    .precio-box {
        background: rgba(2, 6, 23, 0.65);
        border: 1px solid rgba(56, 189, 248, 0.22);
        border-radius: 12px;
        padding: 12px 15px;
        margin-top: 12px;
    }
    .precio-hoy {
        color: #38bdf8;
        font-size: 1.45rem;
        font-weight: 900;
    }
    .precio-antes {
        color: #64748b;
        text-decoration: line-through;
        font-size: 0.9rem;
        margin-left: 10px;
    }

    .horario-card {
        background: rgba(15, 23, 42, 0.85);
        border: 1px solid rgba(99, 102, 241, 0.35);
        border-radius: 14px;
        padding: 18px;
        text-align: center;
        margin-bottom: 12px;
    }
    .horario-titulo {
        color: #818cf8;
        font-weight: 800;
        font-size: 1.05rem;
        margin-bottom: 6px;
    }
    .horario-hora {
        color: #f8fafc;
        font-size: 1.15rem;
        font-weight: 700;
    }
    .horario-desc {
        color: #94a3b8;
        font-size: 0.84rem;
        margin-top: 4px;
    }

    .garantia-box {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.12), rgba(6, 182, 212, 0.12));
        border: 1px solid rgba(52, 211, 153, 0.35);
        border-radius: 14px;
        padding: 18px;
        margin-top: 10px;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# CATÁLOGO DE CURSOS (FOTOS + REQUISITOS + PRECIOS)
# ==========================================
CURSOS = {
    "🧊 Diseño e Impresión 3D": {
        "tag": "DESDE 11 AÑOS • PROYECTO FINAL PARA LLEVAR",
        "img": cargar_img_html("impresion3d.jpg", "https://images.unsplash.com/photo-1631541909061-71e349d1f203?auto=format&fit=crop&w=900&q=80"),
        "resumen": "Modela tus propias creaciones en 3D desde cero y míralas cobrar vida en nuestras impresoras.",
        "precio_mes": "S/ 150 / mes",
        "precio_normal": "S/ 210 + Matrícula",
        "edad_min": 11,
        "beneficios": [
            "Modelado 3D full práctico: personajes, llaveros, piezas y prototipos.",
            "Frecuencia: 2 veces por semana (1 h 30 min por clase).",
            "Materiales de impresión (filamentos) incluidos en la mensualidad.",
            "Proyecto Final: Diseñas e imprimes tu propio prototipo completo y te lo llevas a casa."
        ],
        "requisitos": "Edad mínima: 11 años a más. Obligatorio contar con laptop propia (con mouse externo) para diseñar."
    },
    "🧠 Inteligencia Artificial": {
        "tag": "TENDENCIA 2027 • PROYECTO FINAL PARA LLEVAR",
        "img": cargar_img_html("ia.jpg", "https://images.unsplash.com/photo-1677442136019-21780ecad995?auto=format&fit=crop&w=900&q=80"),
        "resumen": "Domina herramientas de IA generativa, creación de asistentes y automatización creativa.",
        "precio_mes": "S/ 230 / mes",
        "precio_normal": "S/ 290 + Matrícula",
        "edad_min": 9,
        "beneficios": [
            "Ingeniería de prompts, creación de contenido inteligente y bots útiles.",
            "Frecuencia: 2 veces por semana (1 h 30 min por clase, full práctica).",
            "Guías digitales y recursos de clase incluidos en tu mensualidad.",
            "Proyecto Final: Creas tu propia solución con IA y te la llevas lista y funcionando."
        ],
        "requisitos": "Edad mínima: 9 a 10 años a más. Laptop o PC con conexión estable a internet."
    },
    "🤖 Robótica Aplicada": {
        "tag": "¡TE LLEVAS UN ROBOT CADA MES!",
        "img": cargar_img_html("robotica.jpg", "https://images.unsplash.com/photo-1581092160607-ee22621dd758?auto=format&fit=crop&w=900&q=80"),
        "resumen": "Construye, cablea y programa circuitos reales. Cada mes armas y te llevas tu propio robot.",
        "precio_mes": "S/ 280 / mes",
        "precio_normal": "S/ 350 + Matrícula",
        "edad_min": 9,
        "beneficios": [
            "¡Te llevas un robot funcional propio cada mes a tu casa!",
            "Frecuencia: 2 veces por semana (1 h 30 min por clase, 100% práctico).",
            "Todos los kits electrónicos, placas, cables y sensores incluidos en la mensualidad.",
            "Proyecto Final: Exhibición de tu robot autónomo y te lo llevas a casa."
        ],
        "requisitos": "Edad mínima: 9 a 10 años a más. No se requiere experiencia previa."
    },
    "🐍 Programación en Python": {
        "tag": "NIVEL AVANZADO • PROYECTO FINAL PARA LLEVAR",
        "img": cargar_img_html("python.jpg", "https://images.unsplash.com/photo-1555066931-4365d14bab8c?auto=format&fit=crop&w=900&q=80"),
        "resumen": "Aprende el lenguaje de programación más demandado del mundo creando videojuegos y aplicaciones reales.",
        "precio_mes": "S/ 320 / mes",
        "precio_normal": "S/ 390 + Matrícula",
        "edad_min": 9,
        "beneficios": [
            "Lógica real de programación, desarrollo de videojuegos, apps y automatización.",
            "Frecuencia: 2 veces por semana (1 h 30 min por clase, full práctica).",
            "Entornos configurados y material práctico incluidos en la mensualidad.",
            "Proyecto Final: Desarrollas tu propio software o videojuego funcional y te lo llevas."
        ],
        "requisitos": "Edad mínima: 9 a 10 años a más. Laptop o PC con internet (Windows o Mac)."
    }
}

# ==========================================
# BASE DE DATOS LOCAL
# ==========================================
def guardar_registro(datos: dict):
    df_nuevo = pd.DataFrame([datos])
    if os.path.exists(ARCHIVO_DB):
        df_nuevo.to_csv(ARCHIVO_DB, mode="a", header=False, index=False)
    else:
        df_nuevo.to_csv(ARCHIVO_DB, mode="w", header=True, index=False)

def cargar_registros() -> pd.DataFrame:
    if os.path.exists(ARCHIVO_DB):
        return pd.read_csv(ARCHIVO_DB)
    return pd.DataFrame(columns=["Fecha", "Alumno", "Edad", "WhatsApp", "Curso", "Turno", "Opcion", "Red_Social"])

# ==========================================
# 1. BARRA DE URGENCIA Y HERO CON LOGO
# ==========================================
st.markdown(
    f'<div class="top-bar">🔥 {NOMBRE_ACADEMIA.upper()} • PROMO PREVENTA VERANO 2027: Separa tu vacante HOY con solo S/ 19.90 y te EXONERAMOS la matrícula. Desde el 1 de enero se cobrará matrícula regular.</div>',
    unsafe_allow_html=True
)

col_logo, col_hero = st.columns([1, 3.2])
with col_logo:
    if os.path.exists(ARCHIVO_LOGO):
        logo_b64 = cargar_img_html(ARCHIVO_LOGO, "")
        st.markdown(
            f'<img src="{logo_b64}" style="width:100%; max-width:210px; border-radius:16px; border:2px solid rgba(56,189,248,0.4); box-shadow:0 8px 25px rgba(0,0,0,0.6); display:block; margin:0 auto;">',
            unsafe_allow_html=True
        )
with col_hero:
    st.markdown(f'<div class="hero-badge">🤖 {NOMBRE_ACADEMIA} • Clases Full Prácticas (2x semana)</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="hero-title">{NOMBRE_ACADEMIA}: Formación Tecnológica Real</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="hero-sub">Aprender haciendo desde el día 1. Todos los cursos incluyen <b>materiales en la mensualidad</b> y un <b>Proyecto Final que se llevan a casa</b>. En Robótica, cada alumno <b>se lleva un robot propio cada mes</b>.</div>',
        unsafe_allow_html=True
    )

st.write("")

# ==========================================
# 2. PILARES DE CONFIANZA
# ==========================================
t1, t2, t3, t4 = st.columns(4)
with t1:
    st.markdown('<div class="trust-card"><div class="trust-num">2x Semana</div><div class="trust-label">1 h 30 min cada clase</div></div>', unsafe_allow_html=True)
with t2:
    st.markdown('<div class="trust-card"><div class="trust-num">Full Práctica</div><div class="trust-label">Cero teoría aburrida</div></div>', unsafe_allow_html=True)
with t3:
    st.markdown('<div class="trust-card"><div class="trust-num">Matrícula S/ 0</div><div class="trust-label">Reservando hoy con S/ 19.90</div></div>', unsafe_allow_html=True)
with t4:
    st.markdown('<div class="trust-card"><div class="trust-num">Proyecto Final</div><div class="trust-label">Todos lo terminan y se lo llevan</div></div>', unsafe_allow_html=True)

st.write("")

# ==========================================
# 3. CATÁLOGO CON IMÁGENES LLAMATIVAS
# ==========================================
st.subheader("🚀 Elige tu curso y revisa la mensualidad")
cols = st.columns(2)

for i, (nombre_curso, detalle) in enumerate(CURSOS.items()):
    with cols[i % 2]:
        st.markdown(f"""
        <div class="curso-card">
            <img src="{detalle['img']}" class="curso-img" alt="{nombre_curso}">
            <div class="curso-body">
                <span class="curso-tag">{detalle['tag']}</span>
                <h3 style="margin: 2px 0 8px 0;">{nombre_curso}</h3>
                <p style="color:#cbd5e1; font-size:0.94rem; margin-bottom:10px;">{detalle['resumen']}</p>
                <div class="precio-box">
                    <span style="font-size:0.8rem; color:#94a3b8; display:block;">Mensualidad (incluye materiales):</span>
                    <span class="precio-hoy">{detalle['precio_mes']}</span>
                    <span class="precio-antes">{detalle['precio_normal']}</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        with st.expander(f"📋 Ver beneficios, proyecto final y requisitos — {nombre_curso.split(' ', 1)[1]}"):
            st.markdown("**✨ Beneficios del curso:**")
            for b in detalle["beneficios"]:
                st.markdown(f"✅ {b}")
            st.markdown(f"**🛠️ Requisitos:** {detalle['requisitos']}")

st.divider()

# ==========================================
# 4. EJEMPLO DE HORARIOS (2 VECES X SEMANA)
# ==========================================
st.subheader("🗓️ Horarios Disponibles (2 veces por semana • 1 h 30 min cada clase)")
st.caption("Cada alumno asiste dos días a la semana en sesiones de 90 minutos 100% prácticas. Puedes elegir tu turno al confirmar por WhatsApp:")

h1, h2, h3 = st.columns(3)
with h1:
    st.markdown("""
    <div class="horario-card">
        <div class="horario-titulo">☀️ Turno Mañana (Lun y Mié)</div>
        <div class="horario-hora">9:30 AM – 11:00 AM</div>
        <div class="horario-desc">1 h 30 min por clase • Full práctica</div>
    </div>
    """, unsafe_allow_html=True)
with h2:
    st.markdown("""
    <div class="horario-card">
        <div class="horario-titulo">🌤️ Turno Tarde (Mar y Jue)</div>
        <div class="horario-hora">3:30 PM – 5:00 PM</div>
        <div class="horario-desc">1 h 30 min por clase • Full práctica</div>
    </div>
    """, unsafe_allow_html=True)
with h3:
    st.markdown("""
    <div class="horario-card">
        <div class="horario-titulo">🔥 Turno Sabatino (Sáb)</div>
        <div class="horario-hora">9:00 AM – 12:00 PM</div>
        <div class="horario-desc">Doble sesión de 1 h 30 min • Full práctica</div>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# ==========================================
# 5. FORMULARIO DE RESERVA / MATRÍCULA
# ==========================================
col_form, col_info = st.columns([1.4, 1])

with col_form:
    st.subheader("🎯 Separa tu vacante hoy y exonera tu matrícula")
    st.caption("Completa tus datos para bloquear el beneficio antes del 1 de enero.")

    with st.form("formulario_matricula", clear_on_submit=False):
        nombre = st.text_input("Nombre y Apellido del alumno *", placeholder="Ej. Camila Torres")
        c_sub1, c_sub2 = st.columns(2)
        with c_sub1:
            edad = st.number_input("Edad del alumno *", min_value=9, max_value=99, value=11, step=1)
        with c_sub2:
            celular = st.text_input("WhatsApp de contacto *", placeholder="Ej. 987654321")

        curso_sel = st.selectbox("Selecciona el curso *", list(CURSOS.keys()))
        turno_sel = st.selectbox(
            "Horario referencial preferido *",
            [
                "Lunes y Miércoles (9:30 AM – 11:00 AM)",
                "Martes y Jueves (3:30 PM – 5:00 PM)",
                "Sábados intensivo (9:00 AM – 12:00 PM)",
                "A coordinar por WhatsApp"
            ]
        )
        opcion_sel = st.radio(
            "Elige tu opción de ingreso *",
            [
                "🔒 Separar vacante HOY con S/ 19.90 (Exonera matrícula + materiales incluidos)",
                "⚡ Matricularme ya (Pago completo del 1er mes + matrícula S/ 0)"
            ]
        )
        red_social = st.selectbox("¿Dónde nos viste?", ["TikTok", "Instagram", "Facebook", "Recomendación / Otro"])

        boton_enviar = st.form_submit_button("🚀 ASEGURAR MI VACANTE Y EXONERAR MATRÍCULA", use_container_width=True)

with col_info:
    st.subheader("🛡️ Garantía y Beneficio Preventa")
    st.markdown("""
    <div class="garantia-box">
        <p style="font-weight:700; color:#34d399; font-size:1.05rem;">Al reservar hoy con S/ 19.90:</p>
        <ul style="color:#e2e8f0; font-size:0.93rem; padding-left:18px;">
            <li><b>Matrícula 100% exonerada:</b> No pagas derecho de matrícula regular.</li>
            <li><b>Materiales incluidos:</b> Cada mensualidad ya cubre los materiales de clase.</li>
            <li><b>Proyecto Final para llevar:</b> En los 4 cursos terminas tu proyecto y te lo llevas.</li>
            <li><b>Atención personalizada:</b> Confirmamos tu horario exacto por WhatsApp apenas envíes tu captura.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

if boton_enviar:
    if not nombre.strip() or not celular.strip():
        st.error("⚠️ Por favor escribe el **Nombre del alumno** y un **WhatsApp** válido.")
    elif curso_sel == "🧊 Diseño e Impresión 3D" and edad < 11:
        st.error("⚠️ Para el curso de **Diseño e Impresión 3D** la edad mínima es de **11 años**.")
    else:
        tipo_corto = "Reserva S/ 19.90 (Exonera Matrícula)" if "Separar" in opcion_sel else "Matrícula Directa Preventa"
        guardar_registro({
            "Fecha": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "Alumno": nombre.strip(),
            "Edad": edad,
            "WhatsApp": celular.strip(),
            "Curso": curso_sel,
            "Turno": turno_sel,
            "Opcion": tipo_corto,
            "Red_Social": red_social
        })

        st.balloons()
        st.success(f"🎉 ¡Excelente, **{nombre}**! Tu cupo en **{NOMBRE_ACADEMIA}** para **{curso_sel}** ({CURSOS[curso_sel]['precio_mes']}) está pre-reservado con matrícula exonerada.")

        c_pago1, c_pago2 = st.columns([2, 1])
        with c_pago1:
            monto_texto = "S/ 19.90 (Reserva)" if "Separar" in opcion_sel else f"{CURSOS[curso_sel]['precio_mes']} (1er Mes)"
            st.info(
                f"📲 **Paso final para validar tu vacante:**\n\n"
                f"1. Realiza tu Yape o Plin de **{monto_texto}** al **{NUMERO_WHATSAPP[2:]}**.\n"
                f"2. Titular: **{NOMBRE_TITULAR_YAPE}**.\n"
                f"3. Presiona el botón verde para enviarnos tu comprobante por WhatsApp."
            )
            mensaje_wa = urllib.parse.quote(
                f"Hola {NOMBRE_ACADEMIA}! Soy *{nombre}* ({edad} años). Me registré en la web para *{tipo_corto}* en *{curso_sel}* (Turno: {turno_sel}). Aquí envío mi comprobante:"
            )
            st.link_button(
                "🟢 ENVIAR COMPROBANTE POR WHATSAPP AHORA",
                f"https://wa.me/{NUMERO_WHATSAPP}?text={mensaje_wa}",
                type="primary",
                use_container_width=True
            )
        with c_pago2:
            if os.path.exists(ARCHIVO_QR):
                st.image(ARCHIVO_QR, caption="Escanea con Yape o Plin", width=190)

# ==========================================
# 6. PANEL PRIVADO DE ADMINISTRACIÓN
# ==========================================
st.write("")
st.write("")
with st.expander("🔐 Acceso Administrador (Solo personal autorizado)"):
    clave = st.text_input("Contraseña:", type="password")
    if clave == CLAVE_ADMIN:
        st.success("Panel desbloqueado")
        df_alumnos = cargar_registros()

        if df_alumnos.empty:
            st.warning("Aún no hay registros.")
        else:
            st.metric("Total de alumnos registrados", len(df_alumnos))
            st.dataframe(df_alumnos, use_container_width=True)

            buffer = io.BytesIO()
            with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
                df_alumnos.to_excel(writer, index=False, sheet_name="Inscritos")

            st.download_button(
                label="📥 Descargar Reporte en Excel (.xlsx)",
                data=buffer.getvalue(),
                file_name=f"pershing_robots_{datetime.now().strftime('%Y%m%d')}.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                type="primary"
            )
    elif clave != "":
        st.error("Contraseña incorrecta.")
