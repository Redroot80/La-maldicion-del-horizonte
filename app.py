import streamlit as st
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"

# ==============================================================================
# BLOQUE 1: MOTOR CRIPTOGRÁFICO
# ==============================================================================

def descifrar_rot(texto: str, desplazamiento: int) -> str:
    resultado = []
    for char in texto.upper():
        if "A" <= char <= "Z":
            nueva_pos = (ord(char) - ord("A") - desplazamiento) % 26
            resultado.append(chr(ord("A") + nueva_pos))
        else:
            resultado.append(char)
    return "".join(resultado)


# ==============================================================================
# BLOQUE 2: DATOS DEL MUNDO Y OBJETOS
# ==============================================================================

OBJETOS_INFO = {
    "Diario de Blackthorn": (
        "📜 Páginas quemadas por el salitre. Una nota al margen dice: "
        "'La clave de mi camarote es el año en que zarpamos: 1715'."
    ),
    "Llave de Bronce": (
        "🗝️ Una llave pesada con inscripciones geométricas que no parecen de este siglo."
    ),
    "Célula de Energía": (
        "🔋 Un cilindro metálico liberado de la bodega. Vibra con un zumbido azulado estable."
    ),
    "Mapa Estelar Anómalo": (
        "🗺️ Muestra constelaciones imposibles y una inscripción al dorso: "
        "'Solo quien pronuncie el verdadero nombre del navío en la consola podrá regresar'."
    ),
    "Decodificador Rúnico": (
        "📟 Un anillo de bronce con letras grabadas. Su aguja está bloqueada en el número 5: "
        "'Desplazamiento fijo: +5 posiciones (una por cada estancia del Horizonte)'."
    )
}

MUNDO = {
    "cubierta": {
        "titulo": "⚓ Cubierta Principal del Horizonte",
        "imagen": str(ASSETS_DIR / "cubierta.jpg"),
        "desc_base": (
            "La niebla espesa rodea el galeón. Las velas están intactas, pero no hay ni un alma a bordo. "
            "Frente a ti está la puerta pesada del **Camarote del Capitán**, cerrada con un candado numérico de 4 dígitos, "
            "y una escotilla abierta que baja hacia la **Bodega**."
        ),
        "conexiones": ["bodega", "camarote"],
        "personaje": {
            "nombre": "Isabella Crowe (La Navegante)",
            "dialogo": "«Mi brújula gira sin control. Busca entre los restos del palo mayor; el capitán siempre llevaba encima su cuaderno de bitácora.»"
        }
    },
    "camarote": {
        "titulo": "🕯️ Camarote del Capitán Blackthorn",
        "imagen": str(ASSETS_DIR / "camarote.jpg"),
        "desc_base": (
            "Un camarote detenido en el tiempo. Sobre el escritorio de roble hay mapas náuticos superpuestos con planos de circuitos. "
            "En una esquina, un cofre reforzado espera cerrado. Hacia popa, unas escaleras suben al **Puente de Mando**."
        ),
        "conexiones": ["cubierta", "puente"],
        "personaje": {
            "nombre": "William Drake (Primer Oficial)",
            "dialogo": "«He visto estos símbolos en libros prohibidos. Si bajas a la bodega, lee bien las placas antes de tocar las válvulas.»"
        }
    },
    "puente": {
        "titulo": "🧭 Puente de Mando",
        ""imagen": str(ASSETS_DIR / "puente.jpg"),
        "desc_base": (
            "Desde aquí se gobierna el Horizonte. Enormes ventanales muestran la tormenta exterior y destellos eléctricos "
            "que ascienden desde el casco. Sobre la bitácora reposa un artefacto circular de bronce con letras."
        ),
        "conexiones": ["camarote"],
        "personaje": None
    },
    "bodega": {
        "titulo": "📦 Bodega de Carga (Sala 3)",
        "imagen": str(ASSETS_DIR / "bodega.jpg"),
        "desc_base": (
            "Entre barriles petrificados descansan contenedores tecnológicos sellados al vacío. Uno de ellos guarda una **Célula de Energía** "
            "protegida por un sistema de tres válvulas de presión. Al fondo, una compuerta blindada con cerradura de bronce bloquea el paso."
        ),
        "conexiones": ["cubierta", "laboratorio"],
        "personaje": None
    },
    "laboratorio": {
        "titulo": "💠 El Núcleo — Laboratorio Oculto (Sala 5)",
        "imagen": str(ASSETS_DIR / "laboratorio.jpg"),
        "desc_base": (
            "El aire huele a ozono. En el centro flota un icosaedro de cristal suspendido en anillos magnéticos. "
            "A su lado, encadenado pero vivo tras 200 años, el **Capitán Edward Blackthorn** te observa agotado. "
            "La consola central exige una palabra de autorización cifrada."
        ),
        "conexiones": ["bodega"],
        "personaje": {
            "nombre": "Capitán Edward Blackthorn",
            "dialogo": "«¡No lo apagues sin estabilizarlo! Si el núcleo colapsa, lo que hay al otro lado cruzará a nuestro océano.»"
        }
    }
}


