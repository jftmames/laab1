import streamlit as st
import pandas as pd
import json

# Configuración de la página
st.set_page_config(page_title="DataMorph JSON", layout="wide")

st.title("🧬 DataMorph JSON")
st.markdown("Transforma listas de objetos JSON inconsistentes en tablas relacionales limpias.")

# JSON de ejemplo con campos heterogéneos (Sparse Data)
example_json = """[
  {
    "id": 1,
    "nombre": "Alex",
    "habilidades": ["Python", "Azure"],
    "metadatos": { "rol": "Data Engineer" }
  },
  {
    "id": 2,
    "nombre": "Beatriz",
    "certificaciones": 3,
    "metadatos": { "rol": "ML Ops", "remoto": true }
  },
  {
    "id": 3,
    "nombre": "Carlos",
    "habilidades": ["SQL"],
    "edad": 29
  }
]"""

# Creación de columnas principales
col1, col2 = st.columns(2)

with col1:
    st.subheader("📥 Input: JSON Raw")
    json_input = st.text_area(
        "Pega tu lista de objetos JSON aquí:",
        value=example_json,
        height=300
    )

with col2:
    st.subheader("📊 Output: Pandas DataFrame")
    if json_input.strip():
        try:
            data = json.loads(json_input)
            df = pd.json_normalize(data)
            
            st.dataframe(df, use_container_width=True)
            
            # --- NUEVA SECCIÓN: ANÁLISIS DE ESQUEMA ---
            st.divider()
            st.subheader("🔍 Análisis Automático de Esquema")
            
            # 1. Listar nombres de columnas
            cols = df.columns.tolist()
            st.write(f"**Columnas detectadas ({len(cols)}):**")
            st.code(", ".join(cols))
            
            # 2. Contar valores nulos
            total_nulos = df.isnull().sum().sum()
            
            col_metrics1, col_metrics2 = st.columns(2)
            col_metrics1.metric("Total de Registros", len(df))
            col_metrics2.metric("Total de Valores Nulos (NaN)", total_nulos)
            
            # 3. Advertencia de Ingeniería de Datos
            if total_nulos > 0:
                st.warning("⚠️ **Nota de Arquitectura:** Se han detectado valores nulos.")
                st.info(
                    "**Perspectiva del Ingeniero:** En un modelo **SQL (Relacional)**, esta "
                    "fragmentación sería ineficiente debido al desperdicio de almacenamiento y "
                    "overhead en el esquema. Sin embargo, en arquitecturas **NoSQL (Document-oriented)**, "
                    "esto se conoce como *Sparse Data* (Datos Dispersos) y es un comportamiento "
                    "normal y esperado, permitiendo una gran flexibilidad sin esquemas rígidos."
                )
            else:
                st.success("✅ Esquema denso: No se detectaron valores nulos.")
            
        except json.JSONDecodeError as e:
            st.error(f"Error de formato JSON: {e}")
        except Exception as e:
            st.error(f"Ocurrió un error inesperado: {e}")
    else:
        st.warning("El área de texto está vacía.")
