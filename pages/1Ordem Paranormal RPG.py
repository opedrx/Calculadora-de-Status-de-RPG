import streamlit as st
from PIL import Image
import os

st.set_page_config(
    page_title="Calculadora de Status RPG", 
    page_icon="🎲", 
    layout="wide"
)

IMAGE_PATH = os.path.join("assets", "outrolado.webp") 
IMAGE_WIDTH = 150
col_esq, col_img, col_dir = st.columns([1, 2, 1]) 

try:
    img = Image.open(IMAGE_PATH)
    
    with col_img:
        st.image(
            img, 
            caption='"O Paranormal não vem para a nossa realidade de forma fácil."',  
            width=IMAGE_WIDTH,
            use_container_width=False
        )

except FileNotFoundError:
    st.warning(f"Aviso: Imagem não encontrada no caminho '{IMAGE_PATH}'. Verifique a pasta 'assets'.")

st.title("Veja os Status do Seu Personagem")
st.write("---") 

st.sidebar.header("Atributos Base")
agilidade = st.sidebar.number_input("Agilidade", min_value=0, max_value=99, value=0)
vigor = st.sidebar.number_input("Vigor", min_value=0, max_value=99, value=0)
presenca = st.sidebar.number_input("Presença", min_value=0, max_value=99, value=0)
forca = st.sidebar.number_input("Força", min_value=0, max_value=99, value=0)
intelecto = st.sidebar.number_input("Intelecto", min_value=0, max_value=99, value=0)

classe = st.radio(
    "Escolha a sua classe:",
    options=["Combatente", "Especialista", "Ocultista"],
    index=0
).lower()

nex = st.number_input(
    'Quanto de NEX seu personagem possui?:',
    min_value=0,
    step=5,
    value=0
)

if nex % 5 != 0:
    st.error('O NEX deve ser um múltiplo de 5 (5, 10, 15, 20...).')
    st.stop() 

CLASSES = {
    "combatente": {"pv_base": 20, "pv_bloco": 4, "pe_base": 2, "pe_bloco": 2, "sanidade_base": 12, "sanidade_bloco": 3},
    "especialista": {"pv_base": 16, "pv_bloco": 3, "pe_base": 3, "pe_bloco": 3, "sanidade_base": 16, "sanidade_bloco": 4},
    "ocultista": {"pv_base": 12, "pv_bloco": 2, "pe_base": 4, "pe_bloco": 4, "sanidade_base": 20, "sanidade_bloco": 5}
}

dadosclasses = CLASSES[classe]
nex_inicial = 5 
nex_subido = nex - nex_inicial 
nex_blocos = nex_subido // 5 

total_pe = (dadosclasses["pe_base"] + presenca) + (dadosclasses["pe_bloco"] + presenca) * nex_blocos
total_pv = (dadosclasses["pv_base"] + vigor) + (dadosclasses["pv_bloco"] + vigor) * nex_blocos
total_san = (dadosclasses["sanidade_base"]) + (dadosclasses["sanidade_bloco"]) * nex_blocos
defesa = 10 + agilidade

st.subheader('🛡️ Status Final')
st.write("---")

col1_res, col2_res, col3_res = st.columns(3)

with col1_res:
    st.metric("NEX:", f"{nex}%")
    st.metric("Pontos de Vida (PV):", total_pv)
with col2_res:
    st.metric("Pontos de Esforço (PE):", total_pe)
    st.metric("Sanidade:", total_san)
with col3_res:
    st.metric("Defesa Base:", f"{defesa}")
    st.markdown("**( + Modificadores)**")

st.info("Os cálculos seguem as regras de aumento de NEX (a cada 5%) com base nos atributos Vigor, Presença e Agilidade, respectivamente.")