# ==============================================================================
# BLOQUE 3: GESTIÓN DE ESTADO
# ==============================================================================

def inicializar_juego():
    if "inicializado" not in st.session_state:
        st.session_state.inicializado = True
        st.session_state.pantalla = "portada"  # "portada" o "jugando"
        st.session_state.sala_actual = "cubierta"
        st.session_state.estabilidad = 100
        st.session_state.inventario = []
        st.session_state.log = ["Has abordado El Horizonte. La niebla se cierra tras de ti."]
        st.session_state.final = None

        st.session_state.flags = {
            "diario_encontrado": False,
            "camarote_desbloqueado": False,
            "cofre_abierto": False,
            "decodificador_recogido": False,
            "celula_recogida": False,
            "laboratorio_abierto": False,
            "nucleo_desbloqueado": False
        }

def reiniciar_juego():
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    inicializar_juego()

def registrar_evento(mensaje: str, coste_energia: int = 4):
    st.session_state.log.insert(0, mensaje)
    st.session_state.estabilidad = max(0, st.session_state.estabilidad - coste_energia)

    if st.session_state.estabilidad == 0 and st.session_state.final is None:
        st.session_state.final = "colapso"


# ==============================================================================
# BLOQUE 4: INTERFAZ GRÁFICA Y NAVEGACIÓN
# ==============================================================================

st.set_page_config(page_title="La Maldición del Horizonte", page_icon="🏴‍☠️", layout="wide")
inicializar_juego()

# --- PANTALLA 1: PORTADA E INICIO ---
if st.session_state.pantalla == "portada":
    col_izq, col_der = st.columns([5, 4])
    
    with col_izq:
        try:
            st.image(str(ASSETS_DIR / "portada.jpg"), use_container_width=True)
        except Exception:
            st.caption("🌌 *La Maldición del Horizonte — Ilustración de Portada*")
            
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
        st.caption("🎮 Mecánicas: Exploración, decisiones, inventario y puzles criptográficos.")
        
        if st.button("🚢 EMPEZAR EXPEDICIÓN", type="primary", use_container_width=True):
            st.session_state.pantalla = "jugando"
            st.rerun()
    st.stop()

# --- BARRA LATERAL: MOCHILA Y ESTADO ---
with st.sidebar:
    st.header("🎒 Mochila e Inventario")
    if not st.session_state.inventario:
        st.caption("Tu mochila está vacía. Explora las salas para recoger objetos.")
    else:
        for item in st.session_state.inventario:
            with st.expander(f"🔹 {item}", expanded=False):
                st.write(OBJETOS_INFO.get(item, "Objeto misterioso."))

    st.divider()
    st.subheader("🧭 Estado de la Expedición")
    st.write(f"**Ubicación:** {MUNDO[st.session_state.sala_actual]['titulo']}")
    st.progress(st.session_state.estabilidad / 100, text=f"Estabilidad del Núcleo: {st.session_state.estabilidad}%")

    st.divider()
    if st.button("🔄 Reiniciar Aventura", use_container_width=True):
        reiniciar_juego()
        st.rerun()

# --- PANTALLA DE FINALES ---
if st.session_state.final is not None:
    st.title("🏴‍☠️ La Maldición del Horizonte — Fin de la Travesía")
    st.divider()

    if st.session_state.final == "colapso":
        st.error("💥 **FINAL TRÁGICO: COLAPSO TEMPORAL**")
        st.write(
            "Perdiste demasiado tiempo o forzaste los sistemas sin precaución. La estabilidad del Núcleo cayó al 0%, "
            "rasgando el tejido del espacio-tiempo. El Horizonte y toda su tripulación se disuelven en la nada."
        )
    elif st.session_state.final == "regreso":
        st.success("🌅 **FINAL A: EL REGRESO**")
        st.write(
            "Descifras el código 'HORIZONTE', insertas la Célula de Energía y sigues el Mapa Estelar. El zumbido del icosaedro "
            "se armoniza, la niebla se disipa y el galeón regresa a aguas conocidas del siglo XVIII. El Capitán Blackthorn por fin descansa."
        )
    elif st.session_state.final == "sacrificio":
        st.warning("🛡️ **FINAL B: EL SACRIFICIO**")
        st.write(
            "Sobrecargas los anillos magnéticos para destruir el Núcleo desde dentro. La anomalía se cierra para siempre, "
            "salvando el mundo exterior, aunque vosotros quedáis atrapados en un océano fuera del tiempo."
        )
    elif st.session_state.final == "otro_lado":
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
sala_id = st.session_state.sala_actual
datos_sala = MUNDO[sala_id]
flags = st.session_state.flags

