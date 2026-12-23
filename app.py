import streamlit as st

BASE_URL = "https://raw.githubusercontent.com/Redroot80/La-maldicion-del-horizonte/main/assets"

# ==============================================================================
# BLOQUE 1: MOTOR CRIPTOGRÁFICO Y UTILIDADES
# ==============================================================================

def cifrar_rot(texto: str, desplazamiento: int) -> str:
    resultado = []
    for char in texto.upper():
        if "A" <= char <= "Z":
            nueva_pos = (ord(char) - ord("A") + desplazamiento) % 26
            resultado.append(chr(ord("A") + nueva_pos))
        else:
            resultado.append(char)
    return "".join(resultado)


# ==============================================================================
# BLOQUE 2: DATOS DEL MUNDO, OBJETOS Y EXPLORACIÓN
# ==============================================================================

OBJETOS_INFO = {
    "Diario de Blackthorn": (
        "📜 Páginas quemadas por el salitre. Una nota al margen dice: "
        "'El año en que zarpamos: 1715, hace tanto tiempo de aquello...'."
    ),
    "Catalejo Roto": (
        "🔭 Un catalejo de latón con la lente agrietada. Grabado en el borde metálico se lee: "
        "'Cuando la luna despierte al rayo, la brújula guiará al ancla'."
    ),
    "Llave de Bronce": (
        "🗝️ Una llave pesada con inscripciones geométricas que no parecen de este siglo."
    ),
    "Célula de Energía": (
        "🔋 Un cilindro metálico liberado de la bodega. Vibra con un zumbido azulado estable."
    ),
    "Nota de Mantenimiento": (
        "📄 Un pergamino manchado de aceite técnico: "
        "'Protocolo de emergencia del Núcleo: la consola solo acepta el verdadero nombre del navío "
        "en un cifrado extraño'."
    ),
    "Decodificador Rúnico": (
        "📟 Un anillo de bronce con letras grabadas. Su aguja está bloqueada en el número 5: "
        "'Desplazamiento fijo: +5 (una por cada estancia del Horizonte)'."
    ),
    "Fragmento de Carta (1/3)": (
        "🗺️ Trozo superior de un mapa estelar recuperado bajo los cañones de cubierta. Muestra una constelación desconocida."
    ),
    "Fragmento de Carta (2/3)": (
        "🗺️ Trozo central encontrado en el camarote del capitán. Contiene líneas de rumbo trazadas en tinta azulada."
    ),
    "Fragmento de Carta (3/3)": (
        "🗺️ Trozo inferior hallado entre los barriles de la bodega. Cierra el círculo de navegación."
    ),
    "Mapa Estelar Completo": (
        "🌌 Los tres fragmentos encajan a la perfección y brillan con luz tenue. "
        "'Solo quien pronuncie el verdadero nombre del navío cifrado podrá regresar'."
    )
}

