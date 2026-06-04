import streamlit as st
import pandas as pd
import numpy as np
import altair as alt
from datetime import datetime, date, time
import time as time_lib

# ===================================================
# CONFIGURACIÓN GENERAL (DEBE SER LA PRIMERA LÍNEA)
# ===================================================

st.set_page_config(
    page_title="Componentes de Streamlit",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.logo("https://streamlit.io/images/brand/streamlit-mark-color.png") # Descomentar para ver el logo

st.title("🚀 Componentes de Streamlit (Catálogo Completo)")

st.write(
    """
    Esta aplicación muestra el arsenal completo de componentes de Streamlit,
    ordenados desde la configuración inicial hasta los componentes más avanzados,
    incluyendo manejo de estado, multimedia y control de flujo.
    """
)

# ===================================================
# FUNCIÓN AUXILIAR
# ===================================================

def show_component(title: str, description: str, code: str, 
                   render_function, show_result: bool = True):
    st.subheader(title)
    st.markdown(f"*{description}*")
    st.code(code, language="python")
    if show_result:
        st.write("### Resultado")
    
    try:
        if show_result:
            render_function()
    except AttributeError as e:
        st.error(f"Componente no disponible en tu versión de Streamlit. Error: {e}")

    st.divider()


# ===================================================
# 1. CONFIGURACIÓN DE PÁGINA Y UTILIDADES
# ===================================================
st.header("1. Configuración de Página y Utilidades")

def render_set_page_config():
    st.info("ℹ️ **Nota:** `st.set_page_config` ya fue ejecutado en la línea 12. Solo puede llamarse una vez y debe ser el primer comando de Streamlit.")

show_component(
    "st.set_page_config()",
    "Configura el título, icono, layout y barra lateral. Debe ser estrictamente el primer comando del script.",
    """
import streamlit as st
st.set_page_config(page_title="Mi App", page_icon="🧊", layout="wide")
    """,
    render_set_page_config,
    show_result=False
)

def render_logo():
    # st.info("ℹ️ Descomenta la línea 19 del código fuente para visualizar un logo en la esquina superior izquierda.")
    pass

show_component(
    "st.logo()",
    "Muestra una imagen como logotipo en la esquina superior izquierda y en la barra lateral.",
    """
import streamlit as st
st.logo("ruta_o_url_del_logo.png")
    """,
    render_logo
)

def render_echo():
    with st.echo():
        # Este código se imprime y se ejecuta simultáneamente
        mensaje = "¡Hola desde st.echo!"
        st.success(mensaje)

show_component(
    "st.echo()",
    "Dibuja en pantalla el código que contiene en su interior y luego lo ejecuta. Ideal para tutoriales.",
    """
import streamlit as st
with st.echo():
    st.write("Código visible y ejecutable")
    """,
    render_echo
)

# ===================================================
# 2. ESENCIALES Y ESCRITURA
# ===================================================
st.header("2. Esenciales y Escritura")

show_component(
    "st.write()",
    "La 'navaja suiza'. Imprime texto, datos, gráficos o casi cualquier objeto de Python de forma inteligente.",
    """
import streamlit as st
st.write("Hola Mundo")
    """,
    lambda: st.write("Hola Mundo, esto es un st.write()")
)

show_component(
    "st.text()",
    "Muestra texto plano con formato monoespaciado. Ignora HTML y Markdown.",
    """
import streamlit as st
st.text("Texto sin formato")
    """,
    lambda: st.text("Texto sin formato")
)

show_component(
    "st.markdown()",
    "Renderiza texto con formato Markdown (negritas, cursivas, listas, enlaces).",
    """
import streamlit as st
st.markdown("### Esto es **Markdown**")
    """,
    lambda: st.markdown("### Esto es **Markdown**")
)

show_component(
    "st.latex()",
    "Renderiza expresiones matemáticas complejas utilizando formato LaTeX.",
    """
import streamlit as st
st.latex(r"E = mc^2")
    """,
    lambda: st.latex(r"E = mc^2")
)

def render_html():
    st.html("<div style='padding:10px; background:teal; color:white; border-radius:10px;'>HTML inyectado de forma segura</div>")

show_component(
    "st.html()",
    "Permite inyectar y renderizar código HTML, CSS o JavaScript personalizado.",
    """
import streamlit as st
st.html("<div style='color:red;'>HTML inyectado</div>")
    """,
    render_html
)


# ===================================================
# 3. ESTRUCTURA Y LAYOUT (DISEÑO)
# ===================================================
st.header("3. Estructura y Layout")

def render_columns():
    col1, col2 = st.columns(2)
    col1.info("Columna 1")
    col2.success("Columna 2")

show_component(
    "st.columns()",
    "Divide la pantalla en múltiples columnas para alinear elementos horizontalmente.",
    """
import streamlit as st
col1, col2 = st.columns(2)
col1.info("Columna 1")
col2.success("Columna 2")
    """,
    render_columns
)

def render_sidebar():
    st.sidebar.title("Menú lateral")
    st.sidebar.write("Controles globales.")
    st.write("Revisa el menú lateral a tu izquierda 👈")

show_component(
    "st.sidebar",
    "Panel lateral fijo, ideal para colocar controles de navegación o filtros globales.",
    """
import streamlit as st
st.sidebar.title("Menú lateral")
    """,
    render_sidebar
)

def render_container():
    with st.container(border=True):
        st.write("Agrupación lógica de elementos.")
        st.button("Botón en contenedor", key="btn_cont")

show_component(
    "st.container()",
    "Crea un contenedor invisible (o con bordes) para agrupar elementos gráficamente.",
    """
import streamlit as st
with st.container(border=True):
    st.write("Agrupación lógica de elementos.")
    """,
    render_container
)

def render_tabs():
    tab1, tab2 = st.tabs(["📝 Formulario", "📈 Métricas"])
    
    with tab1:
        st.write("Complete sus datos aquí:")
        nombre = st.text_input("Nombre", key="tab_input")
        if st.button("Guardar", key="tab_btn"):
            st.success(f"Guardado: {nombre}")
            
    with tab2:
        st.write("Métricas de rendimiento:")
        col1, col2 = st.columns(2)
        col1.metric("Ventas", "$5,000", "+12%")
        col2.metric("Visitas", "1,200", "-5%", delta_color="inverse")

show_component(
    "st.tabs()",
    "Crea pestañas de navegación horizontales. Puedes usar 'with' para inyectar múltiples componentes dentro de cada una.",
    """
import streamlit as st

tab1, tab2 = st.tabs(["📝 Formulario", "📈 Métricas"])

with tab1:
    st.write("Complete sus datos aquí:")
    nombre = st.text_input("Nombre")
    if st.button("Guardar"):
        st.success(f"Guardado: {nombre}")
        
with tab2:
    st.write("Métricas de rendimiento:")
    col1, col2 = st.columns(2)
    col1.metric("Ventas", "$5,000", "+12%")
    col2.metric("Visitas", "1,200", "-5%")
    """,
    render_tabs
)

def render_expander():
    with st.expander("Haz clic para expandir"):
        st.write("Este contenido estaba oculto.")

show_component(
    "st.expander()",
    "Contenedor expandible/colapsable, perfecto para ocultar detalles secundarios.",
    """
import streamlit as st
with st.expander("Haz clic para expandir"):
    st.write("Contenido oculto.")
    """,
    render_expander
)

def render_popover():
    with st.popover("Abrir Popover"):
        st.write("Menú flotante contextual.")

show_component(
    "st.popover()",
    "Muestra un botón que despliega un contenedor flotante tipo tooltip enriquecido.",
    """
import streamlit as st
with st.popover("Abrir Popover"):
    st.write("Menú flotante contextual.")
    """,
    render_popover
)


# ===================================================
# 4. INTERACCIÓN Y INPUTS
# ===================================================
st.header("4. Interacción y Entradas (Inputs)")

def render_button():
    if st.button("Haz clic aquí", key="btn_click"):
        st.success("¡Botón presionado!")

show_component(
    "st.button()",
    "Muestra un botón interactivo que devuelve True únicamente en el instante en que es clickeado.",
    """
import streamlit as st
if st.button("Haz clic aquí"):
    st.success("¡Botón presionado!")
    """,
    render_button
)

def render_text_input():
    nombre = st.text_input("Ingrese su nombre", key="t_input")
    if nombre: st.write(f"Hola {nombre}")

show_component(
    "st.text_input()",
    "Campo de texto de una sola línea para que el usuario ingrese caracteres.",
    """
import streamlit as st
nombre = st.text_input("Ingrese su nombre")
    """,
    render_text_input
)

def render_number_input():
    edad = st.number_input("Ingrese su edad", min_value=0, max_value=120, key="n_input")

show_component(
    "st.number_input()",
    "Campo numérico con controles de incremento y decremento.",
    """
import streamlit as st
edad = st.number_input("Ingrese su edad", min_value=0, max_value=120)
    """,
    render_number_input
)

def render_selectbox():
    opcion = st.selectbox("Seleccione un framework", ["FastAPI", "Django", "Flask"], key="s_box")

show_component(
    "st.selectbox()",
    "Menú desplegable para seleccionar una única opción de una lista.",
    """
import streamlit as st
opcion = st.selectbox("Seleccione", ["FastAPI", "Django", "Flask"])
    """,
    render_selectbox
)

def render_multiselect():
    ops = st.multiselect("Tecnologías", ["Docker", "Linux", "Kubernetes"], key="m_select")

show_component(
    "st.multiselect()",
    "Menú desplegable que permite seleccionar múltiples opciones (devuelve una lista).",
    """
import streamlit as st
ops = st.multiselect("Tecnologías", ["Docker", "Linux", "Kubernetes"])
    """,
    render_multiselect
)

def render_radio():
    genero = st.radio("Perfil", ["Dev", "Data", "DevOps"], key="r_radio")

show_component(
    "st.radio()",
    "Grupo de botones de radio para seleccionar forzosamente una sola opción visible.",
    """
import streamlit as st
perfil = st.radio("Perfil", ["Dev", "Data", "DevOps"])
    """,
    render_radio
)

def render_checkbox():
    st.checkbox("Aceptar términos", key="c_box")

show_component(
    "st.checkbox()",
    "Casilla de verificación que devuelve un valor booleano (True/False).",
    """
import streamlit as st
acepta = st.checkbox("Aceptar términos")
    """,
    render_checkbox
)

def render_toggle():
    st.toggle("Modo oscuro", key="t_toggle")

show_component(
    "st.toggle()",
    "Interruptor (switch) de encendido/apagado, funciona como un checkbox estilizado.",
    """
import streamlit as st
estado = st.toggle("Modo oscuro")
    """,
    render_toggle
)

def render_slider():
    st.slider("Rango numérico", 0, 100, (25, 75), key="s_slider")

show_component(
    "st.slider()",
    "Control deslizante para elegir un número o un rango numérico (min, max).",
    """
import streamlit as st
rango = st.slider("Rango numérico", 0, 100, (25, 75))
    """,
    render_slider
)

def render_select_slider():
    st.select_slider("Nivel", options=["Bajo", "Medio", "Alto"], key="ss_slider")

show_component(
    "st.select_slider()",
    "Control deslizante que acepta valores no numéricos discretos.",
    """
import streamlit as st
nivel = st.select_slider("Nivel", options=["Bajo", "Medio", "Alto"])
    """,
    render_select_slider
)

def render_text_area():
    st.text_area("Comentario", key="ta_area")

show_component(
    "st.text_area()",
    "Campo de texto multilinea, ideal para párrafos largos.",
    """
import streamlit as st
comentario = st.text_area("Comentario")
    """,
    render_text_area
)

def render_date_time():
    st.date_input("Fecha", value=date.today(), key="d_input")
    st.time_input("Hora", value=time(12, 0), key="ti_input")

show_component(
    "st.date_input() / st.time_input()",
    "Selectores interactivos para calendarios y relojes.",
    """
import streamlit as st
from datetime import date, time
st.date_input("Fecha", value=date.today())
st.time_input("Hora", value=time(12, 0))
    """,
    render_date_time
)

def render_color_picker():
    st.color_picker("Color", key="c_picker")

show_component(
    "st.color_picker()",
    "Abre el selector de colores nativo del sistema operativo y devuelve el código HEX.",
    """
import streamlit as st
color = st.color_picker("Color")
    """,
    render_color_picker
)


# ===================================================
# 5. FORMULARIOS Y CARGA DE ARCHIVOS
# ===================================================
st.header("5. Formularios y Archivos")

def render_form():
    with st.form("demo_form"):
        st.write("Dentro del formulario")
        st.text_input("Usuario", key="f_user")
        submit = st.form_submit_button("Enviar")
        if submit: st.success("Enviado")

show_component(
    "st.form() & st.form_submit_button()",
    "Agrupa múltiples inputs y congela su reactividad hasta presionar el botón de envío.",
    """
import streamlit as st
with st.form("demo_form"):
    st.text_input("Usuario")
    submit = st.form_submit_button("Enviar")
    """,
    render_form
)

def render_file_uploader():
    st.file_uploader("Sube un archivo", key="f_up")

show_component(
    "st.file_uploader()",
    "Zona para arrastrar y cargar archivos locales a la memoria de la aplicación.",
    """
import streamlit as st
archivo = st.file_uploader("Sube un archivo")
    """,
    render_file_uploader
)

def render_download():
    st.download_button("Descargar TXT", data="Datos", file_name="datos.txt", key="d_btn")

show_component(
    "st.download_button()",
    "Permite descargar un string, DataFrame o bytes al disco local del usuario.",
    """
import streamlit as st
st.download_button("Descargar", data="Datos", file_name="datos.txt")
    """,
    render_download
)

def render_link_button():
    st.link_button("Documentación", "https://docs.streamlit.io", key="l_btn")

show_component(
    "st.link_button()",
    "Botón estilizado que redirige directamente a una URL externa.",
    """
import streamlit as st
st.link_button("Documentación", "https://docs.streamlit.io")
    """,
    render_link_button
)


# ===================================================
# 6. DATOS Y TABLAS
# ===================================================
st.header("6. Datos y Tablas")

def render_dataframe():
    df = pd.DataFrame(np.random.randn(3, 3), columns=["A", "B", "C"])
    st.dataframe(df)

show_component(
    "st.dataframe()",
    "Renderiza un DataFrame interactivo (scroll, ordenamiento, búsqueda).",
    """
import streamlit as st
import pandas as pd
import numpy as np

df = pd.DataFrame(np.random.randn(3, 3), columns=["A", "B", "C"])
st.dataframe(df)
    """,
    render_dataframe
)

def render_table():
    df = pd.DataFrame({"Nombre": ["Ana", "Luis"], "Edad": [20, 25]})
    st.table(df)

show_component(
    "st.table()",
    "Renderiza una tabla estática. Ideal para conjuntos de datos pequeños que requieren ser leídos en su totalidad.",
    """
import streamlit as st
import pandas as pd

df = pd.DataFrame({"Nombre": ["Ana", "Luis"], "Edad": [20, 25]})
st.table(df)
    """,
    render_table
)

def render_data_editor():
    df = pd.DataFrame({"Nombre": ["Ana", "Luis"], "Activo": [True, False]})
    st.data_editor(df, key="d_editor")

show_component(
    "st.data_editor()",
    "DataFrame interactivo que permite editar celdas como en Excel.",
    """
import streamlit as st
import pandas as pd

df = pd.DataFrame({"Nombre": ["Ana", "Luis"], "Activo": [True, False]})
st.data_editor(df)
    """,
    render_data_editor
)

def render_json():
    data = {"nombre": "Víctor", "edad": 25, "backend": True}
    st.json(data)

show_component(
    "st.json()",
    "Renderiza un diccionario de Python o un string JSON de forma formateada y colapsable.",
    """
import streamlit as st
data = {"nombre": "Víctor", "edad": 25, "backend": True}
st.json(data)
    """,
    render_json
)

def render_metric():
    col1, col2 = st.columns(2)
    col1.metric("Ventas", "$12,000", "8%")
    col2.metric("Gastos", "$4,000", "-2%", delta_color="inverse")

show_component(
    "st.metric()",
    "Muestra una métrica clave con indicador de delta (variación positiva/negativa).",
    """
import streamlit as st
st.metric("Ventas", "$12,000", "8%")
    """,
    render_metric
)


# ===================================================
# 7. GRÁFICOS Y MAPAS
# ===================================================
st.header("7. Gráficos y Mapas")

def render_charts():
    chart_data = pd.DataFrame(np.random.randn(10, 3), columns=["A", "B", "C"])
    st.line_chart(chart_data, height=150)
    st.bar_chart(chart_data, height=150)
    st.area_chart(chart_data, height=150)

show_component(
    "Gráficos nativos: line_chart, bar_chart, area_chart",
    "Funciones ultrarrápidas para generar gráficos sin configurar librerías externas.",
    """
import streamlit as st
import pandas as pd
import numpy as np

chart_data = pd.DataFrame(np.random.randn(10, 3), columns=["A", "B", "C"])
st.line_chart(chart_data)
st.bar_chart(chart_data)
st.area_chart(chart_data)
    """,
    render_charts
)

def render_altair_chart():
    df = pd.DataFrame({"x": [1, 2, 3], "y": [10, 15, 7]})
    chart = alt.Chart(df).mark_line().encode(x="x", y="y")
    # ✅ Cambio aplicado: de use_container_width=True a width="stretch"
    st.altair_chart(chart, width="stretch")

show_component(
    "st.altair_chart()",
    "Renderiza gráficos avanzados creados con la librería Altair.",
    """
import streamlit as st
import altair as alt
import pandas as pd

df = pd.DataFrame({"x": [1, 2, 3], "y": [10, 15, 7]})
chart = alt.Chart(df).mark_line().encode(x="x", y="y")
# ✅ Usamos width="stretch" para evitar el warning
st.altair_chart(chart, width="stretch")
    """,
    render_altair_chart
)

def render_map():
    map_data = pd.DataFrame(np.random.randn(50, 2) / [50, 50] + [-2.17, -79.92], columns=["lat", "lon"])
    st.map(map_data)

show_component(
    "st.map()",
    "Dibuja un mapa interactivo con puntos esparcidos basados en coordenadas (latitud y longitud).",
    """
import streamlit as st
import pandas as pd
import numpy as np

map_data = pd.DataFrame(
    np.random.randn(50, 2) / [50, 50] + [-2.17, -79.92], 
    columns=["lat", "lon"]
)
st.map(map_data)
    """,
    render_map
)


# ===================================================
# 8. MULTIMEDIA
# ===================================================
st.header("8. Multimedia")

def render_media():
    st.image("https://streamlit.io/images/brand/streamlit-logo-primary-colormark-darktext.png", width=150)

show_component(
    "st.image() / st.video()",
    "Incrusta imágenes y reproductores de video mediante URLs o archivos locales.",
    """
import streamlit as st
st.image("url_imagen.png")
st.video("url_video.mp4")
    """,
    render_media
)

def render_audio():
    st.audio("https://actions.google.com/sounds/v1/alarms/beep_short.ogg")

show_component(
    "st.audio()",
    "Muestra un reproductor de audio nativo del navegador.",
    """
import streamlit as st
st.audio("ruta_al_audio.mp3")
    """,
    render_audio
)

def render_camera():
    st.write("(Cámara lista para activarse)")

show_component(
    "st.camera_input()",
    "Abre la cámara web para tomar una foto y procesarla en Python.",
    """
import streamlit as st
foto = st.camera_input("Tómate una foto")
if foto:
    st.image(foto)
    """,
    render_camera
)


# ===================================================
# 9. FEEDBACK Y NOTIFICACIONES
# ===================================================
st.header("9. Feedback y Notificaciones")

def render_alerts():
    st.success("Éxito")
    st.error("Error")
    st.warning("Advertencia")
    st.info("Info")

show_component(
    "Alertas (success, error, warning, info)",
    "Cajas de mensajes coloreadas para informar al usuario.",
    """
import streamlit as st
st.success("Éxito!")
st.error("Error crítico")
    """,
    render_alerts
)

def render_spinner():
    if st.button("Ejecutar Spinner", key="btn_sp"):
        with st.spinner("Procesando..."):
            time_lib.sleep(1)
        st.success("¡Hecho!")

show_component(
    "st.spinner()",
    "Círculo de carga temporal mientras se ejecuta el bloque interior.",
    """
import streamlit as st
import time

with st.spinner("Procesando..."):
    time.sleep(2)
    """,
    render_spinner
)

def render_progress():
    if st.button("Cargar barra", key="btn_pr"):
        bar = st.progress(0)
        for i in range(100):
            bar.progress(i + 1)
            time_lib.sleep(0.01)

show_component(
    "st.progress()",
    "Barra de progreso actualizable dinámicamente en bucles.",
    """
import streamlit as st
import time

bar = st.progress(0)
for i in range(100):
    bar.progress(i + 1)
    time.sleep(0.01)
    """,
    render_progress
)

def render_toast():
    if st.button("Mostrar Toast", key="btn_toast"):
        st.toast("Guardado!", icon="🍞")

show_component(
    "st.toast()",
    "Notificación emergente efímera en la esquina inferior derecha.",
    """
import streamlit as st
st.toast("Guardado!", icon="🍞")
    """,
    render_toast
)

def render_status():
    if st.button("Procesar Estado", key="btn_st"):
        with st.status("Descargando...", expanded=True) as status:
            time_lib.sleep(0.5)
            status.update(label="¡Completo!", state="complete", expanded=False)

show_component(
    "st.status()",
    "Contenedor interactivo que lista el progreso de una tarea paso a paso.",
    """
import streamlit as st
import time

with st.status("Descargando..."):
    time.sleep(1)
    """,
    render_status
)


# ===================================================
# 10. ELEMENTOS DE CHAT
# ===================================================
st.header("10. Elementos de Chat")

def render_chat():
    with st.chat_message("user"):
        st.write("¡Hola, IA!")
    with st.chat_message("assistant"):
        st.write("¡Hola! ¿En qué ayudo?")

show_component(
    "st.chat_message()",
    "Dibuja un mensaje de chat estilizado con su respectivo avatar.",
    """
import streamlit as st
with st.chat_message("user"):
    st.write("¡Hola, IA!")
with st.chat_message("assistant"):
    st.write("¡Hola!")
    """,
    render_chat
)

show_component(
    "st.chat_input()",
    "Campo especial anclado en la parte inferior de la pantalla para interfaces de chat.",
    """
import streamlit as st
mensaje = st.chat_input("Escribe...")
if mensaje:
    st.write(mensaje)
    """,
    lambda: st.info("st.chat_input() se dibuja por defecto al final de la pantalla.")
)


# ===================================================
# 11. MANEJO DE ESTADO, FLUJO Y AVANZADOS
# ===================================================
st.header("11. Estado, Control de Flujo y Avanzados")

def render_session_state():
    if "contador" not in st.session_state:
        st.session_state.contador = 0
    if st.button("Incrementar", key="btn_ss"):
        st.session_state.contador += 1
    st.write(f"Contador: {st.session_state.contador}")

show_component(
    "st.session_state",
    "Diccionario global que sobrevive a las recargas del script, permitiendo guardar variables.",
    """
import streamlit as st

if "contador" not in st.session_state:
    st.session_state.contador = 0

if st.button("Incrementar"):
    st.session_state.contador += 1
    """,
    render_session_state
)

def render_empty():
    placeholder = st.empty()
    placeholder.info("Texto original")
    if st.button("Reemplazar Empty", key="btn_emp"):
        placeholder.success("¡Reemplazado!")

show_component(
    "st.empty()",
    "Reserva un bloque en la interfaz que puedes reescribir o vaciar más adelante.",
    """
import streamlit as st
placeholder = st.empty()
placeholder.info("Texto original")
# Más adelante...
placeholder.success("¡Reemplazado!")
    """,
    render_empty
)

def render_stop():
    if st.button("Ejecutar st.stop()", key="btn_stop"):
        st.warning("El script se detuvo")
        st.stop()
        st.write("Esto nunca se imprime.")

show_component(
    "st.stop()",
    "Interrumpe la ejecución del script inmediatamente. Ideal para validaciones tempranas.",
    """
import streamlit as st
st.stop()
    """,
    render_stop
)

def render_rerun():
    if st.button("Forzar Recarga (st.rerun)", key="btn_rerun"):
        st.rerun()

show_component(
    "st.rerun()",
    "Fuerza a Streamlit a reiniciar todo el script desde la línea 1 programáticamente.",
    """
import streamlit as st
st.rerun()
    """,
    render_rerun
)

@st.dialog("Ventana Emergente")
def modal_demo():
    st.write("Contenido interno.")
    if st.button("Cerrar Modal", key="btn_mod"):
        st.rerun()

def render_dialog():
    if st.button("Abrir st.dialog", key="btn_dlg"):
        modal_demo()

show_component(
    "st.dialog()",
    "Decorador que convierte una función en un Modal (ventana emergente).",
    """
import streamlit as st

@st.dialog("Ventana")
def modal_demo():
    st.write("Contenido.")

if st.button("Abrir"):
    modal_demo()
    """,
    render_dialog
)

@st.fragment
def fragment_demo():
    st.write("Fragmento independiente.")
    st.button("Botón Fragmento", key="btn_frag")

def render_fragment():
    fragment_demo()

show_component(
    "st.fragment()",
    "Decorador que permite que un bloque de código se ejecute sin recargar toda la página.",
    """
import streamlit as st

@st.fragment
def fragment_demo():
    st.button("Botón")

fragment_demo()
    """,
    render_fragment
)

def render_pills():
    st.pills("Tag:", ["Python", "Streamlit", "IA"], default="Streamlit", key="p_pill")

show_component(
    "st.pills()",
    "Botones en forma de 'pastilla', como etiquetas seleccionables.",
    """
import streamlit as st
seleccion = st.pills("Tag:", ["Python", "Streamlit", "IA"])
    """,
    render_pills
)

def render_badge():
    try:
        getattr(st, 'badge', lambda x: st.markdown(f"**Badge:** {x}"))("Nuevo")
    except:
        st.write("Badge")

show_component(
    "st.badge()",
    "Muestra una pequeña etiqueta decorativa o insignia.",
    """
import streamlit as st
st.badge("Nuevo")
    """,
    render_badge
)

# ===================================================
# FOOTER
# ===================================================

st.divider()
st.caption(f"Demo completa creada con Streamlit • Actualizada: {datetime.now().strftime('%Y-%m-%d %H:%M')}")