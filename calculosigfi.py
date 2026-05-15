import streamlit as st
import pandas as pd

# Configuração da página
st.set_page_config(page_title="Calculadora SIGFI", page_icon="⚡")

# --- BANCO DE DADOS (Baseado na imagem enviada) ---
precos = {
    "80": {
        "instalacao": 6335.20,
        "estrutura": 6409.81,
        "pv": 22060.97,
        "retirada": 1211.14
    },
    "120": {
        "instalacao": 7502.20,
        "estrutura": 7433.92,
        "pv": 28191.62,
        "retirada": 1345.80
    },
    "180": {
        "instalacao": 8492.55,
        "estrutura": 8485.81,
        "pv": 41928.72,
        "retirada": 1345.80
    },
    "30": { # Adicionado apenas para opção de retirada conforme item 890
        "retirada": 1076.63
    }
}

# --- INTERFACE ---
st.title("📊 Calculadora de Orçamentos SIGFI")
st.markdown("---")

# 1. Escolha do tipo de serviço
tipo_servico = st.radio(
    "Selecione o tipo de serviço:",
    ("Ligação Nova", "Aumento de Potência (Alteração de Carga)")
)

col1, col2 = st.columns(2)

with col1:
    modelo_novo = st.selectbox("Selecione o Sistema SIGFI (Novo):", ["80", "120", "180"])

# Lógica específica para Aumento de Potência
custo_retirada = 0.0
modelo_antigo = None

if tipo_servico == "Aumento de Potência (Alteração de Carga)":
    with col2:
        modelo_antigo = st.selectbox("Selecione o Sistema a ser RETIRADO:", ["30", "80", "120", "180"])
        custo_retirada = precos[modelo_antigo]["retirada"]

# --- CÁLCULOS ---
dados_novo = precos[modelo_novo]
v_instalacao = dados_novo["instalacao"]
v_estrutura = dados_novo["estrutura"]
v_pv = dados_novo["pv"]

if tipo_servico == "Ligação Nova":
    total = v_instalacao + v_estrutura + v_pv
    itens = [
        {"Descrição": f"Instalação Sistema SIGFI {modelo_novo}", "Valor": v_instalacao},
        {"Descrição": f"Estrutura de Fixação SIGFI {modelo_novo}", "Valor": v_estrutura},
        {"Descrição": f"Sistema Fotovoltaico SIGFI {modelo_novo}", "Valor": v_pv},
    ]
else:
    # Regra: Retirar Antiga + Instalação Nova + Estrutura Nova + Sistema PV
    total = custo_retirada + v_instalacao + v_estrutura + v_pv
    itens = [
        {"Descrição": f"RETIRAR Estrutura SIGFI {modelo_antigo}", "Valor": custo_retirada},
        {"Descrição": f"Instalação Sistema SIGFI {modelo_novo}", "Valor": v_instalacao},
        {"Descrição": f"Estrutura de Fixação SIGFI {modelo_novo}", "Valor": v_estrutura},
        {"Descrição": f"Sistema Fotovoltaico SIGFI {modelo_novo}", "Valor": v_pv},
    ]

# --- EXIBIÇÃO DO RESULTADO ---
st.markdown("### Resumo do Orçamento")
df_resumo = pd.DataFrame(itens)
df_resumo["Valor"] = df_resumo["Valor"].map("R$ {:,.2f}".format)
st.table(df_resumo)

st.subheader(f"Total Geral: R$ {total:,.2f}")

# --- NOTAS DE RODAPÉ ---
with st.expander("Ver detalhes das regras"):
    if tipo_servico == "Ligação Nova":
        st.info("Considerado: Instalação + Estrutura + Sistema Fotovoltaico")
    else:
        st.info("Considerado: Retirada da Estrutura Antiga + Instalação Nova + Estrutura Nova + Sistema Fotovoltaico")