MUNDO = {
    "cubierta": {
        "titulo": "⚓ Cubierta Principal del Horizonte",
        "imagen": f"{BASE_URL}/cubierta.mp4",
        "desc_base": (
            "La niebla espesa rodea el galeón. Las velas están destrozadas, y la madera huele a podrido. "
            "Frente a ti está la puerta pesada del **Camarote del Capitán**, cerrada con un candado numérico de 4 dígitos, "
            "y una escotilla abierta que baja hacia la **Bodega**."
        ),
        "conexiones": ["bodega", "camarote"],
        "explorar": [
            ("🌊 Asomarse por la borda", "El agua está completamente negra, turbulenta y tormentosa, como un caldero en plena ebullición. Hay grandes olas y un viento torrencial, y bajo la superficie se ven destellos cian moviéndose en círculos."),
            ("💣 Examinar los cañones de babor", "Están fríos y cubiertos de escarcha a pesar de la humedad. Dentro de uno no hay pólvora, sino un zumbido eléctrico apenas audible.")
        ]
    },
    "camarote": {
        "titulo": "🕯️ Camarote del Capitán Blackthorn",
        "imagen": f"{BASE_URL}/camarote.mp4",
        "desc_base": (
            "Un camarote detenido en el tiempo. Sobre el escritorio de roble hay mapas náuticos superpuestos con planos de circuitos. "
            "En la pared cuelga un **cuadro extraño**. En una esquina, un cofre reforzado espera cerrado con un dial de **tres rumbos**. "
            "Hacia popa, unas escaleras suben al **Puente de Mando**."
        ),
        "conexiones": ["cubierta", "puente"],
        "explorar": [
            ("🖼️ Observar el cuadro extraño", "Muestra El Horizonte navegando entre dos lunas. En el marco de bronce alguien arañó tres palabras: **Nubes → Explosiones → Odio**."),
            ("🪟 Mirar por los ventanales de popa", "La lluvia cae hacia arriba durante unos segundos y luego vuelve a detenerse en el aire. Las gotas reflejan una luz azulada que nace bajo la quilla.")
        ]
    },
    "puente": {
        "titulo": "🧭 Puente de Mando",
        "imagen": f"{BASE_URL}/puente.mp4",
        "desc_base": (
            "Desde aquí se gobierna el Horizonte. Enormes ventanales muestran la tormenta exterior y destellos eléctricos "
            "que ascienden desde el casco. En el centro del **Timón** hay encajado un artefacto circular de bronce."
        ),
        "conexiones": ["camarote"],
        "explorar": [
            ("🪟 Mirar a través del cristal frontal", "Las nubes forman un vórtice perfecto justo sobre el mástil principal. No parece una tormenta natural, sino una puerta abriéndose en el cielo."),
            ("🪑 Revisar el sillón de mando", "Los reposabrazos de madera tienen marcas profundas de uñas, como si alguien hubiera intentado sujetarse mientras el barco atravesaba algo imposible.")
        ]
    },
    "bodega": {
        "titulo": "📦 Bodega de Carga (Sala 3)",
        "imagen": f"{BASE_URL}/bodega.mp4",
        "desc_base": (
            "Entre barriles petrificados descansan contenedores tecnológicos sellados al vacío. Uno de ellos guarda una **Célula de Energía** "
            "protegida por un sistema de tres válvulas de presión. Al fondo, una compuerta blindada con cerradura de bronce bloquea el paso."
        ),
        "conexiones": ["cubierta", "laboratorio"],
        "explorar": [
            ("🛢️ Golpear los barriles de provisión", "Suenan completamente huecos y secos, como madera fosilizada de hace siglos. Al menos las ratas abandonaron este barco hace mucho."),
            ("👂 Pegar el oído a la compuerta blindada", "Desde el otro lado llega una vibración rítmica parecida a un latido grave, acompañada por el chasquido intermitente de arcos eléctricos.")
        ]
    },
    "laboratorio": {
        "titulo": "💠 El Núcleo — Laboratorio Oculto (Sala 5)",
        "imagen": f"{BASE_URL}/laboratorio.mp4",
        "desc_base": (
            "El aire huele a ozono. En el centro flota un icosaedro de cristal suspendido en anillos magnéticos. "
            "A su lado, inmovil pero vivo tras 200 años, el **Capitán Edward Blackthorn** te observa agotado. "
            "La consola central exige una palabra de autorización cifrada."
        ),
        "conexiones": ["bodega"],
        "explorar": [
            ("⛓️ Examinar las cadenas del Capitán", "No son de hierro común; tienen grabados los mismos circuitos cian que recorren la cubierta. Le mantienen anclado al tiempo presente."),
            ("⚡ Acercar la mano al campo magnético", "El vello de tu brazo se eriza al instante y durante un segundo sientes un cosquilleo frío, como si estuvieras recordando un futuro que aún no has vivido.")
        ]
    }
}


