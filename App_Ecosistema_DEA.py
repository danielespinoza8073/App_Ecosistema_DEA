# ==============================================================================
# MI HUB UNIVERSITARIO - SUITE DE 15 LIBRERÍAS EN STREAMLIT
# ==============================================================================
import io
import math
import sqlite3

import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from scipy import stats
import sympy as sp
import openpyxl
from fpdf import FPDF
import ezdxf
from shapely.geometry import box
from anastruct import SystemElements
from sklearn.linear_model import LinearRegression
import calendar
import html
from datetime import date, datetime
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

# ------------------------------------------------------------------------------
# CONFIGURACIÓN GENERAL Y MATERIAS DEL CICLO ACTUAL
# ------------------------------------------------------------------------------
st.set_page_config(
    page_title="Mi Hub Universitario (15 Librerías)",
    page_icon="🎓",
    layout="wide"
)

MIS_MATERIAS = [
    "Cálculo Diferencial",
    "Dinámica",
    "Liderazgo, Emprendimiento e Innovación",
    "Diseño Asistido por Computador",
    "Programación Orientada al Cálculo Científico",
    "Estadística",
]

DIAS_SEMANA = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]

st.title("🎓 Mi Hub Universitario")
st.caption("Asistente diario del estudiante de Ingeniería Civil — 15 complementos separados por pestañas")
st.markdown("**Creado por:** Daniel Espinoza Ávila")

# ------------------------------------------------------------------------------
# FUNCIÓN AUXILIAR: EXPLICACIÓN INTERNA PARA EL PROFESOR
# ------------------------------------------------------------------------------
def mostrar_motor(libreria: str, que_hace: str, procedimiento: str, codigo: str, latex: str = None):
    """Muestra un panel desplegable con el funcionamiento interno de la librería."""
    st.divider()
    with st.expander(f"🔎 ¿Qué está haciendo `{libreria}` internamente? (Ver explicación y código)"):
        st.markdown(f"**Rol de la librería:** {que_hace}")
        if latex:
            st.latex(latex)
        st.info(f"**Proceso paso a paso:** {procedimiento}")
        st.code(codigo, language="python")

# ------------------------------------------------------------------------------
# CREACIÓN DE LAS 15 PESTAÑAS OBLIGATORIAS
# ------------------------------------------------------------------------------
(
    tab1, tab2, tab3, tab4, tab5,
    tab6, tab7, tab8, tab9, tab10,
    tab11, tab12, tab13, tab14, tab15
) = st.tabs([
    "1. math",
    "2. numpy",
    "3. pandas",
    "4. matplotlib",
    "5. plotly",
    "6. scipy",
    "7. sympy",
    "8. openpyxl",
    "9. sqlite3",
    "10. fpdf2",
    "11. ezdxf",
    "12. shapely",
    "13. anastruct",
    "14. scikit-learn",
    "15. streamlit"
])

# ==============================================================================
# PESTAÑA 1: MATH (Calculadora de Aprobación 80 + 20 con base 10)
# ==============================================================================
with tab1:
    st.header("1. `math`: ¿Cuánto necesito en el Examen Final? (80 + 20 con Base 10)")
    st.markdown("Calcula la nota exacta que necesitas en tu examen final (sobre 20) respetando la base mínima de 10 y la nota de aprobación de 70.")

    c1, c2, c3, c4 = st.columns(4)
    nota_acumulada = c1.number_input("Nota acumulada actual (sobre 80):", min_value=0.0, max_value=80.0, value=54.0, step=1.0)
    valor_examen = c2.number_input("Valor del examen final (pts):", min_value=10.0, max_value=40.0, value=20.0, step=1.0)
    base_examen = c3.number_input("Base mínima del examen (pts):", min_value=0.0, max_value=20.0, value=10.0, step=1.0)
    nota_minima = c4.number_input("Nota mínima para aprobar:", min_value=50.0, max_value=100.0, value=70.0, step=1.0)

    faltante_por_suma = nota_minima - nota_acumulada
    nota_necesaria = max(base_examen, faltante_por_suma)
    nota_meta_entera = math.ceil(nota_necesaria)
    nota_max_posible = nota_acumulada + valor_examen

    m1, m2, m3 = st.columns(3)
    m1.metric("Te falta para sumar 70", f"{max(0.0, faltante_por_suma):.2f} pts")
    m2.metric("Nota Mínima en Examen Final", f"{nota_necesaria:.2f} / {valor_examen:.0f}")
    m3.metric("Meta Redondeada (math.ceil)", f"{nota_meta_entera} / {valor_examen:.0f}")

    if nota_necesaria > valor_examen:
        deficit = math.fabs(nota_minima - nota_max_posible)
        st.error(
            f"Con {nota_acumulada:.1f}/80, incluso sacando {valor_examen:.0f}/{valor_examen:.0f} llegarías a "
            f"{nota_max_posible:.1f}/100 (te faltarían {deficit:.2f} pts para 70). Toca prepararse para recuperación/supletorio."
        )
    elif faltante_por_suma <= base_examen:
        st.success(
            f"¡Vas muy bien! Por suma solo te faltaban {max(0.0, faltante_por_suma):.2f} pts para 70, "
            f"pero por reglamento debes sacar al menos la **base mínima de {base_examen:.0f}/{valor_examen:.0f}** en el final."
        )
    else:
        st.info(
            f"Necesitas sacar al menos **{nota_necesaria:.2f} / {valor_examen:.0f}** en el examen final "
            f"(con eso superas la base de {base_examen:.0f} y completas los {nota_minima:.0f} puntos)."
        )

    st.subheader("📐 Extra rápido: Diagonal y Ángulo (pantalla, cuaderno o rampa)")
    ca, cb = st.columns(2)
    base_cm = ca.number_input("Ancho / Base (cm):", min_value=1.0, value=34.5, step=0.5)
    alto_cm = cb.number_input("Alto / Altura (cm):", min_value=1.0, value=19.4, step=0.5)

    diagonal_cm = math.hypot(base_cm, alto_cm)
    diagonal_pulg = diagonal_cm / 2.54
    angulo_deg = math.degrees(math.atan2(alto_cm, base_cm))

    r1, r2, r3 = st.columns(3)
    r1.metric("Diagonal (cm)", f"{diagonal_cm:.2f} cm")
    r2.metric("Diagonal (pulgadas)", f"{diagonal_pulg:.1f}\"")
    r3.metric("Ángulo de inclinación", f"{angulo_deg:.1f}°")

    mostrar_motor(
        libreria="math",
        que_hace="Ejecuta redondeos al entero superior (ceil), valores absolutos (fabs), hipotenusas (hypot) y trigonometría en grados.",
        latex=rf"N_{{examen}} = \max\left({base_examen:.0f},\; {nota_minima:.0f} - {nota_acumulada:.1f}\right) = {nota_necesaria:.2f}",
        procedimiento=f"Compara lo faltante para 70 ({faltante_por_suma:.1f} pts) frente a la base obligatoria de {base_examen:.0f} pts y redondea con math.ceil().",
        codigo=f"""import math
faltante = {nota_minima} - {nota_acumulada}
nota_necesaria = max({base_examen}, faltante)
meta_entera = math.ceil(nota_necesaria)
diagonal = math.hypot({base_cm}, {alto_cm})"""
    )

# ==============================================================================
# PESTAÑA 2: NUMPY (Promedio Ponderado de tus 6 Materias Actuales)
# ==============================================================================
with tab2:
    st.header("2. `numpy`: Promedio Ponderado de tu Ciclo Actual")
    st.markdown("Tus 6 materias actuales ya están cargadas. Edita créditos y notas (o añade filas con `+`).")

    df_materias = pd.DataFrame({
        "Materia": MIS_MATERIAS,
        "Créditos": [4, 4, 2, 3, 3, 3],
        "Nota (0-100)": [78.0, 81.0, 90.0, 86.0, 88.0, 82.0]
    })

    df_mat_edit = st.data_editor(
        df_materias,
        num_rows="dynamic",
        use_container_width=True,
        key="editor_numpy_ciclo"
    ).dropna()

    if len(df_mat_edit) > 0 and df_mat_edit["Créditos"].sum() > 0:
        notas = df_mat_edit["Nota (0-100)"].to_numpy(dtype=float)
        creditos = df_mat_edit["Créditos"].to_numpy(dtype=float)

        promedio_pond = np.average(notas, weights=creditos)
        idx_max = int(np.argmax(notas))
        idx_min = int(np.argmin(notas))
        desviacion = np.std(notas)

        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Promedio Ponderado", f"{promedio_pond:.2f}")
        k2.metric("Mejor Nota", f"{notas[idx_max]:.1f}", delta=df_mat_edit.iloc[idx_max]["Materia"][:18])
        k3.metric("Nota a Reforzar", f"{notas[idx_min]:.1f}", delta=df_mat_edit.iloc[idx_min]["Materia"][:18], delta_color="inverse")
        k4.metric("Desviación Estándar", f"±{desviacion:.2f}")

        mostrar_motor(
            libreria="numpy",
            que_hace="Opera sobre arreglos numéricos para calcular promedio ponderado, índices de máximo/mínimo (argmax/argmin) y dispersión.",
            latex=rf"\bar{{x}}_w = \frac{{\sum (Nota_i \cdot Credito_i)}}{{\sum Credito_i}} = {promedio_pond:.2f}",
            procedimiento=f"Evalúa tus {len(notas)} materias ({int(np.sum(creditos))} créditos totales) con np.average() y ubica extremos con argmax/argmin.",
            codigo=f"""import numpy as np
notas = np.array({np.round(notas, 1).tolist()})
creditos = np.array({creditos.astype(int).tolist()})
promedio = np.average(notas, weights=creditos)
mejor_idx = np.argmax(notas)"""
        )
    else:
        st.warning("Agrega al menos una materia con créditos mayores a 0.")

