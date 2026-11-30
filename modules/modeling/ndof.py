import streamlit as st
import numpy as np
from scipy.linalg import eig
import pandas as pd
import plotly.graph_objects as go


def mostrar_ndof():

    st.title("Sistemas Discretos N GDL")

    # ======================================
    # ENTRADAS
    # ======================================

    n = st.number_input(
        "Número de masas",
        min_value=2,
        max_value=10,
        value=2,
        step=1
    )

    n = int(n)

    masas = []
    resortes = []

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Masas")

        for i in range(n):

            masa = st.number_input(
                f"m{i+1} (kg)",
                min_value=0.001,
                value=10.0,
                key=f"masa_{i}"
            )

            masas.append(masa)

    with col2:

        st.subheader("Resortes")

        for i in range(n + 1):

            resorte = st.number_input(
                f"k{i+1} (N/m)",
                min_value=0.001,
                value=1000.0,
                key=f"resorte_{i}"
            )

            resortes.append(resorte)

    calcular = st.button("Calcular Sistema")

    if not calcular:
        return

    # ======================================
    # MATRIZ DE MASA
    # ======================================

    M = np.diag(masas)

    # ======================================
    # MATRIZ DE RIGIDEZ
    # ======================================

    K = np.zeros((n, n))

    for i in range(n):

        K[i, i] = resortes[i] + resortes[i + 1]

    for i in range(n - 1):

        K[i, i + 1] = -resortes[i + 1]
        K[i + 1, i] = -resortes[i + 1]

    # ======================================
    # EIGENVALORES
    # ======================================

    valores, vectores = eig(
        np.linalg.inv(M) @ K
    )

    valores = np.real(valores)

    omega = np.sqrt(valores)

    frecuencia_hz = omega / (2 * np.pi)

    # ======================================
    # PESTAÑAS
    # ======================================

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "📖 Teoría",
            "🧮 Desarrollo",
            "📊 Resultados",
            "🎬 Visualización"
        ]
    )

    # ======================================
    # TEORÍA
    # ======================================

    with tab1:

        st.subheader("Modelo Matemático")

        st.latex(r"M\ddot{x}+Kx=0")

        st.write(
            """
            Los sistemas discretos de múltiples grados de libertad
            se representan mediante:

            - M = matriz de masa
            - K = matriz de rigidez

            Las frecuencias naturales se obtienen resolviendo:

            det(K−λM)=0
            """
        )

    # ======================================
    # DESARROLLO
    # ======================================

    with tab2:

        st.subheader("Paso 1: Matriz de Masa")

        st.dataframe(
            pd.DataFrame(M)
        )

        st.subheader("Paso 2: Matriz de Rigidez")

        st.dataframe(
            pd.DataFrame(K)
        )

        st.subheader("Paso 3: Problema Modal")

        st.latex(
            r"det(K-\lambda M)=0"
        )

        st.write(
            "Se calculan los autovalores λ y posteriormente las frecuencias naturales."
        )

    # ======================================
    # RESULTADOS
    # ======================================

    with tab3:

        tabla = []

        for i in range(n):

            tabla.append(
                {
                    "Modo": i + 1,
                    "ωn (rad/s)": round(float(omega[i]), 4),
                    "fn (Hz)": round(float(frecuencia_hz[i]), 4)
                }
            )

        st.subheader("Frecuencias Naturales")

        st.dataframe(
            pd.DataFrame(tabla),
            use_container_width=True
        )

        st.subheader("Matriz Modal Φ")

        st.dataframe(
            pd.DataFrame(vectores)
        )

    # ======================================
    # VISUALIZACIÓN
    # ======================================

    with tab4:

        modo = st.selectbox(
            "Seleccionar modo",
            [f"Modo {i+1}" for i in range(n)]
        )

        indice = int(
            modo.split(" ")[1]
        ) - 1

        phi = vectores[:, indice]

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=np.arange(1, n + 1),
                y=phi,
                mode="lines+markers",
                line=dict(width=4),
                marker=dict(size=12)
            )
        )

        fig.update_layout(
            title=modo,
            xaxis_title="Masa",
            yaxis_title="Amplitud Relativa",
            height=500
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )