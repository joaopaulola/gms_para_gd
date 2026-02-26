import streamlit as st
import pandas as pd
import re
import io
import base64

# --- Lógica de Conversão (Inalterada) ---
def parse_gms(gms_str):
    partes = re.findall(r"(\d+\.?\d*|[NSEW])", gms_str)
    if len(partes) < 4: return 0.0
    graus, minutos, segundos, direcao = float(partes[0]), float(partes[1]), float(partes[2]), partes[3]
    decimal = graus + (minutos / 60) + (segundos / 3600)
    if direcao in ['S', 'W', 'O']: decimal *= -1
    return decimal

# --- Configuração de Layout e Estilo ---
st.set_page_config(page_title="GMS para GD", layout="wide")

# Injeção de CSS para simular o fundo.png
st.markdown(f"""
    <style>
    .stApp {{
        background-color: #f4e7d7;
    }}
    .main-title {{
        font-family: 'Roboto', sans-serif;
        color: black;
        font-size: 42px;
        font-weight: bold;
        text-align: center;
        padding: 50px;
    }}
    /* Barra inferior fixa para as logos */
    .footer-bar {{
        position: fixed;
        left: 0;
        bottom: 0;
        width: 100%;
        background: linear-gradient(to right, #1a5276, #7d3c98, #145a32);
        color: white;
        text-align: center;
        padding: 10px;
        z-index: 999;
    }}
    /* Estilo do botão de conversão */
    div.stButton > button:first-child {{
        background-color: #1a5276;
        color: white;
        height: 3em;
        width: 100%;
        border-radius: 5px;
        font-weight: bold;
    }}
    </style>
    """, unsafe_allow_html=True)

# --- Conteúdo da Página ---
st.markdown('<div class="main-title">GMS para GD</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.info("Obs: a organização do arquivo deve seguir o modelo.txt.")
    uploaded_file = st.file_uploader("Arraste o arquivo modelo.txt aqui", type=["txt"])

    if uploaded_file is not None:
        if st.button("CONVERTER COORDENADAS"):
            stringio = io.StringIO(uploaded_file.getvalue().decode("utf-8"))
            df = pd.read_csv(stringio)
            
            resultados = []
            for _, row in df.iterrows():
                coords = row['coordenada'].strip().split(" ")
                if len(coords) == 2:
                    lat_dec = parse_gms(coords[0])
                    lon_dec = parse_gms(coords[1])
                    resultados.append([row['Id'], f"{lat_dec:.8f}", f"{lon_dec:.8f}"])
            
            df_final = pd.DataFrame(resultados, columns=['Id', 'Latitude', 'Longitude'])
            st.dataframe(df_final, use_container_width=True)
            
            csv = df_final.to_csv(index=False).encode('utf-8')
            st.download_button("📥 Baixar CSV Processado", csv, "resultado.csv", "text/csv")

# --- Rodapé com as Marcas ---
# Aqui você pode carregar a sua imagem fundo.png recortada ou apenas o banner inferior
st.markdown("""
    <div class="footer-bar">
        <p>Parceiros: MODERA ENGENHARIA | LBR | SCB BIM & GIS | GONENGE</p>
    </div>
    """, unsafe_allow_html=True)