# ==============================================================================
# PESTAÑA 3: PANDAS (Control de Gastos Lunes a Domingo)
# ==============================================================================
with tab3:
    st.header("3. `pandas`: Control de Gastos Semanales (Lunes a Domingo)")
    st.markdown("Anota tus gastos de toda la semana (incluido fin de semana) y filtra por categoría o día.")

    presupuesto = st.slider("Presupuesto semanal ($):", min_value=10.0, max_value=200.0, value=60.0, step=5.0)

    df_gastos_base = pd.DataFrame({
        "Día": ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"],
        "Concepto": ["Almuerzo U y bus", "Copias e impresiones", "Café y snack", "Almuerzo U", "Salida amigos", "Comida fin de semana", "Transporte / recarga"],
        "Categoría": ["Comida", "Universidad", "Comida", "Comida", "Ocio", "Comida", "Transporte"],
        "Monto ($)": [4.70, 2.50, 2.80, 3.50, 12.00, 8.50, 3.00]
    })

    df_gastos = st.data_editor(
        df_gastos_base,
        num_rows="dynamic",
        use_container_width=True,
        key="editor_pandas_semana",
        column_config={
            "Día": st.column_config.SelectboxColumn("Día", options=DIAS_SEMANA, required=True),
            "Categoría": st.column_config.SelectboxColumn("Categoría", options=["Comida", "Transporte", "Universidad", "Ocio", "Salud", "Otros"], required=True),
            "Monto ($)": st.column_config.NumberColumn("Monto ($)", min_value=0.0, format="$%.2f")
        }
    ).dropna()

    if len(df_gastos) > 0:
        f1, f2 = st.columns(2)
        cats_disp = df_gastos["Categoría"].unique().tolist()
        filtro_cat = f1.multiselect("Filtrar por categoría:", options=cats_disp, default=cats_disp)
        filtro_dias = f2.multiselect("Filtrar por día:", options=DIAS_SEMANA, default=DIAS_SEMANA)

        df_filtrado = df_gastos[
            (df_gastos["Categoría"].isin(filtro_cat)) &
            (df_gastos["Día"].isin(filtro_dias))
        ]

        resumen = df_filtrado.groupby("Categoría", as_index=False)["Monto ($)"].sum().sort_values(by="Monto ($)", ascending=False)
        total_gastado = df_filtrado["Monto ($)"].sum()
        saldo = presupuesto - total_gastado

        c1, c2, c3 = st.columns(3)
        c1.metric("Total Gastado", f"${total_gastado:.2f}")
        c2.metric("Saldo Disponible", f"${saldo:.2f}", delta=f"{saldo:.2f}")
        c3.metric("Mayor Gasto en", resumen.iloc[0]["Categoría"] if len(resumen) > 0 else "N/A")

        if saldo < 0:
            st.error(f"Te pasaste del presupuesto por ${abs(saldo):.2f}.")
        else:
            st.success(f"Dentro del presupuesto: te quedan ${saldo:.2f} disponibles.")

        st.subheader("Resumen agrupado por categoría")
        st.dataframe(resumen, use_container_width=True, hide_index=True)

        mostrar_motor(
            libreria="pandas",
            que_hace="Aplica filtros combinados (día y categoría) y agrupa gastos con groupby() para generar resúmenes automáticos.",
            procedimiento=f"Filtra {len(df_filtrado)} registros entre Lunes y Domingo, suma por categoría y compara contra ${presupuesto:.2f}.",
            codigo="""import pandas as pd
df_filtrado = df_gastos[df_gastos["Categoría"].isin(filtro_cat) & df_gastos["Día"].isin(filtro_dias)]
resumen = df_filtrado.groupby("Categoría")["Monto ($)"].sum().sort_values(ascending=False)"""
        )

# ==============================================================================
# PESTAÑA 4: MATPLOTLIB (Gráfica de Estudio Semanal Lunes a Domingo)
# ==============================================================================
with tab4:
    st.header("4. `matplotlib`: Seguimiento de Horas de Estudio Semanal")
    st.markdown("Edita cuántas horas estudiaste (o entrenaste) cada día y compáralo con tu meta diaria.")

    c_izq, c_der = st.columns([1, 2])
    with c_izq:
        actividad = st.selectbox("¿Qué hábito quieres graficar?", ["Horas de Estudio", "Horas de Gimnasio / Deporte", "Horas de Sueño"])
        meta_diaria = st.slider("Meta diaria (horas):", min_value=0.5, max_value=10.0, value=2.5, step=0.5)

        df_habito_base = pd.DataFrame({
            "Día": DIAS_SEMANA,
            "Horas": [2.5, 3.0, 1.5, 3.5, 2.0, 1.0, 2.5]
        })
        df_habito = st.data_editor(
            df_habito_base,
            use_container_width=True,
            hide_index=True,
            disabled=["Día"],
            key="editor_matplotlib"
        )

    horas = df_habito["Horas"].to_numpy(dtype=float)
    total_horas = float(np.sum(horas))
    prom_horas = float(np.mean(horas))
    dias_cumplidos = int(np.sum(horas >= meta_diaria))

    with c_der:
        m1, m2, m3 = st.columns(3)
        m1.metric("Total Semanal", f"{total_horas:.1f} h")
        m2.metric("Promedio Diario", f"{prom_horas:.2f} h/día")
        m3.metric("Días con Meta Cumplida", f"{dias_cumplidos} / 7")

        colores = ["#10b981" if h >= meta_diaria else "#f59e0b" for h in horas]
        fig, ax = plt.subplots(figsize=(8, 4))
        barras = ax.bar(df_habito["Día"], horas, color=colores, edgecolor="#1e293b", linewidth=0.8)
        ax.axhline(meta_diaria, color="#ef4444", linestyle="--", linewidth=2, label=f"Meta ({meta_diaria} h)")

        for barra in barras:
            h_val = barra.get_height()
            ax.text(barra.get_x() + barra.get_width() / 2, h_val + 0.1, f"{h_val:.1f}h", ha="center", va="bottom", fontsize=9, fontweight="bold")

        ax.set_title(f"{actividad} — Lunes a Domingo", fontsize=12, fontweight="bold")
        ax.set_ylabel("Horas")
        ax.set_ylim(0, max(max(horas), meta_diaria) + 1.2)
        ax.grid(axis="y", linestyle=":", alpha=0.6)
        ax.legend()
        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

    mostrar_motor(
        libreria="matplotlib",
        que_hace="Crea gráficos 2D personalizados con colores condicionales, etiquetas numéricas sobre cada barra y líneas de referencia.",
        procedimiento=f"Pinta en verde los {dias_cumplidos} días que igualan o superan {meta_diaria} h y en naranja los días por debajo.",
        codigo=f"""import matplotlib.pyplot as plt
colores = ["#10b981" if h >= {meta_diaria} else "#f59e0b" for h in horas]
fig, ax = plt.subplots()
ax.bar(dias, horas, color=colores)
ax.axhline({meta_diaria}, color="red", linestyle="--")"""
    )

