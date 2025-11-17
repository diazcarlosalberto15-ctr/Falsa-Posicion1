import streamlit as st
import sympy as sp
import pandas as pd
import math

st.set_page_config(page_title="Método de la Falsa Posición", page_icon="📐", layout="wide")

# Título principal
st.title("📐 Método de la Falsa Posición")
st.markdown("### Encuentra raíces de funciones numéricamente")
st.divider()

# Sidebar para inputs
with st.sidebar:
    st.header("⚙️ Parámetros")
    
    # Input de la función
    expr = st.text_input(
        "Función f(x):", 
        value="x**3 - x - 2",
        help="Ejemplos: x**2 - 4, sin(x), exp(x) - 2, log(x)"
    )
    
    # Intervalo [a, b]
    col1, col2 = st.columns(2)
    with col1:
        a = st.number_input("a:", value=1.0, format="%.4f")
    with col2:
        b = st.number_input("b:", value=2.0, format="%.4f")
    
    # Tolerancia y decimales
    tol = st.number_input("Tolerancia:", value=0.01, format="%.6f", min_value=0.000001)
    decimales = st.number_input("Decimales:", value=4, min_value=1, max_value=10, step=1)
    
    calcular = st.button("🚀 Calcular Raíz", type="primary", use_container_width=True)

# Área principal
if calcular:
    # Crear símbolo y función
    x = sp.symbols('x')
    
    try:
        f_expr = sp.sympify(expr)
        f = sp.lambdify(x, f_expr, "math")
        
        # Mostrar la función procesada
        st.success(f"✓ Función procesada: f(x) = {sp.latex(f_expr)}")
        st.latex(f"f(x) = {sp.latex(f_expr)}")
        
    except Exception as e:
        st.error(f"❌ Error: La función ingresada no es válida. {str(e)}")
        st.stop()
    
    # Verificar condición inicial
    try:
        fa = f(a)
        fb = f(b)
    except Exception as e:
        st.error(f"❌ Error: No se puede evaluar la función en el intervalo dado. {str(e)}")
        st.stop()
    
    # Verificar signos opuestos
    if fa * fb > 0:
        st.error("❌ Error: f(a) y f(b) deben tener signos opuestos")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("f(a)", f"{fa:.{decimales}f}")
        with col2:
            st.metric("f(b)", f"{fb:.{decimales}f}")
        st.stop()
    
    # Inicializar variables
    iteraciones = 0
    datos = []
    
    # Algoritmo de Falsa Posición
    while True:
        iteraciones += 1
        
        # Calcular deltaX
        deltaX = abs(f(a)) * (b - a) / (abs(f(a)) + abs(f(b)))
        # Calcular x
        x_nuevo = a + deltaX
        fx_nuevo = f(x_nuevo)
        
        # Guardar datos de la iteración
        datos.append({
            'n': iteraciones,
            'a': round(a, decimales),
            'b': round(b, decimales),
            'f(a)': round(f(a), decimales),
            'f(b)': round(f(b), decimales),
            'Δx': round(deltaX, decimales),
            'x': round(x_nuevo, decimales),
            'f(x)': round(fx_nuevo, decimales)
        })
        
        # Verificar si es raíz exacta
        if fx_nuevo == 0:
            raiz = round(x_nuevo, decimales)
            tipo_raiz = "exacta"
            break
        
        # Verificar tolerancia
        if deltaX < tol or abs(fx_nuevo) < tol:
            raiz = round(x_nuevo, decimales)
            tipo_raiz = "aproximada"
            break
        
        # Limitar iteraciones para evitar loops infinitos
        if iteraciones > 100:
            raiz = round(x_nuevo, decimales)
            tipo_raiz = "máximo de iteraciones alcanzado"
            break
        
        # Decidir nuevo intervalo
        if f(a) * fx_nuevo < 0:
            b = x_nuevo
        else:
            a = x_nuevo
    
    # Mostrar resultados
    st.divider()
    
    # Resultado principal
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("🎯 Raíz Encontrada", f"{raiz}")
    with col2:
        st.metric("📊 Tipo", tipo_raiz.title())
    with col3:
        st.metric("🔄 Iteraciones", iteraciones)
    
    # Tabla de iteraciones
    st.subheader("📋 Tabla de Iteraciones")
    df = pd.DataFrame(datos)
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    # Opción para descargar
    csv = df.to_csv(index=False)
    st.download_button(
        label="📥 Descargar tabla (CSV)",
        data=csv,
        file_name=f"falsa_posicion_{expr.replace('**','')}.csv",
        mime="text/csv"
    )
    
    # Información adicional
    with st.expander("ℹ️ Información del Método"):
        st.markdown(f"""
        **Método de la Falsa Posición (Regula Falsi)**
        
        - **Función:** f(x) = {expr}
        - **Intervalo inicial:** [{a}, {b}]
        - **Tolerancia:** {tol}
        - **Fórmula:** x = a + |f(a)| · (b - a) / (|f(a)| + |f(b)|)
        
        Este método garantiza convergencia si f(a) y f(b) tienen signos opuestos.
        """)

else:
    # Pantalla de bienvenida
    st.info("👈 Configura los parámetros en el panel lateral y presiona **Calcular Raíz**")
    
    st.markdown("""
    ### 🔍 ¿Cómo usar esta app?
    
    1. **Ingresa una función** matemática usando notación de Python:
       - Potencias: `x**2`, `x**3`
       - Funciones: `sin(x)`, `cos(x)`, `exp(x)`, `log(x)`, `sqrt(x)`
       - Operaciones: `+`, `-`, `*`, `/`
    
    2. **Define el intervalo [a, b]** donde buscar la raíz
       - Asegúrate de que f(a) y f(b) tengan signos opuestos
    
    3. **Ajusta la tolerancia** (qué tan precisa quieres la raíz)
    
    4. **¡Calcula!** y visualiza el proceso iterativo
    
    ---
    
    ### 📚 Ejemplos de funciones:
    - `x**2 - 4` → Raíces en x = -2 y x = 2
    - `x**3 - x - 2` → Raíz cerca de x = 1.5
    - `sin(x)` → Raíces en múltiplos de π
    - `exp(x) - 2` → Raíz en x = ln(2)
    """)

# Footer
st.divider()
st.caption("💡 Creado con Streamlit | Métodos Numéricos")