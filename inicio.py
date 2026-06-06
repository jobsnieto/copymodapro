import streamlit as st

# Configuración visual de la página
st.set_page_config(page_title="Generador de Copys Orlando", page_icon="🛍️")

# --- TUS DATOS REALES FIJOS ---
NOMBRE_VENDEDOR = "Orlando Ernesto Nieto Rosas"
NEQUI_VENDEDOR = "3213916737"

st.title("🛍️ Generador de Descripciones Inteligente")
st.write("Crea textos atractivos y completos para vender tu ropa en segundos.")
st.markdown("---")

st.subheader("👕 1. Detalles del Producto")

col1, col2 = st.columns(2)
with col1:
    prenda = st.text_input("¿Qué prenda es?", placeholder="Ej: Blusa Crop Top, Jean, Vestido")
    color = st.text_input("Color o colores", placeholder="Ej: Blanco, Azul, Estampado")
    tela = st.text_input("Tipo de tela / Material", placeholder="Ej: Satín, Algodón licrado, Lino")

with col2:
    tallas = st.text_input("Tallas disponibles", placeholder="Ej: S, M, L o Única")
    precio = st.text_input("Precio de venta ($)", placeholder="Ej: 45.000")
    horma = st.selectbox("Tipo de horma / Ajuste", ["Normal", "Ajustada (Al cuerpo)", "Oversize (Suelta)"])

# Selección de Estilo y Envíos
col3, col4 = st.columns(2)
with col3:
    estilo = st.selectbox("Estilo / Vibra de la prenda", ["Casual / Diario", "Elegante / Formal", "Aesthetic / Streetwear", "Sexy / Night Out"])
with col4:
    envio = st.selectbox("Método de envío", ["Envíos a todo el país 🇨🇴", "Envío CONTRAENTREGA disponible 📦", "Envío gratis 🚚"])

detalles = st.text_area("Detalles adicionales (Opcional)", placeholder="Ej: No estira, horma levanta cola...")

st.subheader("📱 2. Selecciona la Plataforma")
plataforma = st.selectbox(
    "¿Para dónde es este texto?",
    ["Mercado Libre", "Facebook Marketplace", "WhatsApp", "Instagram"]
)

def generar_texto(plat, pren, col, tal, prec, tel, hor, est, env, det):
    # Frases según el estilo elegido
    if est == "Casual / Diario":
        intro = f"✨ Tu nuevo básico favorito está aquí. El complemento perfecto para un look cómodo, fresco y con mucho estilo. 🤩"
        frase_gancho = "Ideal para tu día a día."
    elif est == "Elegante / Formal":
        intro = f"✨ Sofisticación y elegancia en una sola pieza. Eleva tu look y destaca en cualquier ocasión con este diseño exclusivo. 💼"
        frase_gancho = "Perfecto para tus outfits más ejecutivos o eventos especiales."
    elif est == "Aesthetic / Streetwear":
        intro = f"✨ Alerta de tendencia 🚨 Súmate a la vibra aesthetic con esta prenda que la está rompiendo en redes. ¡Un must-have total! ⚡"
        frase_gancho = "Para armar los mejores outfits virales."
    elif est == "Sexy / Night Out":
        intro = f"✨ Prepárate para robar todas las miradas. Una prenda espectacular diseñada para resaltar tu figura y hacerte sentir empoderada. 🔥"
        frase_gancho = "La opción ideal para salir de rumba o una cita especial."

    # Bloque base con emojis
    base_emojis = f"{intro}\n\n🔥 *{pren.upper()}* 🔥\n"
    base_emojis += f"🎨 *Color:* {col}\n📏 *Tallas:* {tal}\n💵 *Precio:* ${prec} COP\n"
    if tel: base_emojis += f"🧵 *Tela:* {tel}\n"
    base_emojis += f"📐 *Horma:* {hor}\n✨ *Vibra:* {est}\n📦 *Envío:* {env}\n"
    if det: base_emojis += f"📝 *Más detalles:* {det}\n"
        
    contacto = f"\n\n---\n👤 *Vendedor:* {NOMBRE_VENDEDOR}\n📲 *Pide la tuya aquí o paga por Nequi:* {NEQUI_VENDEDOR}"

    # Lógica por plataformas
    if plat == "Mercado Libre":
        return f"{pren} {col} - Estilo {est}\n\nDescripción del producto:\n- {frase_gancho}\n- Material: {tel if tel else 'Alta calidad'}\n- Ajuste/Horma: {hor}\n- Tallas disponibles: {tal}\n- {det if det else 'Excelente horma y acabados.'}\n\nInformación de envío y pago:\n- {env}\n- Pagos mediante Nequi ({NEQUI_VENDEDOR}) coordinados con {NOMBRE_VENDEDOR}."
    
    elif plat == "Facebook Marketplace":
        return f"{base_emojis}🛍️ ¡Pocas unidades disponibles! Escríbeme al mensaje directo para asegurar tu pedido hoy mismo.{contacto}"
    
    elif plat == "WhatsApp":
        return f"👋 ¡Hola! Mira esta hermosura en estilo *{est}* que nos acaba de llegar:\n\n{base_emojis}\n¿Te interesa? Déjame tu talla aquí abajo y te confirmo disponibilidad de una. 🚀{contacto}"
    
    elif plat == "Instagram":
        tags = "#modacolombia #tiendaderopa #outfitoftheday #nuevacoleccion"
        if est == "Aesthetic / Streetwear": tags += " #aestheticoutfit #streetwearcolombia #viral"
        elif est == "Elegante / Formal": tags += " #looksformales #elegancia #modafeminina"
        elif est == "Sexy / Night Out": tags += " #outfitnight #glam #robanadas"
        
        return f"{intro}\n\nLlegó esta espectacular {pren.upper()} en color {col}. Confeccionada en {tel if tel else 'material premium'} y con una horma {hor}. {frase_gancho}\n\n💵 Valor: ${prec} COP\n📏 Tallas: {tal}\n🚛 {env}\n\n👇 ¡Haz tu pedido haciendo clic en el LINK DE NUESTRO PERFIL!\n📲 Pagos por Nequi: {NEQUI_VENDEDOR}\n\n{tags}"

st.markdown("---")

if st.button("🚀 Generar Descripción"):
    if prenda and color and tallas and precio:
        resultado = generar_texto(plataforma, prenda, color, tallas, precio, tela, horma, estilo, envio, detalles)
        st.subheader("📋 Copia tu descripción aquí abajo:")
        st.text_area("Texto listo", resultado, height=350)
        st.success("¡Texto generado exitosamente!")
    else:
        st.error("⚠️ Por favor, llena los campos obligatorios (Prenda, Color, Tallas y Precio).")