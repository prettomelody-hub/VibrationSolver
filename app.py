import streamlit as st

# ==========================================
# IMPORTACIÓN DE MÓDULOS
# ==========================================

from modules.free_vibration.sdof import mostrar_sdof
from modules.discrete_systems.ndof import mostrar_ndof
from modules.continuous_media.string import mostrar_cuerda

# ==========================================
# CONFIGURACIÓN GENERAL
# ==========================================

st.set_page_config(
    page_title="Vibration Solver",
    layout="wide"
)

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("⚙️ Vibration Solver")

categoria = st.sidebar.selectbox(
    "Seleccionar categoría",
    [
        "Inicio",
        "Vibración Libre",
        "Sistemas Discretos",
        "Medios Continuos"
    ]
)

# ==========================================
# INICIO
# ==========================================

if categoria == "Inicio":

    st.title("Vibration Solver")

    st.markdown("""
    ## Plataforma de Vibraciones Mecánicas

    Esta aplicación permite:

    ✅ Resolver vibración libre

    ✅ Resolver sistemas discretos de múltiples grados de libertad

    ✅ Analizar cuerdas vibrantes

    ✅ Mostrar desarrollo matemático paso a paso

    ✅ Visualizar modos de vibración

    ✅ Mostrar teoría y resultados
    """)

# ==========================================
# VIBRACIÓN LIBRE
# ==========================================

elif categoria == "Vibración Libre":

    opcion = st.sidebar.radio(
        "Módulos",
        [
            "Sistema 1 GDL"
        ]
    )

    if opcion == "Sistema 1 GDL":
        mostrar_sdof()

# ==========================================
# SISTEMAS DISCRETOS
# ==========================================

elif categoria == "Sistemas Discretos":

    opcion = st.sidebar.radio(
        "Módulos",
        [
            "Sistema N GDL"
        ]
    )

    if opcion == "Sistema N GDL":
        mostrar_ndof()

# ==========================================
# MEDIOS CONTINUOS
# ==========================================

elif categoria == "Medios Continuos":

    opcion = st.sidebar.radio(
        "Módulos",
        [
            "Cuerda Vibrante"
        ]
    )

    if opcion == "Cuerda Vibrante":
        mostrar_cuerda()