st.title(datos_sala["titulo"])
st.info(datos_sala["desc_base"])

try:
    st.image(datos_sala["imagen"], use_container_width=True)
except Exception:
    st.warning(f"⚠️ Imagen no encontrada en `{datos_sala['imagen']}`. Súbela a la carpeta `assets/` de tu repositorio.")

st.divider()

col_acciones, col_nav = st.columns([3, 2])

with col_acciones:
    st.subheader("🔍 Investigar y Resolver")

    # SALA 1: CUBIERTA
    if sala_id == "cubierta":
        if not flags["diario_encontrado"]:
            if st.button("🔎 Registrar restos junto al palo mayor", use_container_width=True):
                flags["diario_encontrado"] = True
                st.session_state.inventario.append("Diario de Blackthorn")
                registrar_evento("Encontraste el 'Diario de Blackthorn'. Ábrelo en tu mochila lateral.")
                st.rerun()
        else:
            st.caption("✅ *Ya has recogido el Diario de Blackthorn.*")

        if not flags["camarote_desbloqueado"]:
            with st.form("candado_camarote"):
                codigo = st.text_input("🔐 Candado del Camarote (4 dígitos):", max_chars=4, placeholder="Ej: 0000")
                if st.form_submit_button("Probar combinación"):
                    if codigo.strip() == "1715":
                        flags["camarote_desbloqueado"] = True
                        registrar_evento("¡Clic! El candado del camarote se abre con el código 1715.")
                        st.rerun()
                    else:
                        registrar_evento(f"Probaste '{codigo}', pero el candado sigue bloqueado.", coste_energia=5)
                        st.rerun()

    # SALA 2: CAMAROTE
    elif sala_id == "camarote":
        if not flags["cofre_abierto"]:
            if st.button("🧰 Forzar el cofre reforzado", use_container_width=True):
                flags["cofre_abierto"] = True
                st.session_state.inventario.extend(["Llave de Bronce", "Mapa Estelar Anómalo"])
                registrar_evento("Abriste el cofre: obtienes la 'Llave de Bronce' y el 'Mapa Estelar Anómalo'.")
                st.rerun()
        else:
            st.caption("✅ *El cofre está vacío. Ya tienes la Llave de Bronce y el Mapa Estelar.*")

    # SALA 4: PUENTE DE MANDO
    elif sala_id == "puente":
        if not flags["decodificador_recogido"]:
            if st.button("📟 Tomar el Decodificador Rúnico de la bitácora", use_container_width=True):
                flags["decodificador_recogido"] = True
                st.session_state.inventario.append("Decodificador Rúnico")
                registrar_evento("Recogiste el 'Decodificador Rúnico'. Revisa su inscripción en la mochila.")
                st.rerun()
        else:
            st.caption("✅ *Ya llevas contigo el Decodificador Rúnico.*")

    # SALA 3: BODEGA -> PUZLE DE VÁLVULAS
    elif sala_id == "bodega":
        if not flags["celula_recogida"]:
            st.markdown("#### ⚙️ Puzle de Contención: Válvulas de la Célula")
            st.write(
                "Una placa de bronce junto al cilindro marca las condiciones de apertura:\n"
                "- **1.** La suma total de las tres válvulas debe ser exactamente **100 bares**.\n"
                "- **2.** La válvula **Alfa** debe marcar el **doble** que **Gamma**.\n"
                "- **3.** La válvula **Beta** debe marcar **10 bares más** que **Alfa**."
            )
            with st.form("puzle_valvulas"):
                v_alfa = st.number_input("Válvula Alfa (bares):", min_value=0, max_value=100, value=20, step=5)
                v_beta = st.number_input("Válvula Beta (bares):", min_value=0, max_value=100, value=20, step=5)
                v_gamma = st.number_input("Válvula Gamma (bares):", min_value=0, max_value=100, value=20, step=5)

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
            st.caption("✅ *Contenedor despresurizado. Ya tienes la Célula de Energía.*")

        st.write("")
        if not flags["laboratorio_abierto"]:
            if "Llave de Bronce" in st.session_state.inventario:
                if st.button("🗝️ Usar Llave de Bronce en la compuerta blindada", type="primary", use_container_width=True):
                    flags["laboratorio_abierto"] = True
                    registrar_evento("La Llave de Bronce encaja en la compuerta. Se abre el acceso al Laboratorio.")
                    st.rerun()
            else:
                st.warning("🔒 La compuerta del fondo requiere una llave especial para abrirse.")

    # SALA 5: LABORATORIO -> PUZLE CRIPTOGRÁFICO ROT-5
    elif sala_id == "laboratorio":
        tiene_celula = "Célula de Energía" in st.session_state.inventario
        tiene_mapa = "Mapa Estelar Anómalo" in st.session_state.inventario
        tiene_deco = "Decodificador Rúnico" in st.session_state.inventario

        if not flags["nucleo_desbloqueado"]:
            st.markdown("#### 🔐 Consola de Seguridad del Núcleo (Cifrado César)")
            mensaje_cifrado = "MTWNETSYJ"
            st.warning(f"📡 **SECUENCIA INTERCEPTADA EN PANTALLA:** `{mensaje_cifrado}`")

            if tiene_deco:
                st.success("📟 **Decodificador Rúnico acoplado:** Usa el dial para rotar el alfabeto y leer el mensaje.")
                rot_elegido = st.slider("Desplazamiento ROT a aplicar:", min_value=0, max_value=25, value=0)
                st.code(f"Texto traducido: {descifrar_rot(mensaje_cifrado, rot_elegido)}", language="text")
            else:
                st.caption("💡 *Pista: Si tuvieras el Decodificador del Puente de Mando podrías rotar las letras automáticamente (ROT-5).*")

            with st.form("form_rot_final"):
                palabra_clave = st.text_input("Introduce la palabra de autorización descifrada:", placeholder="En mayúsculas...")
                if st.form_submit_button("Validar secuencia en la consola", type="primary"):
                    if palabra_clave.strip().upper() == "HORIZONTE":
                        flags["nucleo_desbloqueado"] = True
                        registrar_evento("¡ACCESO CONCEDIDO! La secuencia 'HORIZONTE' desbloquea los controles maestros del Núcleo.")
                        st.rerun()
                    else:
                        registrar_evento(f"Secuencia '{palabra_clave}' rechazada por el Núcleo. El reactor sufre una sacudida.", coste_energia=8)
                        st.rerun()

        else:
            st.success("🔓 **Consola Maestra Desbloqueada — Elige el destino del Horizonte:**")

            if tiene_celula and tiene_mapa:
                if st.button("💠 Estabilizar el Núcleo (Requiere Célula + Mapa)", type="primary", use_container_width=True):
                    st.session_state.final = "regreso"
                    st.rerun()
            else:
                st.caption("🔒 *Para estabilizar el Núcleo necesitas también la 'Célula de Energía' y el 'Mapa Estelar Anómalo'.*")

            if st.button("💥 Sobrecargar y destruir el Núcleo", use_container_width=True):
                st.session_state.final = "sacrificio"
                st.rerun()

            if st.button("🌌 Abrir la brecha al máximo", use_container_width=True):
                st.session_state.final = "otro_lado"
                st.rerun()