# ==============================================================================
# PESTAÑA 5: PLOTLY (Mapa Interactivo de tus 24 Horas)
# ==============================================================================
with tab5:
    st.header("5. `plotly`: ¿En qué se van tus 24 Horas del Día?")
    st.markdown("Ajusta tus actividades diarias y pasa el mouse sobre el gráfico interactivo para ver porcentajes y horas.")

    col_ctrl, col_graf = st.columns([1, 1.4])
    with col_ctrl:
        h_sueno = st.slider("😴 Dormir (h):", 0.0, 12.0, 7.0, 0.5)
        h_clases = st.slider("🏫 Clases en la U (h):", 0.0, 10.0, 5.0, 0.5)
        h_estudio = st.slider("📚 Deberes y Estudio (h):", 0.0, 10.0, 3.5, 0.5)
        h_gym = st.slider("🏋️ Deporte / Gym (h):", 0.0, 4.0, 1.5, 0.5)
        h_rutina = st.slider("🚌 Transporte y Comidas (h):", 0.0, 6.0, 3.0, 0.5)
        h_ocio = st.slider("🎮 Celular / Ocio / Descanso (h):", 0.0, 10.0, 4.0, 0.5)

    etiquetas = ["Dormir", "Clases U", "Estudio/Deberes", "Deporte/Gym", "Transporte/Comida", "Ocio/Descanso"]
    valores = [h_sueno, h_clases, h_estudio, h_gym, h_rutina, h_ocio]
    suma_dia = sum(valores)

    with col_graf:
        if suma_dia == 24.0:
            st.success("✅ Perfecto: tienes distribuidas exactamente las **24.0 horas** del día.")
        elif suma_dia < 24.0:
            st.info(f"🕒 Te sobran **{24.0 - suma_dia:.1f} horas** sin asignar todavía.")
            etiquetas.append("Sin asignar")
            valores.append(24.0 - suma_dia)
        else:
            st.error(f"⚠️ Te pasaste por **{suma_dia - 24.0:.1f} horas** (un día solo tiene 24 h).")

        fig_pie = go.Figure(data=[go.Pie(
            labels=etiquetas,
            values=valores,
            hole=0.45,
            textinfo="label+percent",
            hovertemplate="<b>%{label}</b><br>%{value:.1f} horas (%{percent})<extra></extra>"
        )])
        fig_pie.update_layout(
            height=420,
            margin=dict(t=20, b=20, l=20, r=20),
            annotations=[dict(text=f"{suma_dia:.1f} h", x=0.5, y=0.5, font_size=22, showarrow=False)]
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    mostrar_motor(
        libreria="plotly",
        que_hace="Renderiza gráficos interactivos en el navegador (zoom, hover dinámico y activación/desactivación de categorías con un clic).",
        procedimiento=f"Construye un gráfico de dona con {len(etiquetas)} bloques sumando {suma_dia:.1f} h y calcula porcentajes al vuelo.",
        codigo="""import plotly.graph_objects as go
fig = go.Figure(data=[go.Pie(labels=etiquetas, values=valores, hole=0.45)])
st.plotly_chart(fig, use_container_width=True)"""
    )

# ==============================================================================
# PESTAÑA 6: SCIPY (Estadística del Curso: Campana de Gauss y Percentil)
# ==============================================================================
with tab6:
    st.header("6. `scipy`: ¿En qué lugar estás respecto a tu curso? (Campana Normal)")
    st.markdown("Útil para tu materia de **Estadística**: ingresa el promedio del paralelo y tu nota para saber a qué porcentaje de compañeros superas.")

    s1, s2, s3, s4 = st.columns(4)
    mat_est = s1.selectbox("Materia:", MIS_MATERIAS, index=5)
    media_curso = s2.number_input("Promedio del curso (μ):", min_value=10.0, max_value=95.0, value=72.0, step=1.0)
    desv_curso = s3.number_input("Desviación estándar (σ):", min_value=1.0, max_value=25.0, value=10.0, step=0.5)
    mi_nota = s4.slider("Tu calificación (x):", min_value=0.0, max_value=100.0, value=82.0, step=0.5)

    # Cálculos con scipy.stats.norm
    z_score = (mi_nota - media_curso) / desv_curso
    percentil = stats.norm.cdf(mi_nota, loc=media_curso, scale=desv_curso) * 100
    nota_top10 = min(100.0, stats.norm.ppf(0.90, loc=media_curso, scale=desv_curso))

    m1, m2, m3 = st.columns(3)
    m1.metric("Tu Percentil", f"{percentil:.1f}%", help="Porcentaje del curso con nota igual o menor a la tuya")
    m2.metric("Puntaje Z (estandarizado)", f"{z_score:+.2f} σ")
    m3.metric("Nota para entrar al Top 10%", f"{nota_top10:.1f} / 100")

    # Gráfica de la campana de Gauss
    x_vals = np.linspace(max(0, media_curso - 3.5 * desv_curso), min(100, media_curso + 3.5 * desv_curso), 300)
    y_vals = stats.norm.pdf(x_vals, loc=media_curso, scale=desv_curso)

    fig_norm, ax_n = plt.subplots(figsize=(8, 3.6))
    ax_n.plot(x_vals, y_vals, color="#2563eb", linewidth=2, label="Distribución del curso")
    x_fill = x_vals[x_vals <= mi_nota]
    ax_n.fill_between(x_fill, stats.norm.pdf(x_fill, loc=media_curso, scale=desv_curso), color="#3b82f6", alpha=0.3, label=f"Superas al {percentil:.1f}%")
    ax_n.axvline(mi_nota, color="#10b981", linewidth=2.5, linestyle="--", label=f"Tu nota ({mi_nota:.1f})")
    ax_n.axvline(media_curso, color="#64748b", linewidth=1.5, linestyle=":", label=f"Promedio ({media_curso:.1f})")
    ax_n.set_title(f"Distribución Normal — {mat_est}")
    ax_n.set_xlabel("Calificación (0 - 100)")
    ax_n.set_ylabel("Densidad de probabilidad")
    ax_n.grid(True, alpha=0.3)
    ax_n.legend()
    plt.tight_layout()
    st.pyplot(fig_norm)
    plt.close(fig_norm)

    mostrar_motor(
        libreria="scipy",
        que_hace="Evalúa distribuciones estadísticas exactas: densidad (pdf), probabilidad acumulada/percentil (cdf) y cuantiles inversos (ppf).",
        latex=rf"Z = \frac{{{mi_nota:.1f} - {media_curso:.1f}}}{{{desv_curso:.1f}}} = {z_score:+.2f} \quad \Rightarrow \quad P(X \le {mi_nota:.1f}) = {percentil:.1f}\%",
        procedimiento=f"Usa scipy.stats.norm con μ={media_curso} y σ={desv_curso} para calcular tu percentil y la nota exacta del percentil 90 (Top 10%).",
        codigo=f"""from scipy import stats
percentil = stats.norm.cdf({mi_nota}, loc={media_curso}, scale={desv_curso}) * 100
nota_top10 = stats.norm.ppf(0.90, loc={media_curso}, scale={desv_curso})"""
    )

# ==============================================================================
# PESTAÑA 7: SYMPY (Mini Symbolab para Cálculo Diferencial y Dinámica)
# ==============================================================================
with tab7:
    st.header("7. `sympy`: Mini Symbolab (Derivadas, Integrales, Límites y Ecuaciones)")
    st.markdown("Escribe una expresión usando Python (`**` para potencias, `*` para multiplicar, `sin`, `cos`, `exp`, `ln`, `sqrt`).")

    c_op, c_var, c_extra = st.columns([2, 1, 1.5])
    operacion = c_op.selectbox(
        "Operación a realizar:",
        ["Derivar", "Integrar (indefinida)", "Integrar (definida)", "Límite", "Resolver ecuación (= 0)"]
    )
    var_name = c_var.selectbox("Variable:", ["x", "t"], help="Usa 't' para ejercicios de Dinámica (posición, velocidad, aceleración).")
    var = sp.Symbol(var_name)

    orden = 1
    lim_inf, lim_sup = 0.0, 2.0
    punto_lim_txt = "0"

    if operacion == "Derivar":
        orden = c_extra.selectbox("Orden de derivada:", [1, 2, 3], format_func=lambda n: f"{n}.ª derivada")
    elif operacion == "Integrar (definida)":
        sub_a, sub_b = c_extra.columns(2)
        lim_inf = sub_a.number_input("Límite a:", value=0.0, step=1.0)
        lim_sup = sub_b.number_input("Límite b:", value=2.0, step=1.0)
    elif operacion == "Límite":
        punto_lim_txt = c_extra.text_input(f"Cuando {var_name} tiende a:", value="0", help="Puedes escribir un número o oo (infinito).")
    else:
        c_extra.caption("Resuelve simbólicamente de forma exacta.")

    ejemplo_defecto = f"{var_name}**3 - 6*{var_name}**2 + 9*{var_name} + 2"
    expr_txt = st.text_input("Expresión matemática:", value=ejemplo_defecto)

    eval_on = operacion in ["Derivar", "Integrar (indefinida)"]
    val_eval = None
    if eval_on:
        activar_eval = st.checkbox(f"Evaluar el resultado en un punto numérico ({var_name} = ...)", value=True)
        if activar_eval:
            val_eval = st.number_input(f"Valor de {var_name}:", value=2.0, step=0.5)

    locales_sp = {var_name: var, "e": sp.E, "pi": sp.pi, "ln": sp.log}

    try:
        expr = sp.sympify(expr_txt, locals=locales_sp)
        st.markdown("**Expresión interpretada:**")
        st.latex(sp.latex(expr))

        latex_motor = ""
        codigo_demo = ""

        if operacion == "Derivar":
            resultado = sp.diff(expr, var, orden)
            simbolo_d = rf"\frac{{d}}{{d{var_name}}}" if orden == 1 else rf"\frac{{d^{orden}}}{{d{var_name}^{orden}}}"
            latex_motor = rf"{simbolo_d}\left({sp.latex(expr)}\right) = {sp.latex(resultado)}"
            st.success("**Derivada exacta:**")
            st.latex(latex_motor)
            if val_eval is not None:
                val_num = resultado.subs(var, val_eval).evalf()
                st.metric(f"Resultado evaluado en {var_name} = {val_eval}", f"{float(val_num):.4f}" if val_num.is_real else str(val_num))
            codigo_demo = f"""import sympy as sp
{var_name} = sp.Symbol("{var_name}")
expr = sp.sympify("{expr_txt}")
res = sp.diff(expr, {var_name}, {orden})"""

        elif operacion == "Integrar (indefinida)":
            resultado = sp.integrate(expr, var)
            latex_motor = rf"\int \left({sp.latex(expr)}\right)\,d{var_name} = {sp.latex(resultado)} + C"
            st.success("**Integral indefinida exacta:**")
            st.latex(latex_motor)
            if val_eval is not None:
                val_num = resultado.subs(var, val_eval).evalf()
                st.metric(f"Antiderivada en {var_name} = {val_eval} (sin C)", f"{float(val_num):.4f}" if val_num.is_real else str(val_num))
            codigo_demo = f"""import sympy as sp
{var_name} = sp.Symbol("{var_name}")
expr = sp.sympify("{expr_txt}")
res = sp.integrate(expr, {var_name})"""

        elif operacion == "Integrar (definida)":
            resultado = sp.integrate(expr, (var, lim_inf, lim_sup))
            latex_motor = rf"\int_{{{lim_inf}}}^{{{lim_sup}}} \left({sp.latex(expr)}\right)\,d{var_name} = {sp.latex(resultado)}"
            st.success("**Integral definida exacta:**")
            st.latex(latex_motor)
            try:
                st.metric("Valor decimal aproximado", f"{float(resultado.evalf()):.4f}")
            except Exception:
                pass
            codigo_demo = f"""import sympy as sp
{var_name} = sp.Symbol("{var_name}")
expr = sp.sympify("{expr_txt}")
res = sp.integrate(expr, ({var_name}, {lim_inf}, {lim_sup}))"""

        elif operacion == "Límite":
            punto = sp.sympify(punto_lim_txt, locals=locales_sp)
            resultado = sp.limit(expr, var, punto)
            latex_motor = rf"\lim_{{{var_name} \to {sp.latex(punto)}}} \left({sp.latex(expr)}\right) = {sp.latex(resultado)}"
            st.success("**Límite exacto:**")
            st.latex(latex_motor)
            codigo_demo = f"""import sympy as sp
{var_name} = sp.Symbol("{var_name}")
expr = sp.sympify("{expr_txt}")
res = sp.limit(expr, {var_name}, {punto})"""

        elif operacion == "Resolver ecuación (= 0)":
            soluciones = sp.solve(expr, var)
            st.success("**Raíces / soluciones exactas de la ecuación = 0:**")
            if soluciones:
                latex_sols = r", \quad ".join([rf"{var_name} = {sp.latex(s)}" for s in soluciones])
                latex_motor = latex_sols
                st.latex(latex_sols)
            else:
                st.info("No se encontraron soluciones simbólicas cerradas.")
            codigo_demo = f"""import sympy as sp
{var_name} = sp.Symbol("{var_name}")
expr = sp.sympify("{expr_txt}")
soluciones = sp.solve(expr, {var_name})"""

        mostrar_motor(
            libreria="sympy",
            que_hace="Trabaja con expresiones matemáticas como símbolos exactos (sin aproximar decimales) para derivar, integrar, hallar límites y despejar raíces.",
            latex=latex_motor if latex_motor else None,
            procedimiento=f"Parsea '{expr_txt}' con sympify(), aplica la operación '{operacion}' respecto a '{var_name}' y renderiza el resultado en LaTeX.",
            codigo=codigo_demo
        )
    except Exception as err:
        st.error(f"Revisa la sintaxis de tu expresión (usa `**` para potencias y `*` para multiplicar). Detalle: {err}")

# ==============================================================================
# PESTAÑA 8: OPENPYXL (Tu Horario Real Editable y Exportable a Excel .xlsx)
# ==============================================================================
with tab8:
    st.header("8. `openpyxl`: Tu Horario de Clases en Excel (.xlsx)")
    st.markdown("Tu horario de 07:00 a 18:00 ya está cargado (con Estadística movida a 12:00-13:00 en Miércoles y Jueves). Puedes editar cualquier celda y descargarlo.")

    ch1, ch2 = st.columns([2, 1])
    titulo_horario = ch1.text_input("Título del documento Excel:", "Mi Horario Universitario - Ciclo Actual")
    nombre_est = ch2.text_input("Estudiante:", "Estudiante Ing. Civil")

    COLS_HORARIO = ["Hora", "Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
    opciones_celda = ["Libre"] + MIS_MATERIAS

    df_horario_base = pd.DataFrame([
        ["07:00 - 08:00", MIS_MATERIAS[0], MIS_MATERIAS[0], "Libre",         "Libre",         "Libre"],
        ["08:00 - 09:00", MIS_MATERIAS[0], MIS_MATERIAS[0], MIS_MATERIAS[0], "Libre",         "Libre"],
        ["09:00 - 10:00", MIS_MATERIAS[4], MIS_MATERIAS[4], MIS_MATERIAS[3], MIS_MATERIAS[3], "Libre"],
        ["10:00 - 11:00", MIS_MATERIAS[4], MIS_MATERIAS[4], MIS_MATERIAS[3], MIS_MATERIAS[3], MIS_MATERIAS[5]],
        ["11:00 - 12:00", MIS_MATERIAS[1], MIS_MATERIAS[1], "Libre",         "Libre",         MIS_MATERIAS[5]],
        ["12:00 - 13:00", MIS_MATERIAS[1], MIS_MATERIAS[1], MIS_MATERIAS[5], MIS_MATERIAS[5], "Libre"],
        ["13:00 - 14:00", "Libre",         "Libre",         "Libre",         "Libre",         "Libre"],
        ["14:00 - 15:00", "Libre",         "Libre",         "Libre",         "Libre",         "Libre"],
        ["15:00 - 16:00", "Libre",         "Libre",         "Libre",         "Libre",         "Libre"],
        ["16:00 - 17:00", "Libre",         "Libre",         "Libre",         "Libre",         MIS_MATERIAS[2]],
        ["17:00 - 18:00", "Libre",         "Libre",         "Libre",         "Libre",         MIS_MATERIAS[2]],
    ], columns=COLS_HORARIO)

    config_cols = {
        dia: st.column_config.SelectboxColumn(dia, options=opciones_celda, required=False)
        for dia in COLS_HORARIO[1:]
    }

    df_h_edit = st.data_editor(
        df_horario_base,
        num_rows="dynamic",
        use_container_width=True,
        hide_index=True,
        column_config=config_cols,
        key="editor_horario_real_v2"
    ).fillna("")

    celdas_materias = [
        str(val) for col in COLS_HORARIO[1:] for val in df_h_edit[col].tolist()
        if str(val).strip() not in ("", "Libre")
    ]
    total_horas_clase = len(celdas_materias)
    materia_top = pd.Series(celdas_materias).value_counts().index[0] if total_horas_clase > 0 else "Ninguna"

    m1, m2 = st.columns(2)
    m1.metric("Horas de clase a la semana", f"{total_horas_clase} h")
    m2.metric("Materia con más horas", materia_top)

    # Construcción del archivo Excel con los colores de tu horario y fórmulas COUNTIF
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Horario"

    borde_fino = Border(
        left=Side(style="thin", color="94A3B8"),
        right=Side(style="thin", color="94A3B8"),
        top=Side(style="thin", color="94A3B8"),
        bottom=Side(style="thin", color="94A3B8"),
    )
    centro = Alignment(horizontal="center", vertical="center", wrap_text=True)

    ws.merge_cells("A1:F1")
    ws["A1"] = titulo_horario
    ws["A1"].font = Font(name="Calibri", size=14, bold=True, color="FFFFFF")
    ws["A1"].fill = PatternFill("solid", fgColor="1E3A8A")
    ws["A1"].alignment = centro
    ws.row_dimensions[1].height = 28

    ws.merge_cells("A2:F2")
    ws["A2"] = f"Responsable: {nombre_est}   |   Generado el {date.today().strftime('%d/%m/%Y')}"
    ws["A2"].font = Font(name="Calibri", size=10, italic=True, color="1E293B")
    ws["A2"].fill = PatternFill("solid", fgColor="E2E8F0")
    ws["A2"].alignment = centro
    ws.row_dimensions[2].height = 20

    for col_idx, col_name in enumerate(COLS_HORARIO, start=1):
        celda = ws.cell(row=3, column=col_idx, value=col_name)
        celda.font = Font(bold=True, color="FFFFFF")
        celda.fill = PatternFill("solid", fgColor="2563EB")
        celda.alignment = centro
        celda.border = borde_fino
    ws.row_dimensions[3].height = 24

    # Colores similares a tu horario original
    mapa_color = {
        MIS_MATERIAS[0]: "DBEAFE",  # Cálculo Diferencial (Azul)
        MIS_MATERIAS[1]: "DCFCE7",  # Dinámica (Verde)
        MIS_MATERIAS[2]: "E2E8F0",  # Liderazgo (Gris)
        MIS_MATERIAS[3]: "F3E8FF",  # Diseño CAD (Morado)
        MIS_MATERIAS[4]: "FFEDD5",  # Programación (Naranja)
        MIS_MATERIAS[5]: "FEF9C3",  # Estadística (Amarillo)
    }

    for r_offset, fila_vals in enumerate(df_h_edit.itertuples(index=False), start=4):
        ws.row_dimensions[r_offset].height = 28
        for c_idx, val in enumerate(fila_vals, start=1):
            texto = str(val).strip()
            celda = ws.cell(row=r_offset, column=c_idx, value=texto)
            celda.alignment = centro
            celda.border = borde_fino
            if c_idx == 1:
                celda.font = Font(bold=True, color="0F172A")
                celda.fill = PatternFill("solid", fgColor="F1F5F9")
            elif texto in mapa_color:
                celda.fill = PatternFill("solid", fgColor=mapa_color[texto])
                celda.font = Font(size=9, bold=True, color="0F172A")
            else:
                celda.fill = PatternFill("solid", fgColor="FFFFFF")
                celda.font = Font(size=9, color="94A3B8")

    ultima_fila_datos = max(4, 3 + len(df_h_edit))
    fila_res = ultima_fila_datos + 2

    for i, enc in enumerate(["Resumen por Materia", "Horas / sem", "% Carga"], start=1):
        c = ws.cell(row=fila_res, column=i, value=enc)
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="334155")
        c.alignment = centro
        c.border = borde_fino

    fila_total = fila_res + len(MIS_MATERIAS) + 1
    for i, mat in enumerate(MIS_MATERIAS, start=1):
        r = fila_res + i
        c_nom = ws.cell(row=r, column=1, value=mat)
        c_nom.fill = PatternFill("solid", fgColor=mapa_color[mat])
        c_nom.border = borde_fino
        c_nom.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

        c_cnt = ws.cell(row=r, column=2, value=f'=COUNTIF(B4:F{ultima_fila_datos}, "{mat}")')
        c_cnt.alignment = centro
        c_cnt.border = borde_fino

        c_pct = ws.cell(row=r, column=3, value=f'=IF(B${fila_total}>0, B{r}/B${fila_total}, 0)')
        c_pct.number_format = "0.0%"
        c_pct.alignment = centro
        c_pct.border = borde_fino

    ws.cell(row=fila_total, column=1, value="TOTAL HORAS").font = Font(bold=True)
    ws.cell(row=fila_total, column=1).border = borde_fino
    c_sum = ws.cell(row=fila_total, column=2, value=f"=SUM(B{fila_res+1}:B{fila_total-1})")
    c_sum.font = Font(bold=True)
    c_sum.alignment = centro
    c_sum.border = borde_fino
    c_sum_pct = ws.cell(row=fila_total, column=3, value=f"=SUM(C{fila_res+1}:C{fila_total-1})")
    c_sum_pct.number_format = "0.0%"
    c_sum_pct.font = Font(bold=True)
    c_sum_pct.alignment = centro
    c_sum_pct.border = borde_fino

    ws.column_dimensions["A"].width = 30
    for col_idx in range(2, 7):
        ws.column_dimensions[get_column_letter(col_idx)].width = 25

    buffer_xlsx = io.BytesIO()
    wb.save(buffer_xlsx)
    buffer_xlsx.seek(0)

    st.download_button(
        label="📥 Descargar Horario en Excel (.xlsx)",
        data=buffer_xlsx,
        file_name="mi_horario_universitario.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

    mostrar_motor(
        libreria="openpyxl",
        que_hace="Construye libros Excel (.xlsx) nativos con estilos por materia, bordes y fórmulas dinámicas (COUNTIF y SUM).",
        procedimiento=f"Escribe {len(df_h_edit)} franjas horarias (Lunes a Viernes) y suma automáticamente {total_horas_clase} horas semanales.",
        codigo=f"""import openpyxl
wb = openpyxl.Workbook()
ws = wb.active
ws.cell(row={fila_res+1}, column=2, value='=COUNTIF(B4:F{ultima_fila_datos}, "{MIS_MATERIAS[0]}")')
wb.save(buffer_xlsx)"""
    )

# ==============================================================================
# PESTAÑA 9: SQLITE3 (Calendario con Semáforo de Importancia: Verde / Amarillo / Rojo)
# ==============================================================================
with tab9:
    st.header("9. `sqlite3`: Calendario y Agenda de Tareas y Exámenes")
    st.markdown("Cada evento se pinta en el calendario según su **importancia**: 🟢 Baja, 🟡 Media o 🔴 Alta. Todo se guarda en `mi_agenda_u.db`.")

    DB_AGENDA = "mi_agenda_u.db"

    def ejecutar_sql(query: str, params: tuple = ()):
        conn = sqlite3.connect(DB_AGENDA)
        try:
            cur = conn.cursor()
            cur.execute(query, params)
            conn.commit()
        finally:
            conn.close()

    def leer_eventos() -> pd.DataFrame:
        conn = sqlite3.connect(DB_AGENDA)
        try:
            return pd.read_sql_query(
                "SELECT id, materia, tipo, descripcion, fecha_entrega, prioridad, completado "
                "FROM eventos_academicos ORDER BY completado ASC, fecha_entrega ASC",
                conn
            )
        finally:
            conn.close()

    ejecutar_sql("""
        CREATE TABLE IF NOT EXISTS eventos_academicos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            materia TEXT NOT NULL,
            tipo TEXT NOT NULL,
            descripcion TEXT NOT NULL,
            fecha_entrega TEXT NOT NULL,
            prioridad TEXT NOT NULL,
            completado INTEGER DEFAULT 0
        )
    """)

    with st.expander("➕ Agregar nueva tarea, examen o entrega", expanded=True):
        with st.form("form_nuevo_evento", clear_on_submit=True):
            fa1, fa2, fa3 = st.columns([2, 1, 1])
            mat_ev = fa1.selectbox("Materia:", MIS_MATERIAS)
            tipo_ev = fa2.selectbox("Tipo:", ["Tarea", "Examen", "Proyecto", "Exposición", "Laboratorio", "Otro"])
            prio_ev = fa3.selectbox(
                "Importancia (color):",
                ["Baja", "Media", "Alta"],
                index=1,
                format_func=lambda p: {"Baja": "🟢 Baja (Verde)", "Media": "🟡 Media (Amarillo)", "Alta": "🔴 Alta (Rojo)"}[p]
            )

            fb1, fb2 = st.columns([3, 1])
            desc_ev = fb1.text_input("Descripción:", placeholder="Ej. Taller de derivadas / Examen parcial / Plano en AutoCAD")
            fecha_ev = fb2.date_input("Fecha de entrega:", value=date.today())

            if st.form_submit_button("💾 Guardar en Calendario"):
                if desc_ev.strip():
                    ejecutar_sql(
                        "INSERT INTO eventos_academicos (materia, tipo, descripcion, fecha_entrega, prioridad, completado) "
                        "VALUES (?, ?, ?, ?, ?, 0)",
                        (mat_ev, tipo_ev, desc_ev.strip(), fecha_ev.isoformat(), prio_ev)
                    )
                    st.success(f"Guardado: **{tipo_ev}** de *{mat_ev}* (Importancia {prio_ev}) para el {fecha_ev.strftime('%d/%m/%Y')}.")
                else:
                    st.warning("Escribe una breve descripción antes de guardar.")

    df_ev = leer_eventos()

    if len(df_ev) == 0:
        st.info("Tu agenda está vacía por ahora. Agrega tu primera entrega arriba o carga 3 ejemplos (Verde, Amarillo y Rojo).")
        if st.button("✨ Cargar 3 entregas de ejemplo"):
            hoy = date.today()
            ejemplos = [
                (MIS_MATERIAS[0], "Examen", "Parcial de derivadas y reglas", date.fromordinal(hoy.toordinal() + 2).isoformat(), "Alta"),
                (MIS_MATERIAS[5], "Tarea", "Ejercicios de distribución normal", date.fromordinal(hoy.toordinal() + 5).isoformat(), "Media"),
                (MIS_MATERIAS[2], "Tarea", "Lectura corta de emprendimiento", date.fromordinal(hoy.toordinal() + 8).isoformat(), "Baja"),
            ]
            for e in ejemplos:
                ejecutar_sql(
                    "INSERT INTO eventos_academicos (materia, tipo, descripcion, fecha_entrega, prioridad, completado) "
                    "VALUES (?, ?, ?, ?, ?, 0)", e
                )
            st.rerun()
    else:
        hoy = date.today()
        df_ev["fecha_dt"] = pd.to_datetime(df_ev["fecha_entrega"]).dt.date
        df_ev["dias_restantes"] = df_ev["fecha_dt"].apply(lambda d: (d - hoy).days)

        def etiqueta_estado(row):
            if row["completado"] == 1:
                return "✅ Completado"
            d = row["dias_restantes"]
            if d < 0:
                return f"Vencido ({abs(d)} d)"
            if d == 0:
                return "¡Entrega HOY!"
            return f"En {d} día(s)"

        df_ev["Estado"] = df_ev.apply(etiqueta_estado, axis=1)
        df_ev["Importancia"] = df_ev["prioridad"].map({
            "Alta": "🔴 Alta",
            "Media": "🟡 Media",
            "Baja": "🟢 Baja"
        }).fillna(df_ev["prioridad"])

        n_pend = int((df_ev["completado"] == 0).sum())
        n_alta = int(((df_ev["completado"] == 0) & (df_ev["prioridad"] == "Alta")).sum())
        n_prox = int(((df_ev["completado"] == 0) & (df_ev["dias_restantes"] >= 0) & (df_ev["dias_restantes"] <= 7)).sum())
        n_listo = int((df_ev["completado"] == 1).sum())

        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Pendientes", n_pend)
        k2.metric("🔴 Importancia Alta", n_alta)
        k3.metric("Próximos 7 días", n_prox)
        k4.metric("Completados", n_listo)

        st.subheader("🗓️ Vista de Calendario Mensual")
        NOMBRES_MES = [
            "", "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
            "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"
        ]
        cm1, cm2 = st.columns([2, 1])
        mes_sel = cm1.selectbox("Mes:", list(range(1, 13)), index=hoy.month - 1, format_func=lambda m: NOMBRES_MES[m])
        anio_sel = cm2.number_input("Año:", min_value=2024, max_value=2035, value=hoy.year, step=1)

        df_mes = df_ev[
            (df_ev["fecha_dt"].apply(lambda d: d.month) == mes_sel) &
            (df_ev["fecha_dt"].apply(lambda d: d.year) == anio_sel)
        ]
        mapa_dias = {}
        for _, row in df_mes.iterrows():
            mapa_dias.setdefault(row["fecha_dt"].day, []).append(row)

        colores_prio = {
            "Alta":  ("rgba(239, 68, 68, 0.34)", "#ef4444"),   # Rojo
            "Media": ("rgba(234, 179, 8, 0.34)", "#eab308"),   # Amarillo
            "Baja":  ("rgba(34, 197, 94, 0.30)", "#22c55e"),   # Verde
        }

        semanas = calendar.Calendar(firstweekday=0).monthdayscalendar(int(anio_sel), int(mes_sel))
        tabla_html = [
            "<table style='width:100%; border-collapse:collapse; table-layout:fixed; font-size:0.85rem;'>",
            "<thead><tr>",
            "".join(
                f"<th style='padding:8px; border:1px solid rgba(148,163,184,0.35); background:rgba(37,99,235,0.28); text-align:center;'>{d}</th>"
                for d in ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]
            ),
            "</tr></thead><tbody>"
        ]

        for semana in semanas:
            tabla_html.append("<tr>")
            for num_dia in semana:
                if num_dia == 0:
                    tabla_html.append("<td style='height:84px; border:1px solid rgba(148,163,184,0.2); background:rgba(148,163,184,0.05);'></td>")
                else:
                    es_hoy = (num_dia == hoy.day and mes_sel == hoy.month and anio_sel == hoy.year)
                    borde_celda = "2px solid #3b82f6" if es_hoy else "1px solid rgba(148,163,184,0.3)"
                    items_html = []
                    for ev in mapa_dias.get(num_dia, []):
                        bg, borde_izq = colores_prio.get(ev["prioridad"], ("rgba(59,130,246,0.25)", "#3b82f6"))
                        if ev["completado"] == 1:
                            estilo_txt = "text-decoration:line-through; opacity:0.55;"
                            prefijo = "✓ "
                        else:
                            estilo_txt = "font-weight:600;"
                            prefijo = ""
                        etiqueta = html.escape(f"{prefijo}{ev['tipo']}: {ev['materia'].split()[0]} — {ev['descripcion'][:20]}")
                        tooltip = html.escape(f"[{ev['prioridad']}] {ev['materia']} | {ev['tipo']}: {ev['descripcion']}")
                        items_html.append(
                            f"<div style='background:{bg}; border-left:4px solid {borde_izq}; border-radius:4px; padding:2px 5px; margin-top:3px; font-size:0.72rem; overflow:hidden; white-space:nowrap; text-overflow:ellipsis; {estilo_txt}' title='{tooltip}'>{etiqueta}</div>"
                        )
                    badge_hoy = " <span style='color:#60a5fa; font-size:0.7rem;'>(Hoy)</span>" if es_hoy else ""
                    tabla_html.append(
                        f"<td style='height:84px; vertical-align:top; padding:5px; border:{borde_celda};'>"
                        f"<div style='font-weight:bold; font-size:0.8rem;'>{num_dia}{badge_hoy}</div>"
                        f"{''.join(items_html)}</td>"
                    )
            tabla_html.append("</tr>")
        tabla_html.append("</tbody></table>")
        st.markdown("".join(tabla_html), unsafe_allow_html=True)
        st.caption("Semáforo de importancia: 🟢 Verde = Baja | 🟡 Amarillo = Media | 🔴 Rojo = Alta | Tachado (✓) = Completado.")

        st.subheader("📋 Lista de entregas y acciones")
        cf1, cf2, cf3 = st.columns(3)
        filtro_mat = cf1.selectbox("Filtrar por materia:", ["Todas"] + MIS_MATERIAS)
        filtro_imp = cf2.selectbox("Importancia:", ["Todas", "Alta", "Media", "Baja"])
        filtro_est = cf3.selectbox("Mostrar:", ["Todos", "Solo pendientes", "Solo completados"])

        df_vista = df_ev.copy()
        if filtro_mat != "Todas":
            df_vista = df_vista[df_vista["materia"] == filtro_mat]
        if filtro_imp != "Todas":
            df_vista = df_vista[df_vista["prioridad"] == filtro_imp]
        if filtro_est == "Solo pendientes":
            df_vista = df_vista[df_vista["completado"] == 0]
        elif filtro_est == "Solo completados":
            df_vista = df_vista[df_vista["completado"] == 1]

        cols_ver = ["id", "Importancia", "Estado", "fecha_entrega", "materia", "tipo", "descripcion"]
        st.dataframe(
            df_vista[cols_ver].rename(columns={
                "id": "ID", "fecha_entrega": "Fecha", "materia": "Materia",
                "tipo": "Tipo", "descripcion": "Descripción"
            }),
            use_container_width=True,
            hide_index=True
        )

        opciones_ev = {
            f"#{r['id']} | {r['Importancia']} | {r['fecha_entrega']} | {r['tipo']} - {r['materia']} ({r['descripcion'][:24]})": int(r["id"])
            for _, r in df_ev.iterrows()
        }
        ca1, ca2, ca3 = st.columns([3, 1.1, 1])
        sel_label = ca1.selectbox("Selecciona una entrega para actualizar o borrar:", list(opciones_ev.keys()))
        sel_id = opciones_ev[sel_label]
        estado_actual = int(df_ev.loc[df_ev["id"] == sel_id, "completado"].iloc[0])

        if ca2.button("↩️ Reabrir" if estado_actual == 1 else "✅ Completar", use_container_width=True):
            ejecutar_sql("UPDATE eventos_academicos SET completado = ? WHERE id = ?", (0 if estado_actual == 1 else 1, sel_id))
            st.rerun()

        if ca3.button("🗑️ Eliminar", use_container_width=True):
            ejecutar_sql("DELETE FROM eventos_academicos WHERE id = ?", (sel_id,))
            st.rerun()

    mostrar_motor(
        libreria="sqlite3",
        que_hace="Guarda tus tareas de forma persistente en una base de datos SQL local (.db) y permite filtrarlas y clasificarlas por importancia.",
        procedimiento=f"Gestiona {len(df_ev)} registros en '{DB_AGENDA}' y aplica colores Verde/Amarillo/Rojo en el calendario según la columna 'prioridad'.",
        codigo="""import sqlite3
conn = sqlite3.connect("mi_agenda_u.db")
cur = conn.cursor()
cur.execute("SELECT * FROM eventos_academicos ORDER BY fecha_entrega ASC")"""
    )

# ==============================================================================
# PESTAÑA 10: FPDF2 (Generador de Carátulas Universitarias en PDF)
# ==============================================================================
with tab10:
    st.header("10. `fpdf2`: Generador de Carátulas Universitarias en PDF")
    st.markdown("Llena los datos de tu deber o informe y descarga una carátula formal lista para entregar en PDF.")

    def limpiar_latin1(texto: str) -> str:
        return str(texto).encode("latin-1", "replace").decode("latin-1")

    c1, c2 = st.columns(2)
    universidad = c1.text_input("Universidad:", "Universidad Católica de Cuenca")
    facultad = c2.text_input("Facultad / Carrera:", "Unidad Académica de Ingeniería, Industria y Construcción - Ingeniería Civil")

    c3, c4 = st.columns(2)
    mat_pdf = c3.selectbox("Asignatura:", MIS_MATERIAS, key="mat_caratula_pdf")
    tipo_doc = c4.selectbox("Tipo de documento:", ["Trabajo Práctico", "Informe de Laboratorio", "Deber / Taller", "Proyecto de Ciclo", "Investigación"])

    tema_pdf = st.text_input("Tema / Título del trabajo:", "Aplicación de herramientas computacionales en Ingeniería Civil")

    c5, c6, c7 = st.columns(3)
    autor_pdf = c5.text_input("Estudiante:", "Tu Nombre Completo")
    docente_pdf = c6.text_input("Docente:", "Ing. Nombre del Docente")
    ciclo_pdf = c7.text_input("Ciclo / Paralelo:", "Segundo Ciclo - A")

    c8, c9, c10 = st.columns(3)
    ciudad_pdf = c8.text_input("Ciudad:", "Cuenca - Ecuador")
    fecha_pdf = c9.date_input("Fecha de entrega:", value=date.today(), key="fecha_caratula_pdf")
    color_acento = c10.selectbox("Color del marco:", ["Azul Académico", "Verde Esmeralda", "Rojo Institucional", "Gris Elegante"])

    colores_rgb = {
        "Azul Académico": (30, 58, 138),
        "Verde Esmeralda": (6, 95, 70),
        "Rojo Institucional": (153, 27, 27),
        "Gris Elegante": (51, 65, 85),
    }
    r_c, g_c, b_c = colores_rgb[color_acento]

    # Generación vectorial del PDF
    pdf = FPDF(orientation="P", unit="mm", format="A4")
    pdf.add_page()
    pdf.set_auto_page_break(auto=False)

    # Marco doble decorativo
    pdf.set_draw_color(r_c, g_c, b_c)
    pdf.set_line_width(1.2)
    pdf.rect(12, 12, 186, 273)
    pdf.set_line_width(0.35)
    pdf.rect(15, 15, 180, 267)

    # Banda superior de color
    pdf.set_fill_color(r_c, g_c, b_c)
    pdf.rect(15, 15, 180, 26, style="F")

    pdf.set_y(21)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 8, limpiar_latin1(universidad.upper()), new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(0, 6, limpiar_latin1(facultad), new_x="LMARGIN", new_y="NEXT", align="C")

    # Tipo de documento y Tema
    pdf.set_text_color(r_c, g_c, b_c)
    pdf.set_y(68)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 8, limpiar_latin1(tipo_doc.upper()), new_x="LMARGIN", new_y="NEXT", align="C")

    pdf.set_draw_color(r_c, g_c, b_c)
    pdf.line(55, 78, 155, 78)

    pdf.set_y(88)
    pdf.set_text_color(20, 20, 20)
    pdf.set_font("Helvetica", "B", 18)
    pdf.set_x(25)
    pdf.multi_cell(160, 10, limpiar_latin1(tema_pdf), align="C")

    # Bloque de datos académicos
    pdf.set_y(160)
    datos_caratula = [
        ("ASIGNATURA:", mat_pdf),
        ("ESTUDIANTE:", autor_pdf),
        ("DOCENTE:", docente_pdf),
        ("CICLO / PARALELO:", ciclo_pdf),
    ]
    for etiqueta, valor in datos_caratula:
        pdf.set_x(32)
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_text_color(r_c, g_c, b_c)
        pdf.cell(45, 10, limpiar_latin1(etiqueta))
        pdf.set_font("Helvetica", "", 11)
        pdf.set_text_color(30, 30, 30)
        pdf.multi_cell(105, 10, limpiar_latin1(valor))

    # Pie de página con ciudad y fecha
    pdf.set_y(248)
    pdf.set_draw_color(180, 180, 180)
    pdf.line(40, 244, 170, 244)
    pdf.set_font("Helvetica", "B", 11)
    pdf.set_text_color(60, 60, 60)
    pdf.cell(0, 7, limpiar_latin1(ciudad_pdf), new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.set_font("Helvetica", "", 11)
    pdf.cell(0, 7, fecha_pdf.strftime("%d / %m / %Y"), new_x="LMARGIN", new_y="NEXT", align="C")

    pdf_bytes = bytes(pdf.output())

    st.success(f"✅ Carátula lista para **{mat_pdf}** ({len(pdf_bytes)/1024:.1f} KB).")
    st.download_button(
        label="📄 Descargar Carátula Universitaria (.pdf)",
        data=pdf_bytes,
        file_name=f"caratula_{mat_pdf.split()[0].lower()}.pdf",
        mime="application/pdf"
    )

    mostrar_motor(
        libreria="fpdf2",
        que_hace="Crea documentos PDF vectoriales desde cero con marcos, bandas de color, tipografía y saltos automáticos de línea.",
        procedimiento=f"Maqueta una hoja A4 con marco '{color_acento}', inserta tus datos de '{mat_pdf}' y compila el archivo en memoria RAM.",
        codigo=f"""from fpdf import FPDF
pdf = FPDF(orientation="P", unit="mm", format="A4")
pdf.add_page()
pdf.rect(12, 12, 186, 273)
pdf.set_font("Helvetica", "B", 16)
pdf.cell(0, 8, "{universidad.upper()}", align="C")
pdf_bytes = bytes(pdf.output())"""
    )

# ==============================================================================
# PESTAÑA 11: EZDXF (Plano CAD de tu Habitación en AutoCAD .dxf)
# ==============================================================================
with tab11:
    st.header("11. `ezdxf`: Plano CAD de tu Habitación para AutoCAD (.dxf)")
    st.markdown("Ideal para practicar **Diseño Asistido por Computador**: ajusta las medidas de tu cuarto, escritorio y cama para generar un plano `.dxf` con capas.")

    d1, d2, d3 = st.columns(3)
    ancho_cuarto = d1.number_input("Ancho del cuarto X (m):", min_value=2.0, max_value=8.0, value=3.8, step=0.1)
    largo_cuarto = d2.number_input("Largo del cuarto Y (m):", min_value=2.0, max_value=8.0, value=4.2, step=0.1)
    espesor_muro = d3.number_input("Espesor de muro (m):", min_value=0.10, max_value=0.30, value=0.15, step=0.05)

    m_col1, m_col2 = st.columns(2)
    with m_col1:
        st.caption("🛏️ Cama (esquina superior izquierda)")
        cama_w = st.slider("Ancho cama (m):", 0.9, 2.0, 1.35, 0.05, key="dxf_cw")
        cama_h = st.slider("Largo cama (m):", 1.8, 2.2, 1.95, 0.05, key="dxf_ch")
    with m_col2:
        st.caption("💻 Escritorio de estudio (esquina inferior derecha)")
        esc_w = st.slider("Ancho escritorio (m):", 0.8, 2.2, 1.40, 0.05, key="dxf_ew")
        esc_h = st.slider("Fondo escritorio (m):", 0.45, 0.90, 0.65, 0.05, key="dxf_eh")

    # Creación del documento DXF con capas profesionales
    doc = ezdxf.new("R2010")
    msp = doc.modelspace()
    doc.layers.add("MUROS", color=7)       # Blanco/Negro
    doc.layers.add("MUEBLES", color=5)     # Azul
    doc.layers.add("TEXTOS", color=3)      # Verde

    # Muro interior y exterior
    msp.add_lwpolyline([(0, 0), (ancho_cuarto, 0), (ancho_cuarto, largo_cuarto), (0, largo_cuarto)], close=True, dxfattribs={"layer": "MUROS"})
    e = espesor_muro
    msp.add_lwpolyline([(-e, -e), (ancho_cuarto + e, -e), (ancho_cuarto + e, largo_cuarto + e), (-e, largo_cuarto + e)], close=True, dxfattribs={"layer": "MUROS"})

    # Cama (arriba a la izquierda con margen de 0.15 m)
    cx0, cy0 = 0.15, max(0.15, largo_cuarto - cama_h - 0.15)
    msp.add_lwpolyline([(cx0, cy0), (cx0 + cama_w, cy0), (cx0 + cama_w, cy0 + cama_h), (cx0, cy0 + cama_h)], close=True, dxfattribs={"layer": "MUEBLES"})
    msp.add_text("CAMA", dxfattribs={"layer": "TEXTOS", "height": 0.16, "insert": (cx0 + 0.15, cy0 + cama_h / 2)})

    # Escritorio (abajo a la derecha con margen de 0.15 m)
    ex0, ey0 = max(0.15, ancho_cuarto - esc_w - 0.15), 0.15
    msp.add_lwpolyline([(ex0, ey0), (ex0 + esc_w, ey0), (ex0 + esc_w, ey0 + esc_h), (ex0, ey0 + esc_h)], close=True, dxfattribs={"layer": "MUEBLES"})
    msp.add_text("ESCRITORIO", dxfattribs={"layer": "TEXTOS", "height": 0.14, "insert": (ex0 + 0.10, ey0 + esc_h / 2)})

    # Vista previa antes de descargar
    fig_dxf, ax_d = plt.subplots(figsize=(6, 4.2))
    ax_d.plot([-e, ancho_cuarto + e, ancho_cuarto + e, -e, -e], [-e, -e, largo_cuarto + e, largo_cuarto + e, -e], color="#334155", linewidth=2, label="Muro exterior")
    ax_d.plot([0, ancho_cuarto, ancho_cuarto, 0, 0], [0, 0, largo_cuarto, largo_cuarto, 0], color="#0f172a", linewidth=2, label="Interior")
    ax_d.fill([cx0, cx0 + cama_w, cx0 + cama_w, cx0], [cy0, cy0, cy0 + cama_h, cy0 + cama_h], alpha=0.35, color="#3b82f6", label="Cama")
    ax_d.fill([ex0, ex0 + esc_w, ex0 + esc_w, ex0], [ey0, ey0, ey0 + esc_h, ey0 + esc_h], alpha=0.35, color="#10b981", label="Escritorio")
    ax_d.text(cx0 + cama_w / 2, cy0 + cama_h / 2, "CAMA", ha="center", va="center", fontweight="bold", fontsize=9)
    ax_d.text(ex0 + esc_w / 2, ey0 + esc_h / 2, "ESCRITORIO", ha="center", va="center", fontweight="bold", fontsize=8)
    ax_d.set_aspect("equal")
    ax_d.set_xlabel("Ancho X (m)")
    ax_d.set_ylabel("Largo Y (m)")
    ax_d.set_title(f"Vista previa CAD — Habitación {ancho_cuarto:.1f}m × {largo_cuarto:.1f}m")
    ax_d.grid(True, linestyle=":", alpha=0.6)
    ax_d.legend(loc="upper right", fontsize=8)
    plt.tight_layout()
    st.pyplot(fig_dxf)
    plt.close(fig_dxf)

    stream_dxf = io.StringIO()
    doc.write(stream_dxf)
    st.download_button(
        label="📐 Descargar Plano AutoCAD (.dxf)",
        data=stream_dxf.getvalue().encode("utf-8"),
        file_name="plano_mi_habitacion.dxf",
        mime="application/dxf"
    )

    mostrar_motor(
        libreria="ezdxf",
        que_hace="Genera archivos CAD (.dxf) compatibles con AutoCAD organizando polilíneas cerradas y textos en capas independientes.",
        procedimiento=f"Crea las capas MUROS, MUEBLES y TEXTOS, dibuja el cuarto de {ancho_cuarto}x{largo_cuarto} m con muro de {espesor_muro} m y exporta el archivo DXF.",
        codigo=f"""import ezdxf
doc = ezdxf.new("R2010")
msp = doc.modelspace()
doc.layers.add("MUROS", color=7)
msp.add_lwpolyline([(0, 0), ({ancho_cuarto}, 0), ({ancho_cuarto}, {largo_cuarto}), (0, {largo_cuarto})], close=True, dxfattribs={{"layer": "MUROS"}})"""
    )

# ==============================================================================
# PESTAÑA 12: SHAPELY (¿Caben los muebles en mi cuarto? Colisiones y Área Libre)
# ==============================================================================
with tab12:
    st.header("12. `shapely`: ¿Caben mis muebles sin chocarse?")
    st.markdown("Mueve las posiciones `(X, Y)` de tu cama, escritorio y armario para detectar choques y ver cuántos **m² libres** te quedan para caminar.")

    sc1, sc2 = st.columns(2)
    room_w = sc1.slider("Ancho habitación (m):", 2.5, 6.0, 3.8, 0.1, key="sh_rw")
    room_h = sc2.slider("Largo habitación (m):", 2.5, 6.0, 4.0, 0.1, key="sh_rh")

    col_m1, col_m2, col_m3 = st.columns(3)
    with col_m1:
        st.markdown("**🛏️ Cama (1.35 × 1.95 m)**")
        cama_x = st.slider("Posición X cama (m):", 0.0, float(room_w), 0.1, 0.1, key="sh_cx")
        cama_y = st.slider("Posición Y cama (m):", 0.0, float(room_h), 1.9, 0.1, key="sh_cy")
    with col_m2:
        st.markdown("**💻 Escritorio (1.30 × 0.65 m)**")
        esc_x = st.slider("Posición X escritorio (m):", 0.0, float(room_w), 2.3, 0.1, key="sh_ex")
        esc_y = st.slider("Posición Y escritorio (m):", 0.0, float(room_h), 0.2, 0.1, key="sh_ey")
    with col_m3:
        st.markdown("**🚪 Armario (0.60 × 1.50 m)**")
        arm_x = st.slider("Posición X armario (m):", 0.0, float(room_w), 3.1, 0.1, key="sh_ax")
        arm_y = st.slider("Posición Y armario (m):", 0.0, float(room_h), 2.2, 0.1, key="sh_ay")

    cuarto_poly = box(0, 0, room_w, room_h)
    muebles = {
        "Cama":       (box(cama_x, cama_y, cama_x + 1.35, cama_y + 1.95), "#3b82f6"),
        "Escritorio": (box(esc_x, esc_y, esc_x + 1.30, esc_y + 0.65), "#10b981"),
        "Armario":    (box(arm_x, arm_y, arm_x + 0.60, arm_y + 1.50), "#8b5cf6"),
    }

    # Revisar si algún mueble se sale de las paredes o choca con otro
    fuera_de_cuarto = [nom for nom, (poly, _) in muebles.items() if not cuarto_poly.covers(poly)]
    nombres = list(muebles.keys())
    choques = []
    zonas_choque = []
    for i in range(len(nombres)):
        for j in range(i + 1, len(nombres)):
            p1 = muebles[nombres[i]][0]
            p2 = muebles[nombres[j]][0]
            inter = p1.intersection(p2)
            if inter.area > 1e-4:
                choques.append(f"{nombres[i]} ↔ {nombres[j]} ({inter.area:.2f} m²)")
                zonas_choque.append(inter)

    union_muebles = muebles["Cama"][0].union(muebles["Escritorio"][0]).union(muebles["Armario"][0])
    ocupado_dentro = cuarto_poly.intersection(union_muebles)
    area_total = cuarto_poly.area
    area_libre = area_total - ocupado_dentro.area
    pct_libre = (area_libre / area_total) * 100

    k1, k2, k3 = st.columns(3)
    k1.metric("Área Total del Cuarto", f"{area_total:.2f} m²")
    k2.metric("Área Libre para Caminar", f"{area_libre:.2f} m²")
    k3.metric("Espacio Libre", f"{pct_libre:.1f}%")

    if fuera_de_cuarto:
        st.error(f"⚠️ Se salen de las paredes: **{', '.join(fuera_de_cuarto)}**.")
    if choques:
        st.error(f"💥 Hay choque entre muebles: **{', '.join(choques)}**.")
    if not fuera_de_cuarto and not choques:
        st.success("✅ ¡Distribución válida! Ningún mueble se choca ni se sale de la habitación.")

    # Gráfico de la distribución y posibles zonas de choque
    fig_sh, ax_s = plt.subplots(figsize=(6.2, 4.2))
    rx, ry = cuarto_poly.exterior.xy
    ax_s.plot(rx, ry, color="#0f172a", linewidth=2.5, label="Paredes")

    for nom, (poly, col) in muebles.items():
        px, py = poly.exterior.xy
        ax_s.fill(px, py, alpha=0.40, color=col, edgecolor=col, linewidth=1.8, label=nom)
        cx, cy = poly.centroid.x, poly.centroid.y
        ax_s.text(cx, cy, nom, ha="center", va="center", fontsize=8.5, fontweight="bold")

    for idx_z, zc in enumerate(zonas_choque):
        if zc.geom_type == "Polygon":
            zx, zy = zc.exterior.xy
            ax_s.fill(zx, zy, alpha=0.75, color="#ef4444", hatch="//", label="Choque" if idx_z == 0 else None)

    ax_s.set_aspect("equal")
    ax_s.set_xlim(-0.3, room_w + 1.0)
    ax_s.set_ylim(-0.3, room_h + 1.0)
    ax_s.set_xlabel("X (m)")
    ax_s.set_ylabel("Y (m)")
    ax_s.grid(True, linestyle=":", alpha=0.5)
    ax_s.legend(loc="upper right", fontsize=8)
    plt.tight_layout()
    st.pyplot(fig_sh)
    plt.close(fig_sh)

    mostrar_motor(
        libreria="shapely",
        que_hace="Realiza operaciones geométricas booleanas (unión, intersección y contención) sobre polígonos 2D para medir áreas exactas y detectar superposiciones.",
        procedimiento=f"Modela el cuarto ({area_total:.2f} m²) y 3 muebles con box(), verifica cuarto.covers(mueble), detecta intersecciones y calcula {area_libre:.2f} m² libres.",
        codigo=f"""from shapely.geometry import box
cuarto = box(0, 0, {room_w}, {room_h})
cama = box({cama_x}, {cama_y}, {cama_x + 1.35:.2f}, {cama_y + 1.95:.2f})
choque = cama.intersection(escritorio).area > 0
area_libre = cuarto.area - cuarto.intersection(union_muebles).area"""
    )


# ==============================================================================
# PESTAÑA 13: ANASTRUCT (Simulador 2D de tu Escritorio o Repisa)
# ==============================================================================
with tab13:
    st.header("13. `anastruct`: ¿Cuánto aguanta tu Escritorio o Repisa?")
    st.markdown("Simula tu escritorio o una repisa de libros por Elementos Finitos (2D) para ver si se dobla demasiado o dónde hace más fuerza.")

    a1, a2, a3, a4 = st.columns(4)
    L_mesa = a1.slider("Largo del tablero L (m):", 0.6, 2.4, 1.4, 0.1)
    espesor_cm = a2.slider("Espesor de la tabla (cm):", 1.5, 5.0, 2.5, 0.5)
    material = a3.selectbox("Material:", ["MDF / Aglomerado", "Madera Pino", "Acero / Metálica"])
    tipo_apoyo = a4.selectbox("Tipo de soporte:", ["Patas simples (articulado-rodillo)", "Empotrada a pared (rígida)"])

    b1, b2, b3, b4 = st.columns(4)
    peso_pc_kg = b1.slider("Peso PC / Monitor (kg):", 1.0, 40.0, 12.0, 1.0)
    pos_pc_pct = b2.slider("Ubicación del PC (% del largo):", 15, 85, 50, 5)
    peso_libros_kg = b3.slider("Peso total de libros/útiles (kg):", 0.0, 60.0, 18.0, 2.0)
    diagrama_sel = b4.selectbox("Diagrama a visualizar:", ["Deformada (pandéo)", "Momento Flector", "Fuerza Cortante", "Reacciones", "Estructura y Cargas"])

    # Propiedades físicas en unidades consistentes (Newtons y metros)
    modulos_E = {
        "MDF / Aglomerado": 4.0e9,
        "Madera Pino": 10.0e9,
        "Acero / Metálica": 200.0e9,
    }
    E_pa = modulos_E[material]
    ancho_b = 0.60  # fondo estándar de escritorio (60 cm)
    h_m = espesor_cm / 100.0
    I_m4 = (ancho_b * (h_m ** 3)) / 12.0
    A_m2 = ancho_b * h_m
    EA_val = E_pa * A_m2
    EI_val = E_pa * I_m4

    # Conversión de cargas a Newtons (1 kg ≈ 9.81 N)
    x_pc = L_mesa * (pos_pc_pct / 100.0)
    P_pc_N = peso_pc_kg * 9.81
    q_libros_Nm = (peso_libros_kg * 9.81) / L_mesa

    ss = SystemElements(EA=EA_val, EI=EI_val)
    ss.add_element(location=[[0.0, 0.0], [x_pc, 0.0]])
    ss.add_element(location=[[x_pc, 0.0], [L_mesa, 0.0]])

    if tipo_apoyo.startswith("Patas"):
        ss.add_support_hinged(node_id=1)
        ss.add_support_roll(node_id=3)
    else:
        ss.add_support_fixed(node_id=1)
        ss.add_support_fixed(node_id=3)

    ss.point_load(node_id=2, Fy=-P_pc_N)
    if q_libros_Nm > 0:
        ss.q_load(q=-q_libros_Nm, element_id=1)
        ss.q_load(q=-q_libros_Nm, element_id=2)

    ss.solve()

    # Extracción de resultados en el punto del PC y apoyos
    res_n1 = ss.get_node_results_system(node_id=1)
    res_n2 = ss.get_node_results_system(node_id=2)
    res_n3 = ss.get_node_results_system(node_id=3)

    flecha_mm = abs(res_n2.get("uy", 0.0)) * 1000.0
    limite_mm = (L_mesa * 1000.0) / 360.0
    r_izq_kg = abs(res_n1.get("Fy", 0.0)) / 9.81
    r_der_kg = abs(res_n3.get("Fy", 0.0)) / 9.81

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Flexión bajo tu PC", f"{flecha_mm:.2f} mm")
    m2.metric("Límite recomendado (L/360)", f"{limite_mm:.2f} mm")
    m3.metric("Carga en soporte izquierdo", f"{r_izq_kg:.1f} kg")
    m4.metric("Carga en soporte derecho", f"{r_der_kg:.1f} kg")

    if flecha_mm <= limite_mm:
        st.success(f"✅ Tu tablero de **{material}** ({espesor_cm} cm) aguanta sin pandearse notablemente.")
    else:
        st.warning(f"⚠️ La tabla se dobla **{flecha_mm:.2f} mm** (supera el límite cómodo de {limite_mm:.2f} mm). Prueba aumentar el espesor o cambiar de material.")

    if diagrama_sel == "Deformada (pandéo)":
        fig_ana = ss.show_displacement(show=False)
    elif diagrama_sel == "Momento Flector":
        fig_ana = ss.show_bending_moment(show=False)
    elif diagrama_sel == "Fuerza Cortante":
        fig_ana = ss.show_shear_force(show=False)
    elif diagrama_sel == "Reacciones":
        fig_ana = ss.show_reaction_force(show=False)
    else:
        fig_ana = ss.show_structure(show=False)

    st.pyplot(fig_ana)
    plt.close(fig_ana)

    mostrar_motor(
        libreria="anastruct",
        que_hace="Ensambla y resuelve la matriz de rigidez por Elementos Finitos 2D para calcular deformaciones, cortantes, momentos y reacciones.",
        procedimiento=f"Divide el tablero de {L_mesa} m en 2 barras (rigidez EI={EI_val:.1f} N·m²), aplica {peso_pc_kg} kg puntuales en x={x_pc:.2f} m más {peso_libros_kg} kg repartidos y resuelve el sistema.",
        codigo=f"""from anastruct import SystemElements
ss = SystemElements(EA={EA_val:.2e}, EI={EI_val:.2f})
ss.add_element([[0, 0], [{x_pc:.2f}, 0]])
ss.add_element([[{x_pc:.2f}, 0], [{L_mesa:.2f}, 0]])
ss.point_load(node_id=2, Fy={-P_pc_N:.1f})
ss.solve()"""
    )

# ==============================================================================
# PESTAÑA 14: SCIKIT-LEARN (Predictor IA: Horas de Estudio vs Nota)
# ==============================================================================
with tab14:
    st.header("14. `scikit-learn`: Predictor IA de Nota según Horas de Estudio")
    st.markdown("Edita tu historial real de pruebas anteriores y mueve el deslizador para estimar qué calificación podrías sacar en tu próximo examen.")

    df_estudio_base = pd.DataFrame({
        "Evaluación": ["Prueba 1", "Taller 1", "Parcial 1", "Prueba 2", "Taller 2", "Parcial 2", "Quiz 3"],
        "Horas estudiadas": [1.0, 2.0, 3.5, 4.5, 6.0, 7.5, 9.0],
        "Nota obtenida (0-100)": [56.0, 64.0, 72.0, 77.0, 84.0, 91.0, 96.0]
    })

    df_est_edit = st.data_editor(
        df_estudio_base,
        num_rows="dynamic",
        use_container_width=True,
        hide_index=True,
        key="editor_sklearn_estudio"
    ).dropna()

    if len(df_est_edit) >= 2 and df_est_edit["Horas estudiadas"].nunique() >= 2:
        X_horas = df_est_edit[["Horas estudiadas"]].to_numpy(dtype=float)
        y_notas = df_est_edit["Nota obtenida (0-100)"].to_numpy(dtype=float)

        modelo_ia = LinearRegression().fit(X_horas, y_notas)
        pendiente = float(modelo_ia.coef_[0])
        intercepto = float(modelo_ia.intercept_)
        r2 = float(modelo_ia.score(X_horas, y_notas))

        c_mat, c_hrs = st.columns([1.2, 2])
        mat_ia = c_mat.selectbox("Próximo examen de:", MIS_MATERIAS, key="mat_ia_pred")
        horas_plan = c_hrs.slider("¿Cuántas horas planeas estudiar?", 0.0, 15.0, 5.0, 0.5)

        nota_raw = float(modelo_ia.predict([[horas_plan]])[0])
        nota_pred = float(np.clip(nota_raw, 0.0, 100.0))

        k1, k2, k3 = st.columns(3)
        k1.metric(f"Nota estimada en {mat_ia.split()[0]}", f"{nota_pred:.1f} / 100")
        k2.metric("Ganancia por cada hora extra", f"{pendiente:+.2f} pts/h")
        k3.metric("Confianza del ajuste (R²)", f"{r2:.3f}")

        if nota_pred >= 85:
            st.success("🚀 Excelente proyección: vas directo a una nota sobresaliente.")
        elif nota_pred >= 70:
            st.info("👍 Con esas horas alcanzas para aprobar, pero 1 o 2 horas extra te darían mayor margen.")
        else:
            horas_para_70 = (70.0 - intercepto) / pendiente if pendiente > 0 else 0
            st.warning(f"⚠️ Proyección bajo 70. Según tu ritmo histórico, necesitarías unas **{max(0.0, horas_para_70):.1f} horas** de estudio para asegurar el 70.")

        fig_ia, ax_ia = plt.subplots(figsize=(7.5, 3.8))
        ax_ia.scatter(X_horas, y_notas, color="#2563eb", s=65, label="Tus evaluaciones anteriores")
        x_min_g = min(float(X_horas.min()), horas_plan)
        x_max_g = max(float(X_horas.max()), horas_plan)
        x_linea = np.linspace(x_min_g, x_max_g, 60).reshape(-1, 1)
        y_linea = np.clip(modelo_ia.predict(x_linea), 0, 100)
        ax_ia.plot(x_linea, y_linea, color="#ef4444", linewidth=2, label="Tendencia aprendida (IA)")
        ax_ia.scatter([horas_plan], [nota_pred], color="#10b981", s=140, zorder=5, edgecolor="black", label=f"Predicción ({horas_plan} h → {nota_pred:.1f})")
        ax_ia.axhline(70, color="#64748b", linestyle=":", linewidth=1.3, label="Mínimo aprobación (70)")
        ax_ia.set_xlabel("Horas de estudio")
        ax_ia.set_ylabel("Calificación (0 - 100)")
        ax_ia.set_ylim(0, 105)
        ax_ia.set_title(f"Regresión Lineal — {mat_ia}")
        ax_ia.grid(True, alpha=0.35)
        ax_ia.legend()
        plt.tight_layout()
        st.pyplot(fig_ia)
        plt.close(fig_ia)

        mostrar_motor(
            libreria="scikit-learn",
            que_hace="Entrena un modelo de Machine Learning (Regresión Lineal) sobre tus datos históricos y predice resultados nuevos.",
            latex=rf"\hat{{Nota}} = {pendiente:.2f} \cdot (Horas) + {intercepto:.2f} \quad (R^2 = {r2:.3f})",
            procedimiento=f"Ajusta LinearRegression() con {len(df_est_edit)} registros y evalúa el modelo en {horas_plan} horas.",
            codigo=f"""from sklearn.linear_model import LinearRegression
modelo = LinearRegression().fit(X_horas, y_notas)
nota_pred = modelo.predict([[{horas_plan}]])[0]
r2 = modelo.score(X_horas, y_notas)"""
        )
    else:
        st.warning("Ingresa al menos 2 registros con distintas horas de estudio para entrenar el modelo.")

# ==============================================================================
# PESTAÑA 15: STREAMLIT (Checklist Diario de Hábitos y Panel de Enfoque)
# ==============================================================================
with tab15:
    st.header("15. `streamlit`: Checklist Diario de Hábitos y Enfoque")
    st.markdown("Marca tus hábitos de hoy y observa cómo Streamlit actualiza el progreso, las métricas y las recomendaciones en tiempo real.")

    col_h1, col_h2 = st.columns([1.3, 1])

    with col_h1:
        st.subheader("✅ Metas de hoy")
        habitos = {
            "Asistí / revisé mis clases del día": st.checkbox("🏫 Asistí / revisé mis clases del día", value=True),
            "Estudié al menos 1 hora sin distracciones": st.checkbox("📚 Estudié al menos 1 hora sin distracciones", value=True),
            "Avancé deberes o proyectos pendientes": st.checkbox("📝 Avancé deberes o proyectos pendientes", value=False),
            "Tomé suficiente agua (2 litros)": st.checkbox("💧 Tomé suficiente agua (2 litros)", value=True),
            "Hice ejercicio o actividad física": st.checkbox("🏋️ Hice ejercicio o actividad física", value=False),
            "Dormí bien (7+ horas anoche)": st.checkbox("😴 Dormí bien (7+ horas anoche)", value=True),
        }

    with col_h2:
        st.subheader("🎛️ Estado actual")
        energia = st.select_slider(
            "Nivel de energía hoy:",
            options=["Muy baja", "Baja", "Normal", "Alta", "Al máximo"],
            value="Alta"
        )
        modo = st.radio(
            "Enfoque principal ahora:",
            ["Estudio profundo", "Hacer deberes", "Repaso rápido", "Descanso"],
            horizontal=True
        )
        sin_celular = st.toggle("📵 Modo sin distracciones (celular en silencio)", value=True)
        nota_dia = st.text_input("Objetivo #1 que no puede faltar hoy:", placeholder="Ej. Terminar taller de Cálculo Diferencial")

    completados = sum(habitos.values())
    total_habitos = len(habitos)
    progreso = completados / total_habitos

    st.subheader(f"Progreso del día: {completados} de {total_habitos} hábitos ({progreso * 100:.0f}%)")
    st.progress(progreso)

    m1, m2, m3 = st.columns(3)
    m1.metric("Cumplimiento", f"{progreso * 100:.0f}%")
    m2.metric("Energía", energia)
    m3.metric("Modo activo", f"{modo} {'📵' if sin_celular else ''}")

    if progreso == 1.0:
        st.success("🏆 ¡Día perfecto (100%)! Cumpliste todas tus metas universitarias y personales de hoy.")
        if st.button("🎉 Celebrar día completo"):
            st.balloons()
    elif progreso >= 0.65:
        st.info("💪 Vas por muy buen camino. Te faltan pocos hábitos para cerrar el día al 100%.")
    else:
        st.warning("⚡ Aún queda día por delante: elige un solo hábito pendiente y complétalo en los próximos 25 minutos.")

    if nota_dia.strip():
        st.markdown(f"> **🎯 Prioridad principal de hoy:** {nota_dia}")

    mostrar_motor(
        libreria="streamlit",
        que_hace="Convierte código Python puro en controles web reactivos (checkbox, toggle, radio, select_slider, progress) sin escribir HTML ni JavaScript.",
        procedimiento=f"Evalúa los {total_habitos} checkboxes activos ({completados} marcados), actualiza la barra st.progress({progreso:.2f}) y dispara alertas en vivo.",
        codigo=f"""import streamlit as st
progreso = {completados} / {total_habitos}
st.progress(progreso)
energia = st.select_slider("Nivel de energía:", options=["Muy baja", "Baja", "Normal", "Alta", "Al máximo"])
sin_celular = st.toggle("Modo sin distracciones", value={sin_celular})"""
    )

# ------------------------------------------------------------------------------
# PIE DE PÁGINA GLOBAL
# ------------------------------------------------------------------------------
st.divider()
st.caption("🎓 Mi Hub Universitario (15 Librerías de Python en Streamlit) | Creado por: Daniel Espinoza Ávila")