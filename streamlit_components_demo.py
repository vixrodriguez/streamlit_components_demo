import streamlit as st
import pandas as pd
import numpy as np
import altair as alt
from datetime import datetime, date, time

# ===================================================
# CONFIGURACIÓN GENERAL
# ===================================================

st.set_page_config(
    page_title="Componentes de Streamlit",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 Componentes de Streamlit")

st.write(
    """
    Esta aplicación muestra múltiples componentes de Streamlit.
    
    Cada ejemplo incluye:
    - Código completo
    - Variables necesarias
    - Preparación de datos
    - Resultado final
    """
)

# ===================================================
# FUNCIÓN AUXILIAR
# ===================================================

def show_component(
    title: str,
    code: str,
    render_function
):
    st.subheader(title)

    st.code(
        code,
        language="python"
    )

    st.write("### Resultado")

    render_function()

    st.divider()


# ===================================================
# TEXTO
# ===================================================

st.header("📝 Componentes de Texto")

text_code = """
import streamlit as st

st.text("Esto es un st.text()")
"""

def render_text():
    st.text("Esto es un st.text()")

show_component(
    "st.text()",
    text_code,
    render_text
)

write_code = """
import streamlit as st

st.write("Esto es un st.write()")
"""

def render_write():
    st.write("Esto es un st.write()")

show_component(
    "st.write()",
    write_code,
    render_write
)

markdown_code = """
import streamlit as st

st.markdown("### Esto es Markdown")
"""

def render_markdown():
    st.markdown("### Esto es Markdown")

show_component(
    "st.markdown()",
    markdown_code,
    render_markdown
)

latex_code = r"""
import streamlit as st

st.latex(r"E = mc^2")
"""

def render_latex():
    st.latex(r"E = mc^2")

show_component(
    "st.latex()",
    latex_code,
    render_latex
)

# ===================================================
# ALERTAS
# ===================================================

st.header("🚨 Alertas")

success_code = """
import streamlit as st

st.success("Operación realizada correctamente")
"""

def render_success():
    st.success("Operación realizada correctamente")

show_component(
    "st.success()",
    success_code,
    render_success
)

error_code = """
import streamlit as st

st.error("Ocurrió un error")
"""

def render_error():
    st.error("Ocurrió un error")

show_component(
    "st.error()",
    error_code,
    render_error
)

warning_code = """
import streamlit as st

st.warning("Advertencia del sistema")
"""

def render_warning():
    st.warning("Advertencia del sistema")

show_component(
    "st.warning()",
    warning_code,
    render_warning
)

info_code = """
import streamlit as st

st.info("Información importante")
"""

def render_info():
    st.info("Información importante")

show_component(
    "st.info()",
    info_code,
    render_info
)

# ===================================================
# INPUTS
# ===================================================

st.header("🎛️ Inputs")

text_input_code = """
import streamlit as st

nombre = st.text_input(
    "Ingrese su nombre"
)

st.write(
    f"Hola {nombre}"
)
"""

def render_text_input():
    nombre = st.text_input(
        "Ingrese su nombre"
    )

    st.write(
        f"Hola {nombre}"
    )

show_component(
    "st.text_input()",
    text_input_code,
    render_text_input
)

number_input_code = """
import streamlit as st

edad = st.number_input(
    "Ingrese su edad",
    min_value=0,
    max_value=100
)

st.write(
    f"Edad: {edad}"
)
"""

def render_number_input():
    edad = st.number_input(
        "Ingrese su edad",
        min_value=0,
        max_value=100
    )

    st.write(
        f"Edad: {edad}"
    )

show_component(
    "st.number_input()",
    number_input_code,
    render_number_input
)

slider_code = """
import streamlit as st

valor = st.slider(
    "Seleccione un valor",
    0,
    100,
    50
)

st.write(valor)
"""

def render_slider():
    valor = st.slider(
        "Seleccione un valor",
        0,
        100,
        50
    )

    st.write(valor)

show_component(
    "st.slider()",
    slider_code,
    render_slider
)

checkbox_code = """
import streamlit as st

acepta = st.checkbox(
    "Aceptar términos"
)

st.write(acepta)
"""

def render_checkbox():
    acepta = st.checkbox(
        "Aceptar términos"
    )

    st.write(acepta)

show_component(
    "st.checkbox()",
    checkbox_code,
    render_checkbox
)

selectbox_code = """
import streamlit as st

framework = st.selectbox(
    "Seleccione un framework",
    [
        "FastAPI",
        "Django",
        "Flask"
    ]
)

st.write(
    f"Seleccionaste: {framework}"
)
"""

def render_selectbox():
    framework = st.selectbox(
        "Seleccione un framework",
        [
            "FastAPI",
            "Django",
            "Flask"
        ]
    )

    st.write(
        f"Seleccionaste: {framework}"
    )

show_component(
    "st.selectbox()",
    selectbox_code,
    render_selectbox
)

multiselect_code = """
import streamlit as st

tecnologias = st.multiselect(
    "Tecnologías",
    [
        "Docker",
        "Linux",
        "Kubernetes"
    ]
)

st.write(tecnologias)
"""

def render_multiselect():
    tecnologias = st.multiselect(
        "Tecnologías",
        [
            "Docker",
            "Linux",
            "Kubernetes"
        ]
    )

    st.write(tecnologias)

show_component(
    "st.multiselect()",
    multiselect_code,
    render_multiselect
)

date_input_code = """
from datetime import date
import streamlit as st

fecha = st.date_input(
    "Seleccione una fecha",
    value=date.today()
)

st.write(fecha)
"""

def render_date_input():
    fecha = st.date_input(
        "Seleccione una fecha",
        value=date.today()
    )

    st.write(fecha)

show_component(
    "st.date_input()",
    date_input_code,
    render_date_input
)

time_input_code = """
from datetime import time
import streamlit as st

hora = st.time_input(
    "Seleccione una hora",
    value=time(12, 0)
)

st.write(hora)
"""

def render_time_input():
    hora = st.time_input(
        "Seleccione una hora",
        value=time(12, 0)
    )

    st.write(hora)

show_component(
    "st.time_input()",
    time_input_code,
    render_time_input
)

color_picker_code = """
import streamlit as st

color = st.color_picker(
    "Seleccione un color"
)

st.write(color)
"""

def render_color_picker():
    color = st.color_picker(
        "Seleccione un color"
    )

    st.write(color)

show_component(
    "st.color_picker()",
    color_picker_code,
    render_color_picker
)

# ===================================================
# BOTONES
# ===================================================

st.header("🔘 Botones")

button_code = """
import streamlit as st

if st.button("Haz clic"):
    st.success("Botón presionado")
"""

def render_button():
    if st.button("Haz clic"):
        st.success("Botón presionado")

show_component(
    "st.button()",
    button_code,
    render_button
)

# ===================================================
# FORMULARIOS
# ===================================================

st.header("📋 Formularios")

form_code = """
import streamlit as st

with st.form("mi_formulario"):

    usuario = st.text_input(
        "Usuario"
    )

    correo = st.text_input(
        "Correo"
    )

    enviar = st.form_submit_button(
        "Enviar"
    )

    if enviar:
        st.success(
            f"Formulario enviado por {usuario}"
        )
"""

def render_form():
    with st.form("mi_formulario"):

        usuario = st.text_input(
            "Usuario"
        )

        correo = st.text_input(
            "Correo"
        )

        enviar = st.form_submit_button(
            "Enviar"
        )

        if enviar:
            st.success(
                f"Formulario enviado por {usuario}"
            )

show_component(
    "st.form()",
    form_code,
    render_form
)

# ===================================================
# DATAFRAMES
# ===================================================

st.header("📊 DataFrames")

dataframe_code = """
import pandas as pd
import numpy as np
import streamlit as st

df = pd.DataFrame(
    np.random.randn(5, 3),
    columns=["A", "B", "C"]
)

st.dataframe(df)
"""

def render_dataframe():
    df = pd.DataFrame(
        np.random.randn(5, 3),
        columns=["A", "B", "C"]
    )

    st.dataframe(df)

show_component(
    "st.dataframe()",
    dataframe_code,
    render_dataframe
)

table_code = """
import pandas as pd
import streamlit as st

df = pd.DataFrame({
    "Nombre": ["Ana", "Luis", "Carlos"],
    "Edad": [20, 25, 30]
})

st.table(df)
"""

def render_table():
    df = pd.DataFrame({
        "Nombre": ["Ana", "Luis", "Carlos"],
        "Edad": [20, 25, 30]
    })

    st.table(df)

show_component(
    "st.table()",
    table_code,
    render_table
)

# ===================================================
# MÉTRICAS
# ===================================================

st.header("📈 Métricas")

metric_code = """
import streamlit as st

st.metric(
    label="Ventas",
    value="$5000",
    delta="+15%"
)
"""

def render_metric():
    st.metric(
        label="Ventas",
        value="$5000",
        delta="+15%"
    )

show_component(
    "st.metric()",
    metric_code,
    render_metric
)

# ===================================================
# GRÁFICOS
# ===================================================

st.header("📉 Gráficos")

line_chart_code = """
import pandas as pd
import numpy as np
import streamlit as st

chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=["A", "B", "C"]
)

st.line_chart(chart_data)
"""

def render_line_chart():
    chart_data = pd.DataFrame(
        np.random.randn(20, 3),
        columns=["A", "B", "C"]
    )

    st.line_chart(chart_data)

show_component(
    "st.line_chart()",
    line_chart_code,
    render_line_chart
)

bar_chart_code = """
import pandas as pd
import numpy as np
import streamlit as st

chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=["A", "B", "C"]
)

st.bar_chart(chart_data)
"""

def render_bar_chart():
    chart_data = pd.DataFrame(
        np.random.randn(20, 3),
        columns=["A", "B", "C"]
    )

    st.bar_chart(chart_data)

show_component(
    "st.bar_chart()",
    bar_chart_code,
    render_bar_chart
)

area_chart_code = """
import pandas as pd
import numpy as np
import streamlit as st

chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=["A", "B", "C"]
)

st.area_chart(chart_data)
"""

def render_area_chart():
    chart_data = pd.DataFrame(
        np.random.randn(20, 3),
        columns=["A", "B", "C"]
    )

    st.area_chart(chart_data)

show_component(
    "st.area_chart()",
    area_chart_code,
    render_area_chart
)

altair_chart_code = """
import pandas as pd
import altair as alt
import streamlit as st

df = pd.DataFrame({
    "x": [1, 2, 3, 4],
    "y": [10, 15, 7, 20]
})

chart = (
    alt.Chart(df)
    .mark_line()
    .encode(
        x="x",
        y="y"
    )
)

st.altair_chart(chart)
"""

def render_altair_chart():
    df = pd.DataFrame({
        "x": [1, 2, 3, 4],
        "y": [10, 15, 7, 20]
    })

    chart = (
        alt.Chart(df)
        .mark_line()
        .encode(
            x="x",
            y="y"
        )
    )

    st.altair_chart(
        chart,
        width="stretch"
    )

show_component(
    "st.altair_chart()",
    altair_chart_code,
    render_altair_chart
)

# ===================================================
# MEDIA
# ===================================================

st.header("🖼️ Media")

image_code = """
import streamlit as st

st.image(
    "https://streamlit.io/images/brand/streamlit-logo-primary-colormark-darktext.png",
    width=300
)
"""

def render_image():
    st.image(
        "https://streamlit.io/images/brand/streamlit-logo-primary-colormark-darktext.png",
        width=300
    )

show_component(
    "st.image()",
    image_code,
    render_image
)

video_code = """
import streamlit as st

st.video(
    "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
)
"""

def render_video():
    st.video(
        "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    )

show_component(
    "st.video()",
    video_code,
    render_video
)

# ===================================================
# FILE UPLOADER
# ===================================================

st.header("📂 Upload de Archivos")

file_uploader_code = """
import streamlit as st

archivo = st.file_uploader(
    "Sube un archivo"
)

if archivo:
    st.write(archivo.name)
"""

def render_file_uploader():
    archivo = st.file_uploader(
        "Sube un archivo"
    )

    if archivo:
        st.write(archivo.name)

show_component(
    "st.file_uploader()",
    file_uploader_code,
    render_file_uploader
)

# ===================================================
# MAPA
# ===================================================

st.header("🗺️ Mapas")

map_code = """
import pandas as pd
import numpy as np
import streamlit as st

map_data = pd.DataFrame(
    np.random.randn(100, 2) / [50, 50]
    + [-2.17, -79.92],
    columns=["lat", "lon"]
)

st.map(map_data)
"""

def render_map():
    map_data = pd.DataFrame(
        np.random.randn(100, 2) / [50, 50]
        + [-2.17, -79.92],
        columns=["lat", "lon"]
    )

    st.map(map_data)

show_component(
    "st.map()",
    map_code,
    render_map
)

# ===================================================
# SESSION STATE
# ===================================================

st.header("🧠 Session State")

session_state_code = """
import streamlit as st

if "contador" not in st.session_state:
    st.session_state.contador = 0

if st.button("Incrementar contador"):
    st.session_state.contador += 1

st.write(
    f"Contador: {st.session_state.contador}"
)
"""

def render_session_state():
    if "contador" not in st.session_state:
        st.session_state.contador = 0

    if st.button("Incrementar contador"):
        st.session_state.contador += 1

    st.write(
        f"Contador: {st.session_state.contador}"
    )

show_component(
    "st.session_state",
    session_state_code,
    render_session_state
)

# ===================================================
# JSON
# ===================================================

st.header("🔧 JSON")

json_code = """
import streamlit as st

data = {
    "nombre": "Víctor",
    "edad": 25,
    "backend": True
}

st.json(data)
"""

def render_json():
    data = {
        "nombre": "Víctor",
        "edad": 25,
        "backend": True
    }

    st.json(data)

show_component(
    "st.json()",
    json_code,
    render_json
)

# ===================================================
# SIDEBAR
# ===================================================

st.header("📚 Sidebar")

sidebar_code = """
import streamlit as st

st.sidebar.title("Menú lateral")

opcion = st.sidebar.selectbox(
    "Seleccione una opción",
    [
        "Inicio",
        "Perfil",
        "Configuración"
    ]
)

st.sidebar.write(
    f"Seleccionaste: {opcion}"
)
"""

def render_sidebar():

    st.sidebar.title("Menú lateral")

    opcion = st.sidebar.selectbox(
        "Seleccione una opción",
        [
            "Inicio",
            "Perfil",
            "Configuración"
        ],
        key="sidebar_selectbox"
    )

    st.sidebar.write(
        f"Seleccionaste: {opcion}"
    )

    st.write(
        "El sidebar aparece en el panel lateral izquierdo."
    )

show_component(
    "st.sidebar",
    sidebar_code,
    render_sidebar
)

# ===================================================
# FOOTER
# ===================================================

st.divider()

st.caption(
    f"Demo creada con Streamlit • {datetime.now()}"
)
