import streamlit as st

st.title("📊 Simulador de Rentabilidad por Feriado")
st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Variables de Escenario")
    venta_mes = st.number_input("Venta proyectada del Mes (S/)", value=2500000.0, step=10000.0)
    dias_lab = st.number_input("Días laborables del mes", value=26, min_value=1, max_value=31)
    margen = st.number_input("Margen Comercial (%)", value=11.8, step=0.1)
    costo_laboral = st.number_input("Costo Laboral del Feriado (S/)", value=3898.32, step=100.0)

# Fórmulas internas
venta_dia = venta_mes / dias_lab
ingreso_real = venta_dia * (margen / 100)
ganancia_neta = ingreso_real - costo_laboral
punto_equilibrio = costo_laboral / (margen / 100)
retorno_por_sol = ingreso_real / costo_laboral

with col2:
    st.subheader("2. Diagnóstico Financiero")
    
    st.metric(label="Ganancia Neta del Día", value=f"S/ {ganancia_neta:,.2f}")
    
    if ganancia_neta > 0:
        st.success("✨ ESTADO: SÍ ES RENTABLE OPERAR")
    else:
        st.error("⚠️ ESTADO: NO ES RENTABLE OPERAR")
        
    st.info(f"Venta Mínima para no perder dinero (P. de Equilibrio):\n S/ {punto_equilibrio:,.2f}")
    
    st.write(f"💡 **Eficiencia:** Por cada **S/ 1.00** gastado en planilla hoy, el día te retorna **S/ {retorno_por_sol:.2f}**")