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
        "'La clave de mi camarote es el año en que zarpamos: 1715'."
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
        "en cifrado César ROT+5 (5 letras hacia adelante en el alfabeto inglés)'."
    ),
    "Decodificador Rúnico": (
        "📟 Un anillo de bronce con letras grabadas. Su aguja está bloqueada en el número 5: "
        "'Desplazamiento fijo: +5 posiciones (A→F, B→G... una por cada estancia del Horizonte)'."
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
        "'Solo quien pronuncie el verdadero nombre del navío cifrado en ROT+5 podrá regresar'."
    )
}

MUNDO = {
    "cubierta": {
        "titulo": "⚓ Cubierta Principal del Horizonte",
        "imagen": f"{BASE_URL}/cubierta.mp4",
        "desc_base": (
            "La niebla espesa rodea el galeón. Las velas están intactas, pero no hay ni un alma a bordo. "
            "Frente a ti está la puerta pesada del **Camarote del Capitán**, cerrada con un candado numérico de 4 dígitos, "
            "y una escotilla abierta que baja hacia la **Bodega**."
        ),
        "conexiones": ["bodega", "camarote"],
        "personaje": {
            "nombre": "Isabella Crowe (La Navegante)",
            "dialogo": "«Mi brújula gira sin control. Busca entre los restos del palo mayor; el capitán siempre llevaba encima su cuaderno de bitácora.»"
        },
        "explorar": [
            ("🌊 Asomarse por la borda", "El agua está completamente negra y quieta, como un espejo de obsidiana. No hay olas ni viento, pero bajo la superficie se ven destellos cian moviéndose en círculos."),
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
        "personaje": {
            "nombre": "William Drake (Primer Oficial)",
            "dialogo": "«He visto estos símbolos en libros prohibidos. Si bajas a la bodega, lee bien las placas antes de tocar las
