import streamlit as st
from supabase import create_client, Client
import time

URL = st.secrets["SUPABASE_URL"]
KEY = st.secrets["SUPABASE_KEY"]

# HEADERS = {
# "apikey": KEY ,
# "Authorization" : f"Bearer + {KEY}" ,
# "Content-tyoe" : "application/json"
# }

supabase: Client = create_client(URL, KEY)

#CRUD - Creat, Read, Update e Delete

# Criar Registros(Creat):
def add_alunos(nome, email, cidade):
    supabase.table("alunos").insert({
        "nome": nome,
        "email": email, 
        "cidade": cidade
    }).execute()

# Ler os dados da tabela (Read):
def get_alunos():
    resposta = supabase.table("alunos").select("*").order("nome").execute()
    return resposta.data

# Updates na tabela (Update):
def update_alunos(id, nome, email, cidade):
    supabase.table("alunos").update({
        "nome": nome,
        "email": email, 
        "cidade": cidade
    }).eq("id", id).execute()

# Deletar na tabela (Delete):
def delete_aluno(id):
    supabase.table("alunos").delete().eq("id", id).execute()
    return id

# Iniciando o Streamlit

st.title("Aprendendo CRUD")

read_alunos, create_aluno, atualizar_alunos, deletar_alunos = st.tabs(["Consultar Alunos", "Criar Aluno", "Atualizar Alunos", "Deletar Alunos"])

with read_alunos:
    alunos = get_alunos()
    if alunos:
        for x in alunos:
            st.write(f"**{x["nome"]}** -- {x["email"]} -- {x["cidade"]}")

with create_aluno:
    with st.form("Novo_Aluno"):
        nome = st.text_input("Nome")
        email = st.text_input("Email")
        cidade = st.text_input("Cidade")
        if st.form_submit_button("Adicionar"):
            if nome and email:
                add_alunos(nome, email, cidade)
                st.success(f"O {nome} foi salvo com sucesso!")
                time.sleep(5)
                st.rerun()
            else: 
                st.warning("Nome e email são obrigatórios")

with atualizar_alunos:
        alunos = get_alunos()
        if not alunos:
            st.info("Nenhum para editar")
        else:
            opcoes = {} #Dict
            chaves = [] #Lista

            for aluno in alunos:
                chaves_unica = aluno["nome"] + " (" + aluno["email"] + ")" # armezenando dentro da lista
                opcoes[chaves_unica] = aluno
                chaves.append(chaves_unica)

            # Criar o box de seleção da página
            aluno_selecionado = st.selectbox(
                "Selecione", 
                chaves, 
                key="edit_select"
            )

            aluno_selecionado_para_atualizar = opcoes[aluno_selecionado]

            with st.form("form_editar"):
                novo_nome = st.text_input("Nome", value=aluno_selecionado_para_atualizar["nome"])
                novo_email = st.text_input("Email", value=aluno_selecionado_para_atualizar["email"])
                nova_cidade = st.text_input("Cidade", value=aluno_selecionado_para_atualizar["cidade"])

                if st.form_submit_button("Salvar"):
                    update_alunos(aluno_selecionado_para_atualizar['id'], novo_nome, novo_email, nova_cidade)
                    st.success("Dados de aluno atualizado")
                    time.sleep(5)
                    st.rerun()

with deletar_alunos:
    alunos = get_alunos()

    if not alunos:
        st.info("Nenhum aluno para excluir")
    else:
        opcoes = {}
        chaves = []

    for aluno in alunos:
        chave_unica = aluno ["nome"] + " (" + aluno["email"] + ")"
        opcoes[chave_unica] = aluno
        chaves.append(chave_unica)

    selecionado = st.selectbox(
        "Selecione para excluir", 
        chaves, 
        key = "del_select"
    )

    aluno_selecionado = opcoes[selecionado]

    st.warning("Você está prestes a excluir o aluno: " + aluno_selecionado["nome"])

    if st.button("Excluir", type="primary"):
        delete_aluno(aluno_selecionado["id"])
        st.success("Aluno excluído")
        time.sleep(5)
        st.rerun()