with col_nav:
    if datos_sala["personaje"] is not None:
        st.subheader("🗣️ Tripulación")
        pj = datos_sala["personaje"]
        if st.button(f"Hablar con {pj['nombre']}", use_container_width=True):
            registrar_evento(f"{pj['nombre']}: {pj['dialogo']}", coste_energia=2)
            st.rerun()

    st.subheader("🚪 Moverse a...")
    for destino in datos_sala["conexiones"]:
        if destino == "camarote" and not flags["camarote_desbloqueado"]:
            st.button(f"🔒 {MUNDO[destino]['titulo']} (Cerrado)", disabled=True, use_container_width=True)
        elif destino == "laboratorio" and not flags["laboratorio_abierto"]:
            st.button(f"🔒 {MUNDO[destino]['titulo']} (Cerrado)", disabled=True, use_container_width=True)
        else:
            if st.button(f"➡️ Ir a {MUNDO[destino]['titulo']}", use_container_width=True):
                st.session_state.sala_actual = destino
                registrar_evento(f"Te desplazas hacia: {MUNDO[destino]['titulo']}.", coste_energia=4)
                st.rerun()

st.divider()
st.subheader("📖 Diario de Investigación (Últimos sucesos)")
for entrada in st.session_state.log[:5]:
    st.markdown(f"- {entrada}")