# ==============================================================================
# BLOQUE 3: GESTIÓN DE ESTADO Y RENDERIZADO MULTIMEDIA (ESTILO MONKEY ISLAND)
# ==============================================================================

def inicializar_juego():
    if "inicializado" not in st.session_state:
        st.session_state.inicializado = True
        st.session_state.pantalla = "portada"
        st.session_state.sala_actual = "cubierta"
        st.session_state.estabilidad = 100
        st.session_state.inventario = []
        st.session_state.log = ["Has abordado El Horizonte. La niebla se cierra tras de ti."]
        st.session_state.final = None

        st.session_state.flags = {
            "diario_encontrado": False,
            "catalejo_encontrado": False,
            "frag1_encontrado": False,
            "frag2_encontrado": False,
            "frag3_encontrado": False,
            "nota_mantenimiento": False,
            "mapa_ensamblado": False,
            "camarote_desbloqueado": False,
            "cofre_abierto": False,
            "timon_resuelto": False,
            "celula_recogida": False,
            "laboratorio_abierto": False,
            "nucleo_desbloqueado": False
        }

def reiniciar_juego():
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    inicializar_juego()

def registrar_evento(mensaje: str, coste_energia: int = 3):
    st.session_state.log.insert(0, mensaje)
    st.session_state.estabilidad = max(0, st.session_state.estabilidad - coste_energia)

    if st.session_state.estabilidad == 0 and st.session_state.final is None:
        st.session_state.final = "colapso"

