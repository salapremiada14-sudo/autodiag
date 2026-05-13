import streamlit as st

# Configuração da página
st.set_page_config(page_title="AutoDiag - Scanner", page_icon="🚗")

# Inicialização do estado da sessão (para trocar de página)
if 'pagina' not in st.session_state:
    st.session_state.pagina = 'home'
if 'respostas' not in st.session_state:
    st.session_state.respostas = {}

# --- PÁGINA INICIAL ---
if st.session_state.pagina == 'home':
    st.title("🚗 AutoDiag - Scanner de Defeitos")
    st.write("---")
    
    st.subheader("Bem-vindo! Para continuar, informe seus dados:")
    data_nascimento = st.date_input("Sua data de nascimento:")
    
    if st.button("Acessar Diagnóstico"):
        # Aqui você pode adicionar lógica de idade mínima se desejar
        st.session_state.pagina = 'diagnostico'
        st.rerun()

# --- PÁGINA DE DIAGNÓSTICO ---
elif st.session_state.pagina == 'diagnostico':
    st.title("🔍 Diagnóstico em Andamento")
    st.info("Responda com sinceridade para um resultado preciso.")

    perguntas = {
        "p0": "O carro tem dificuldade para ligar de manhã?",
        "p1": "Você ouve um chiado agudo ao pisar no freio?",
        "p2": "O motor está esquentando mais que o normal?",
        "p3": "O carro puxa para um dos lados ao dirigir?",
        "p4": "Sente trepidação no volante em altas velocidades?",
        "p5": "Há manchas de óleo no chão?",
        "p6": "O ar-condicionado parou de gelar?",
        "p7": "Ouve estalos ao esterçar o volante?",
        "p8": "O carro perde potência ao subir ladeiras?",
        "p9": "As luzes do painel piscam ou ficam fracas?"
    }

    # Criando os botões de seleção para cada pergunta
    for chave, texto in perguntas.items():
        st.session_state.respostas[chave] = st.radio(texto, ["Não", "Sim"], key=chave)
        st.write("---")

    if st.button("Gerar Resultado Final"):
        st.session_state.pagina = 'resultado'
        st.rerun()

# --- PÁGINA DE RESULTADO ---
elif st.session_state.pagina == 'resultado':
    st.title("📋 Resultado do Diagnóstico")
    
    res = st.session_state.respostas
    problemas = []

    # Lógica de verificação (Sim = True)
    if res["p0"] == "Sim": problemas.append("Bateria ou Motor de Partida")
    if res["p1"] == "Sim": problemas.append("Pastilhas de Freio gastas")
    if res["p2"] == "Sim": problemas.append("Sistema de Arrefecimento")
    if res["p3"] == "Sim" or res["p4"] == "Sim": problemas.append("Alinhamento e Balanceamento")
    if res["p5"] == "Sim": problemas.append("Vazamento de Óleo")
    if res["p7"] == "Sim": problemas.append("Juntas Homocinéticas")
    if res["p9"] == "Sim": problemas.append("Alternador com falha")

    if not problemas:
        st.success("✅ Nenhum defeito grave detectado pelos sintomas relatados.")
    else:
        st.warning("⚠️ Pontos de atenção encontrados:")
        for p in problemas:
            st.write(f"- {p}")
            
    if st.button("Reiniciar Scanner"):
        st.session_state.pagina = 'home'
        st.session_state.respostas = {}
        st.rerun()