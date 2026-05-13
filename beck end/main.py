from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import mysql.connector

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="elias123",
        database="tela"
    )

class Usuario(BaseModel):
    nome: str
    gmail: str
    senha: str

@app.post("/login")
def salvar_login(usuario: Usuario):

    try:

        conexao = conectar()
        cursor = conexao.cursor()

        sql = """
        INSERT INTO login (nome, gmail, senha)
        VALUES (%s, %s, %s)
        """

        valores = (
            usuario.nome,
            usuario.gmail,
            usuario.senha
        )

        cursor.execute(sql, valores)

        conexao.commit()

        cursor.close()
        conexao.close()

        return {"mensagem": "Usuário salvo com sucesso"}

    except Exception as e:

        return {"erro": str(e)}