def renderizar_media(ruta: str, texto_overlay: str = "", es_portada: bool = False):
    if ruta.endswith(".mp4"):
        muted_attr = "muted" if es_portada else ""
        overlay_html = ""
        if texto_overlay and not es_portada:
            overlay_html = f"""
            <div class="horizonte-overlay">
                {texto_overlay}
            </div>
            """
        st.markdown(
            f"""
            <style>
                .horizonte-media-box {{
                    position: relative;
                    width: 100%;
                    max-width: 820px;
                    margin: 0 auto 6px auto;
                    border-radius: 12px;
                    overflow: hidden;
                    background: #0a0f19;
                }}
                .horizonte-media-box video {{
                    width: 100%;
                    max-height: 44vh;
                    object-fit: cover;
                    display: block;
                    border-radius: 12px;
                }}
                .horizonte-overlay {{
                    position: absolute;
                    bottom: 14px;
                    left: 50%;
                    transform: translateX(-50%);
                    width: 92%;
                    background: rgba(10, 15, 25, 0.80);
                    color: #e6f4ff;
                    padding: 10px 16px;
                    border-radius: 10px;
                    border: 1px solid rgba(0, 229, 255, 0.38);
                    font-size: 15px;
                    line-height: 1.35;
                    text-align: center;
                    box-shadow: 0 4px 15px rgba(0,0,0,0.65);
                    pointer-events: none;
                }}
                @media (max-width: 768px) {{
                    .horizonte-media-box video {{
                        max-height: none;
                        border-radius: 12px 12px 0 0;
                    }}
                    .horizonte-overlay {{
                        position: static;
                        transform: none;
                        width: 100%;
                        border-radius: 0 0 12px 12px;
                        border: 1px solid rgba(0, 229, 255, 0.35);
                        border-top: none;
                        font-size: 14px;
                        padding: 10px 12px;
                        box-shadow: none;
                    }}
                }}
            </style>
            <div class="horizonte-media-box">
                <video src="{ruta}" autoplay loop {muted_attr} playsinline></video>
                {overlay_html}
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.image(ruta, use_container_width=True)


# ==============================================================================
# BLOQUE 4: INTERFAZ GRÁFICA Y NAVEGACIÓN
# ==============================================================================

st.set_page_config(page_title="La Maldición del Horizonte", page_icon="🏴‍☠️", layout="wide")
inicializar_juego()

# CSS global compacto para que en PC quepa todo en pantalla sin scroll
st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1.2rem !important;
            padding-bottom: 0.8rem !important;
            max-width: 96% !important;
        }
        h1 {
            font-size: 1.6rem !important;
            padding: 0 !important;
            margin-bottom: 0.2rem !important;
        }
        h3 {
            font-size: 1.15rem !important;
            padding: 0 !important;
            margin-top: 0.2rem !important;
            margin-bottom: 0.4rem !important;
        }
        hr {
            margin: 0.6rem 0 !important;
        }
        .stButton > button {
            padding: 0.3rem 0.6rem !important;
            min-height: 2.1rem !important;
        }
        div[data-testid="stAlert"] {
            padding: 0.5rem 0.8rem !important;
            margin-bottom: 0.5rem !important;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# --- PANTALLA 1: PORTADA E INICIO ---
if st.session_state.pantalla == "portada":
    col_izq, col_der = st.columns([5, 4])

    with col_izq:
        renderizar_media(f"{BASE_URL}/portada.mp4", es_portada=True)

    with col_der:
        st.title("🏴‍☠️ LA MALDICIÓN DEL HORIZONTE")
        st.subheader("Una aventura temporal en alta mar")
        st.write("")

        st.markdown(
            "Hace más de 200 años, el galeón pirata *El Horizonte* desapareció sin dejar rastro "
            "mientras su capitán, Edward Blackthorn, buscaba un tesoro donde el tiempo deja de existir.\n\n"
            "Hoy, un misterioso mensaje con unas coordenadas imposibles os ha guiado hasta él. "
            "Pero al abordarlo, no hay tripulación, el mar está en calma antinatural y extraños pulsos "
            "de energía azulada recorren la madera del navío.\n\n"
            "**¿Serás capaz de descifrar sus secretos antes de que el núcleo colapse?**"
        )

        st.divider()
        st.caption("🎮 Mecánicas: Exploración, inventario, puzles lógicos y criptografía.")

        if st.button("🚢 EMPEZAR EXPEDICIÓN", type="primary", use_container_width=True):
            st.session_state.pantalla = "jugando"
            st.rerun()
    st.stop()

# Variables de la sala actual para usarlas también en la barra lateral
sala_id = st.session_state.sala_actual
datos_sala = MUNDO[sala_id]
flags = st.session_state.flags

# --- BARRA LATERAL IZQUIERDA ---
with st.sidebar:
    # 1. ESTADO DE LA EXPEDICIÓN
    st.subheader("🧭 Estado de la Expedición")
    st.write(f"**Ubicación:** {datos_sala['titulo']}")
    st.progress(st.session_state.estabilidad / 100, text=f"Estabilidad del Núcleo: {st.session_state.estabilidad}%")

    st.divider()

    # 2. MOVERSE A...
    st.subheader("🚪 Moverse a...")
    for destino in datos_sala["conexiones"]:
        if destino == "camarote" and not flags["camarote_desbloqueado"]:
            st.button(f"🔒 {MUNDO[destino]['titulo']} (Cerrado)", disabled=True, use_container_width=True)
        elif destino == "laboratorio" and not flags["laboratorio_abierto"]:
            st.button(f"🔒 {MUNDO[destino]['titulo']} (Cerrado)", disabled=True, use_container_width=True)
        else:
            if st.button(f"➡️ Ir a {MUNDO[destino]['titulo']}", use_container_width=True):
                st.session_state.sala_actual = destino
                registrar_evento(f"Te desplazas hacia: {MUNDO[destino]['titulo']}.", coste_energia=3)
                st.rerun()

    st.divider()

    # 3. MOCHILA E INVENTARIO
    st.subheader("🎒 Mochila e Inventario")
    if not st.session_state.inventario:
        st.caption("Tu mochila está vacía. Explora las salas para recoger objetos.")
    else:
        for item in st.session_state.inventario:
            with st.expander(f"🔹 {item}", expanded=False):
                st.write(OBJETOS_INFO.get(item, "Objeto misterioso."))

    if (flags["frag1_encontrado"] and flags["frag2_encontrado"] and flags["frag3_encontrado"]) and not flags["mapa_ensamblado"]:
        st.write("")
        if st.button("🧩 Unir los 3 fragmentos del Mapa Estelar", type="primary", use_container_width=True):
            flags["mapa_ensamblado"] = True
            for frag in ["Fragmento de Carta (1/3)", "Fragmento de Carta (2/3)", "Fragmento de Carta (3/3)"]:
                if frag in st.session_state.inventario:
                    st.session_state.inventario.remove(frag)
            st.session_state.inventario.append("Mapa Estelar Completo")
            registrar_evento("¡Los tres fragmentos encajan con un destello azulado! Obtienes el 'Mapa Estelar Completo'.", coste_energia=0)
            st.rerun()

    # 4. BANDA SONORA DE FONDO (VOLUMEN AL 35%)
    st.divider()
    st.subheader("🎵 Banda Sonora")
    st.components.v1.html(
        f"""
        <audio id="bg-music" controls autoplay loop style="width: 100%; height: 32px;">
            <source src="{BASE_URL}/horizonte.mp3" type="audio/mp3">
        </audio>
        <script>
            var audio = document.getElementById("bg-music");
            audio.volume = 0.35;
        </script>
        """,
        height=45
    )

    st.divider()
    if st.button("🔄 Reiniciar Aventura", use_container_width=True):
        reiniciar_juego()
        st.rerun()

# --- PANTALLA DE FINALES ---
if st.session_state.final is not None:
    st.title("🏴‍☠️ La Maldición del Horizonte — Fin de la Travesía")
    st.divider()

    if st.session_state.final == "colapso":
        renderizar_media(f"{BASE_URL}/colapso.jpg", es_portada=False)
        st.error("💥 **FINAL TRÁGICO: COLAPSO TEMPORAL**")
        st.write(
            "Perdiste demasiado tiempo o forzaste los sistemas sin precaución. La estabilidad del Núcleo cayó al 0%, "
            "rasgando el tejido del espacio-tiempo. El Horizonte y toda su tripulación se disuelven en la nada."
        )
    elif st.session_state.final == "regreso":
        renderizar_media(f"{BASE_URL}/regreso.jpg", es_portada=False)
        st.success("🌅 **FINAL A: EL REGRESO**")
        st.write(
            "Cifras 'HORIZONTE' ('MTWNETSYJ'), insertas la Célula de Energía y sigues el Mapa Estelar Completo. "
            "El zumbido del icosaedro se armoniza, la niebla se disipa y el galeón regresa a aguas conocidas del siglo XVIII. "
            "El Capitán Blackthorn por fin descansa."
        )
    elif st.session_state.final == "sacrificio":
        renderizar_media(f"{BASE_URL}/sacrificio.jpg", es_portada=False)
        st.warning("🛡️ **FINAL B: EL SACRIFICIO**")
        st.write(
            "Sobrecargas los anillos magnéticos para destruir el Núcleo desde dentro. La anomalía se cierra para siempre, "
            "salvando el mundo exterior, aunque vosotros quedáis atrapados en un océano fuera del tiempo."
        )
    elif st.session_state.final == "otro_lado":
        renderizar_media(f"{BASE_URL}/otro_lado.jpg", es_portada=False)
        st.info("🌌 **FINAL C: EL OTRO LADO**")
        st.write(
            "Amplificas la potencia del Núcleo al máximo. El Horizonte atraviesa el umbral dimensional y emerge bajo "
            "un cielo con dos lunas, navegando hacia un mundo completamente desconocido."
        )

    st.write("")
    if st.button("Jugar otra partida", type="primary"):
        reiniciar_juego()
        st.rerun()
    st.stop()

# --- PANTALLA PRINCIPAL ---
st.title(datos_sala["titulo"])
st.info(datos_sala["desc_base"])

ultimo_suceso = st.session_state.log[0] if st.session_state.log else ""
renderizar_media(datos_sala["imagen"], texto_overlay=ultimo_suceso, es_portada=False)

st.divider()

col_acciones, col_puzles = st.columns([1, 1])

# --- COLUMNA IZQUIERDA: INVESTIGAR Y RESOLVER ---
with col_acciones:
    st.subheader("🔍 Investigar y Resolver")

    if sala_id == "cubierta":
        if not flags["diario_encontrado"]:
            if st.button("🔎 Registrar restos junto al palo mayor", use_container_width=True):
                flags["diario_encontrado"] = True
                st.session_state.inventario.append("Diario de Blackthorn")
                registrar_evento("Encontraste el 'Diario de Blackthorn'. Ábrelo en tu mochila lateral.")
                st.rerun()
        else:
            st.caption("✅ *Ya has recogido el Diario de Blackthorn.*")

        if not flags["catalejo_encontrado"]:
            if st.button("🔭 Recoger algo metálico brillando cerca de la barandilla", use_container_width=True):
                flags["catalejo_encontrado"] = True
                st.session_state.inventario.append("Catalejo Roto")
                registrar_evento("Encontraste el 'Catalejo Roto'. Tiene una inscripción grabada en la lente.")
                st.rerun()

        if not flags["frag1_encontrado"]:
            if st.button("🗺️ Buscar bajo los cabos enrollados junto al cañón", use_container_width=True):
                flags["frag1_encontrado"] = True
                st.session_state.inventario.append("Fragmento de Carta (1/3)")
                registrar_evento("¡Encontraste el Fragmento de Carta (1/3)!")
                st.rerun()

    elif sala_id == "camarote":
        if not flags["frag2_encontrado"]:
            if st.button("📄 Revisar los papeles sueltos del escritorio", use_container_width=True):
                flags["frag2_encontrado"] = True
                st.session_state.inventario.append("Fragmento de Carta (2/3)")
                registrar_evento("Entre los planos encontraste el Fragmento de Carta (2/3).")
                st.rerun()

    elif sala_id == "bodega":
        if not flags["frag3_encontrado"]:
            if st.button("🗺️ Inspeccionar la caja rota junto a la escalera", use_container_width=True):
                flags["frag3_encontrado"] = True
                st.session_state.inventario.append("Fragmento de Carta (3/3)")
                registrar_evento("¡Encontraste el Fragmento de Carta (3/3)! Revisa tu mochila lateral.")
                st.rerun()

        if not flags["nota_mantenimiento"]:
            if st.button("📄 Recoger el pergamino manchado junto al cilindro", use_container_width=True):
                flags["nota_mantenimiento"] = True
                st.session_state.inventario.append("Nota de Mantenimiento")
                registrar_evento("Recogiste la 'Nota de Mantenimiento'. Léela en la mochila para saber cómo acceder al Núcleo.")
                st.rerun()

    for etiqueta, descripcion in datos_sala.get("explorar", []):
        if st.button(etiqueta, use_container_width=True):
            registrar_evento(descripcion, coste_energia=0)
            st.rerun()

# --- COLUMNA DERECHA: RESOLUCIÓN DE PUZLES Y MECANISMOS ---
with col_puzles:
    st.subheader("🧩 Mecanismos y Acertijos")

    # SALA 1: CUBIERTA
    if sala_id == "cubierta":
        if not flags["camarote_desbloqueado"]:
            with st.form("candado_camarote"):
                codigo = st.text_input("🔐 Candado del Camarote (4 dígitos):", max_chars=4, placeholder="Ej: 0000")
                if st.form_submit_button("Probar combinación", type="primary"):
                    if codigo.strip() == "1715":
                        flags["camarote_desbloqueado"] = True
                        registrar_evento("¡Clic! El candado del camarote se abre con el código 1715.")
                        st.rerun()
                    else:
                        registrar_evento(f"Probaste '{codigo}', pero el candado sigue bloqueado.", coste_energia=5)
                        st.rerun()
        else:
            st.success("🔓 El candado del Camarote está abierto.")

    # SALA 2: CAMAROTE
    elif sala_id == "camarote":
        if not flags["cofre_abierto"]:
            st.markdown("**🧰 Cofre Reforzado (Cerradura de Rumbos)**")
            st.caption("El cierre mecánico tiene tres discos con puntos cardinales. ¿Qué pista oculta la sala?")
            with st.form("form_cofre"):
                c1 = st.selectbox("Disco 1:", ["N", "S", "E", "O"], key="d1")
                c2 = st.selectbox("Disco 2:", ["N", "S", "E", "O"], key="d2")
                c3 = st.selectbox("Disco 3:", ["N", "S", "E", "O"], key="d3")
                if st.form_submit_button("Abrir cofre", type="primary"):
                    if (c1, c2, c3) == ("N", "E", "O"):
                        flags["cofre_abierto"] = True
                        st.session_state.inventario.append("Llave de Bronce")
                        registrar_evento("¡El cofre cede! Obtienes la 'Llave de Bronce'.")
                        st.rerun()
                    else:
                        registrar_evento(f"El rumbo {c1}-{c2}-{c3} no encaja. El cofre permanece sellado.", coste_energia=4)
                        st.rerun()
        else:
            st.success("✅ El cofre está abierto. Ya tienes la Llave de Bronce.")

    # SALA 4: PUENTE DE MANDO
    elif sala_id == "puente":
        if not flags["timon_resuelto"]:
            st.markdown("**☸️ Acertijo del Timón**")
            st.caption("El Decodificador Rúnico está incrustado en el eje del timón. Ordena los 4 símbolos.")
            simbolos = ["⚓ Ancla", "🧭 Brújula", "🌙 Luna", "⚡ Rayo"]
            with st.form("form_timon"):
                s1 = st.selectbox("1.º Símbolo:", simbolos, index=0)
                s2 = st.selectbox("2.º Símbolo:", simbolos, index=1)
                s3 = st.selectbox("3.º Símbolo:", simbolos, index=2)
                s4 = st.selectbox("4.º Símbolo:", simbolos, index=3)
                if st.form_submit_button("Alinear timón", type="primary"):
                    if (s1, s2, s3, s4) == ("🌙 Luna", "⚡ Rayo", "🧭 Brújula", "⚓ Ancla"):
                        flags["timon_resuelto"] = True
                        st.session_state.inventario.append("Decodificador Rúnico")
                        registrar_evento("¡El timón gira con un chasquido metálico y libera el 'Decodificador Rúnico'!")
                        st.rerun()
                    else:
                        registrar_evento("Los engranajes chirrían y vuelven a su posición original. Orden incorrecto.", coste_energia=5)
                        st.rerun()
        else:
            st.success("✅ El timón está alineado y ya llevas el Decodificador Rúnico.")

    # SALA 3: BODEGA
    elif sala_id == "bodega":
        if not flags["celula_recogida"]:
            st.markdown("**⚙️ Puzle de Contención: Válvulas de la Célula**")
            st.write(
                "- **1.** La suma total debe ser exactamente **100 bares**.\n"
                "- **2.** **Alfa** debe marcar el **doble** que **Gamma**.\n"
                "- **3.** **Beta** debe marcar **10 bares más** que **Alfa**."
            )
            with st.form("puzle_valvulas"):
                v_alfa = st.number_input("Válvula Alfa (bares):", min_value=0, max_value=100, value=20, step=1)
                v_beta = st.number_input("Válvula Beta (bares):", min_value=0, max_value=100, value=20, step=1)
                v_gamma = st.number_input("Válvula Gamma (bares):", min_value=0, max_value=100, value=20, step=1)

                if st.form_submit_button("⚡ Purgar presión y liberar Célula", type="primary"):
                    if (v_alfa + v_beta + v_gamma == 100) and (v_alfa == 2 * v_gamma) and (v_beta == v_alfa + 10):
                        flags["celula_recogida"] = True
                        st.session_state.inventario.append("Célula de Energía")
                        registrar_evento("¡Presión equilibrada (36-46-18)! Los seguros ceden y obtienes la 'Célula de Energía'.")
                        st.rerun()
                    else:
                        registrar_evento(
                            f"¡Sobrecarga! La combinación ({v_alfa}-{v_beta}-{v_gamma}) desestabiliza el campo magnético.",
                            coste_energia=8
                        )
                        st.rerun()
        else:
            st.success("✅ Contenedor despresurizado. Ya tienes la Célula de Energía.")

        st.write("")
        if not flags["laboratorio_abierto"]:
            if "Llave de Bronce" in st.session_state.inventario:
                if st.button("🗝️ Usar Llave de Bronce en la compuerta blindada", type="primary", use_container_width=True):
                    flags["laboratorio_abierto"] = True
                    registrar_evento("La Llave de Bronce encaja en la compuerta. Se abre el acceso al Laboratorio.")
                    st.rerun()
            else:
                st.warning("🔒 La compuerta del fondo requiere una llave especial para abrirse.")

    # SALA 5: LABORATORIO
    elif sala_id == "laboratorio":
        tiene_celula = "Célula de Energía" in st.session_state.inventario
        tiene_mapa = "Mapa Estelar Completo" in st.session_state.inventario

        if not flags["nucleo_desbloqueado"]:
            st.markdown("**🔐 Consola de Seguridad del Núcleo (Cifrado)**")
            st.warning(
                "📡 «Introduce el verdadero nombre del navío **cifrado** "
                "(nunca nadie ha conseguido descifrarlo...).»"
            )
            st.caption("💡 *Pista: Coge papel y lápiz. Consulta el Decodificador Rúnico o la Nota de Mantenimiento en tu mochila.*")

            with st.form("form_rot_final"):
                clave_cifrada = st.text_input("Introduce la palabra cifrada:", placeholder="En mayúsculas...")
                if st.form_submit_button("Validar secuencia en la consola", type="primary"):
                    esperada = cifrar_rot("HORIZONTE", 5)  # MTWNETSYJ
                    if clave_cifrada.strip().upper() == esperada:
                        flags["nucleo_desbloqueado"] = True
                        registrar_evento(f"¡ACCESO CONCEDIDO! La secuencia '{esperada}' desbloquea los controles maestros del Núcleo.")
                        st.rerun()
                    else:
                        registrar_evento(f"Secuencia '{clave_cifrada}' rechazada por el Núcleo. El reactor sufre una sacudida.", coste_energia=8)
                        st.rerun()
        else:
            st.success("🔓 **Consola Maestra Desbloqueada — Elige el destino del Horizonte:**")

            if tiene_celula and tiene_mapa:
                if st.button("💠 Estabilizar el Núcleo (Célula + Mapa Completo)", type="primary", use_container_width=True):
                    st.session_state.final = "regreso"
                    st.rerun()
            else:
                st.caption("🔒 *Para estabilizar el Núcleo necesitas la 'Célula de Energía' y el 'Mapa Estelar Completo' (une los 3 fragmentos en tu mochila).*")

            if st.button("💥 Sobrecargar y destruir el Núcleo", use_container_width=True):
                st.session_state.final = "sacrificio"
                st.rerun()

            if st.button("🌌 Abrir la brecha al máximo", use_container_width=True):
                st.session_state.final = "otro_lado"
                st.rerun()

st.divider()

# --- HISTORIAL DEL DIARIO (DEBAJO DE INVESTIGAR Y MECANISMOS) ---
with st.expander("📖 Ver historial del Diario de Investigación", expanded=False):
    for entrada in st.session_state.log[:10]:
        st.markdown(f"- {entrada}")
