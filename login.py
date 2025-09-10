import streamlit as st
import emoji

# Inicializa o "banco de dados em memória"
if "usuario" not in st.session_state:
    st.session_state.usuario = None
    st.session_state.senha = None
if "tela" not in st.session_state:
    st.session_state.tela = "menu"  # começa no menu inicial

# --- Funções ---
def mostrar_menu():
    st.title(emoji.emojize("Menu Portifolio Nobis 👌👌👌✌️ "))
    if st.button("Entrar", use_container_width=True):
        st.session_state.tela = "login"
    if st.button("Cadastrar", use_container_width=True):
        st.session_state.tela = "cadastro"

def login_senha():
    st.title("Entrar no sistema menu")
    with st.form("form_login", clear_on_submit=True):
        login = st.text_input("Login", autocomplete="off")
        senha = st.text_input("Senha", autocomplete="off", type="password")
        submit = st.form_submit_button("Entrar")
    
    if submit:
        if st.session_state.usuario and st.session_state.senha:
            if login == st.session_state.usuario and senha == st.session_state.senha:
                st.success("✅ Login realizado com sucesso!")
            else:
                st.error("❌ Login ou senha incorretos.")
        else:
            st.warning("⚠️ Nenhum usuário cadastrado ainda. Faça o cadastro primeiro.")

def cadastre():
    st.title("Cadastre seu login e senha 🪪⌨️")
    with st.form("form_cadastro", clear_on_submit=True):
        logincd = st.text_input("Login", autocomplete="off")
        senha_cd = st.text_input("Senha", autocomplete="off", type="password")
        cadastrarcd = st.form_submit_button("Cadastrar")

    if cadastrarcd:
        st.session_state.usuario = logincd
        st.session_state.senha = senha_cd
        st.success("✅ Usuário cadastrado com sucesso!")
        st.session_state.tela = "menu"  # volta ao menu depois de cadastrar

# --- Controle de telas ---
if st.session_state.tela == "menu":
    mostrar_menu()
elif st.session_state.tela == "login":
    login_senha()
elif st.session_state.tela == "cadastro":
    cadastre()

#streamlit run "C:\Users\Washington\Devaprender\login.py"