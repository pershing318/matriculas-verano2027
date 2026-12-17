import streamlit as st
import pandas as pd
from datetime import datetime
import os
import io
import urllib.parse

# ==========================================
# CONFIGURACIÓN GENERAL (EDITABLE)
# ==========================================
NUMERO_WHATSAPP = "51999888777"  # 51 + número de celular de tu compañero
NOMBRE_TITULAR_YAPE = "Juan Pérez (Academia Tech)"
CLAVE_ADMIN = "tech2027"         # Contraseña para ver los inscritos y bajar Excel
ARCHIVO_DB = "base_datos_alumnos.csv"

st.set_page_config(
    page_title="Academia Tech | Matrículas Verano 2027",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# ESTILOS VISUALES TECNOLÓGICOS (DARK + NEÓN)
# ==========================================
st.markdown("""
<style>
    .stApp {
        background: radial-gradient(circle at top right, #0f172a, #050811);
        color: #f8fafc;
    }
    .banner-alerta {
        background: linear-gradient(90deg, #06b6d4 0%, #3b82f6 50%, #8b5cf6 100%);
        color: #ffffff;
        padding: 15px 20px;
        border-radius: 12px;
        text-align: center;
        font-weight: 700;
        font-size: 1.05rem;
        margin-bottom: 25px;
        box-shadow: 0 4px 25px rgba(6, 182, 212, 0.35);
    }
    .hero-title {
        font-size: 2.6rem;
        font-weight: 900;
        background: linear-gradient(90deg, #38bdf8, #818cf8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 5px;
    }
    .curso-box {
        background: rgba(30, 41, 59, 0.75);
        border: 1px solid rgba(56, 189, 248, 0.25);
        border-radius: 16px;
        padding: 22px;
        margin-bottom: 12px;
        backdrop-filter: blur(10px);
    }
    .precio-hoy {
        color: #38bdf8;
        font-size: 1.35rem;
        font-weight: 800;
    }
    .precio-antes {
        color: #94a3b8;
        text-decoration: line-through;
        font-size: 0.92rem;
        margin-left: 8px;
    }
    .badge-incluye {
        display: inline-block;
        background: rgba(16, 185, 129, 0.18);
        color: #34d399;
        border: 1px solid rgba(52, 211, 153, 0.4);
        padding: 3px 10px;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        margin-top: 6px;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# CATÁLOGO DE LOS 4 CURSOS (ESCALA DE PRECIOS)
# ==========================================
CURSOS = {
    "🧊 Diseño e Impresión 3D": {
        "resumen": "Diseña tus propias piezas en 3D y míralas cobrar vida en una impresora real.",
        "precio_preventa": "S/ 185 / mes",
        "precio_normal": "S/ 240 + Matrícula",
        "beneficios": [
            "Modelado 3D desde cero: personajes, llaveros y piezas funcionales.",
            "Materiales (filamentos) ya incluidos dentro de tu pensión mensual.",
            "Proyecto Final: Diseñas e imprimes tu propio prototipo completo para llevártelo a casa."
        ],
        "requisitos": "Edad mínima: 9 a 10 años en adelante. Laptop con mouse externo (indispensable para modelar)."
    },
    "🐍 Programación en Python": {
        "resumen": "Aprende el lenguaje de programación más usado del mundo desde cero hasta crear tus propias apps.",
        "precio_preventa": "S/ 195 / mes",
        "precio_normal": "S/ 250 + Matrícula",
        "beneficios": [
            "Lógica de programación real, videojuegos básicos y automatización.",
            "Guías digitales, entornos configurados y materiales de clase incluidos en la pensión.",
            "Proyecto Final: Presentación de tu propio software o juego funcional creado por ti."
        ],
        "requisitos": "Edad mínima: 9 a 10 años en adelante. Laptop o PC con internet (Windows o Mac)."
    },
    "🧠 Inteligencia Artificial": {
        "resumen": "Domina herramientas de IA generativa, creación de asistentes y automatización creativa.",
        "precio_preventa": "S/ 210 / mes",
        "precio_normal": "S/ 270 + Matrícula",
        "beneficios": [
            "Ingeniería de prompts, generación de contenido inteligente y creación de bots.",
            "Acceso a plataformas, herramientas de práctica y materiales incluidos en la pensión.",
            "Proyecto Final: Creación y exposición de tu propio asistente o solución con IA."
        ],
        "requisitos": "Edad mínima: 9 a 10 años en adelante. Laptop o PC con conexión estable a internet."
    },
    "🤖 Robótica Aplicada": {
        "resumen": "Construye, cablea y programa circuitos reales. ¡Te llevas un robot funcional cada mes!",
        "precio_preventa": "S/ 230 / mes",
        "precio_normal": "S/ 290 + Matrícula",
        "beneficios": [
            "¡Te llevas un robot propio cada mes! Armado de proyectos físicos paso a paso.",
            "Todos los kits, sensores y materiales electrónicos incluidos en tu pensión.",
            "Proyecto Final: Exhibición y demostración en vivo de tu robot autónomo."
        ],
        "requisitos": "Edad mínima: 9 a 10 años en adelante. Cero experiencia previa requerida."
    }
}

# ==========================================
# FUNCIONES DE BASE DE DATOS (CSV / EXCEL)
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
    return pd.DataFrame(columns=["Fecha", "Alumno", "WhatsApp", "Curso", "Opcion", "Red_Social"])

# ==========================================
# INTERFAZ PRINCIPAL (VISTA DEL ALUMNO)
# ==========================================
st.markdown(
    '<div class="banner-alerta">🔥 PROMO PREVENTA: Separa tu vacante HOY con solo S/ 23.90 y te EXONERAMOS la matrícula (Materiales incluidos en la pensión). Desde el 1 de enero se cobrará matrícula regular.</div>',
    unsafe_allow_html=True
)

st.markdown('<div class="hero-title">🚀 ACADEMIA TECH & INNOVACIÓN</div>', unsafe_allow_html=True)
st.markdown("Programas prácticos desde **9 a 10 años en adelante**. Elige tu curso, revisa los beneficios y congela tu cupo antes del **1 de enero**.")

st.write("")

# Mostrar los 4 cursos en 2 filas de 2 tarjetas
cols = st.columns(2)
for i, (nombre_curso, detalle) in enumerate(CURSOS.items()):
    with cols[i % 2]:
        st.markdown(f"""
        <div class="curso-box">
            <h3>{nombre_curso}</h3>
            <p style="color:#cbd5e1; font-size:0.95rem;">{detalle['resumen']}</p>
            <div>
                <span class="precio-hoy">Pensión: {detalle['precio_preventa']}</span>
                <span class="precio-antes">{detalle['precio_normal']}</span>
            </div>
            <div class="badge-incluye">✓ Incluye materiales + Proyecto Final + Matrícula S/ 0 reservando hoy</div>
        </div>
        """, unsafe_allow_html=True)

        with st.expander(f"📋 Ver beneficios, proyecto final y requisitos — {nombre_curso.split(' ', 1)[1]}"):
            st.markdown("**✨ Beneficios del programa:**")
            for b in detalle["beneficios"]:
                st.markdown(f"- {b}")
            st.markdown(f"**🛠️ Requisitos:** {detalle['requisitos']}")

st.divider()

# ==========================================
# FORMULARIO DE MATRÍCULA / SEPARACIÓN
# ==========================================
st.subheader("🎯 Reserva tu vacante con S/ 23.90 o matricúlate ahora")
st.caption("Al separar hoy tu cupo quedas exonerado del pago de matrícula y aseguras tus materiales incluidos.")

with st.form("formulario_matricula", clear_on_submit=False):
    col_a, col_b = st.columns(2)
    with col_a:
        nombre = st.text_input("Nombre y Apellido del alumno *", placeholder="Ej. Mateo Rojas")
        celular = st.text_input("Número de WhatsApp (Padre o Alumno) *", placeholder="Ej. 987654321")
    with col_b:
        curso_sel = st.selectbox("Curso de interés *", list(CURSOS.keys()))
        opcion_sel = st.radio(
            "Elige tu modalidad de ingreso *",
            [
                "🔒 Separar vacante HOY con S/ 23.90 (Exonera matrícula + materiales en pensión)",
                "⚡ Matricularme ya (Pago completo de 1er mes + matrícula S/ 0)"
            ]
        )
    red_social = st.selectbox("¿Por dónde nos viste?", ["TikTok", "Instagram", "Facebook", "Recomendación / Otro"])

    boton_enviar = st.form_submit_button("✅ ASEGURAR MI VACANTE Y EXONERAR MATRÍCULA", use_container_width=True)

if boton_enviar:
    if not nombre.strip() or not celular.strip():
        st.error("⚠️ Por favor ingresa el **Nombre** y **WhatsApp** para guardar el beneficio.")
    else:
        tipo_corto = "Reserva S/ 23.90 (Exonera Matrícula)" if "Separar" in opcion_sel else "Matrícula Directa Preventa"
        guardar_registro({
            "Fecha": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "Alumno": nombre.strip(),
            "WhatsApp": celular.strip(),
            "Curso": curso_sel,
            "Opcion": tipo_corto,
            "Red_Social": red_social
        })

        st.success(f"🎉 ¡Vacante pre-registrada para **{nombre}** en **{curso_sel}**! Matrícula exonerada.")

        # Bloque de pago Yape/Plin y botón directo a WhatsApp
        c_pago1, c_pago2 = st.columns([2, 1])
        with c_pago1:
            monto_texto = "S/ 23.90 (Reserva)" if "Separar" in opcion_sel else f"{CURSOS[curso_sel]['precio_preventa']} (Pensión completa)"
            st.info(
                f"📲 **Último paso para activar tu exoneración de matrícula:**\n\n"
                f"1. Yapea o Plinea **{monto_texto}** al **{NUMERO_WHATSAPP[2:]}**.\n"
                f"2. Titular: **{NOMBRE_TITULAR_YAPE}**.\n"
                f"3. Envíanos tu captura haciendo clic en el botón verde de abajo."
            )
            mensaje_wa = urllib.parse.quote(
                f"Hola! Soy *{nombre}*. Acabo de registrarme en la web para *{tipo_corto}* en el curso de *{curso_sel}*. Aquí envío mi constancia de pago:"
            )
            st.link_button(
                "🟢 ENVIAR CONSTANCIA POR WHATSAPP",
                f"https://wa.me/{NUMERO_WHATSAPP}?text={mensaje_wa}",
                type="primary",
                use_container_width=True
            )
        with c_pago2:
            if os.path.exists("qr_yape.png"):
                st.image("qr_yape.png", caption="Escanea para pagar con Yape/Plin", width=180)

# ==========================================
# PANEL PRIVADO PARA TU COMPAÑERO (ADMIN)
# ==========================================
st.write("")
st.write("")
with st.expander("🔐 Acceso Administrador (Solo personal autorizado)"):
    clave = st.text_input("Ingresa la contraseña de administrador:", type="password")
    if clave == CLAVE_ADMIN:
        st.success("Acceso concedido")
        df_alumnos = cargar_registros()

        if df_alumnos.empty:
            st.warning("Aún no hay alumnos registrados.")
        else:
            st.metric("Total de inscritos / reservas", len(df_alumnos))
            st.dataframe(df_alumnos, use_container_width=True)

            buffer = io.BytesIO()
            with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
                df_alumnos.to_excel(writer, index=False, sheet_name="Inscritos")

            st.download_button(
                label="📥 Descargar Lista en Excel (.xlsx)",
                data=buffer.getvalue(),
                file_name=f"matriculas_{datetime.now().strftime('%Y%m%d')}.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                type="primary"
            )
    elif clave != "":
        st.error("Contraseña incorrecta.")