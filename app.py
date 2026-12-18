from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
from database import conectar, criar_banco

app = Flask(__name__)

criar_banco()

@app.route("/")
def inicio():
    conexao = None
    cursor = None
    dados = None
    total = None

    try:
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        cursor.execute("SELECT * FROM cadastros ORDER BY id DESC")
        dados = cursor.fetchall()
        total = len(dados)      
    except mysql.connector.Error as erro:
        print(f"Erro ao selecionar os pets: {erro}")
    finally:
        if cursor:
            cursor.close()
        if conexao:
            conexao.close()    
    return render_template("index.html", dados = dados, total= total)

@app.route("/cadastrar", methods=["POST"])
def cadastrar():
    conexao = None
    cursor = None

    nome_cliente = request.form["nome_cliente"]
    telefone = request.form["telefone"]
    email = request.form["email"]
    nome_pet = request.form["nome_pet"]
    especie = request.form["especie"]
    raca = request.form["raca"]
    idade = request.form["idade"]
    
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute("""INSERT INTO cadastros
                (nome_cliente, telefone, email, nome_pet, especie, raca, idade) 
                VALUES (%s,%s,%s,%s,%s,%s,%s)
            """,
            (nome_cliente, telefone, email, nome_pet, especie, raca, idade)           
        )
        conexao.commit()
        return redirect(url_for("inicio"))

    except mysql.connector.Error as erro:
        print(f"Erro ao cadastrar pet: {erro}")
    finally:
        if cursor:
            cursor.close()
        if conexao:
            conexao.close()


@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    conexao = None
    cursor = None
    dado = None

    try:
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)

        if request.method == "POST":

            nome_cliente = request.form["nome_cliente"]
            telefone = request.form["telefone"]
            email = request.form["email"]
            nome_pet = request.form["nome_pet"]
            especie = request.form["especie"]
            raca = request.form["raca"]
            idade = request.form["idade"]

            cursor.execute("""
                UPDATE cadastros SET
                nome_cliente=%s,
                telefone=%s,
                email=%s,
                nome_pet=%s,
                especie=%s,
                raca=%s,
                idade=%s
                WHERE id=%s
            """, 
            (nome_cliente, telefone, email, nome_pet, especie, raca, idade, id))

            conexao.commit()

            return redirect(url_for("inicio"))

        cursor.execute("SELECT * FROM cadastros WHERE id = %s",(id,))

        dado = cursor.fetchone()

        return render_template("editar.html", dado=dado)

    except mysql.connector.Error as erro:
        print(f"Erro ao atualizar pet: {erro}")
        return "Erro ao processar cadastro!", 500

    finally:
        if cursor:
            cursor.close()
        if conexao:
            conexao.close()


@app.route("/excluir/<int:id>", methods=["POST"])
def excluir(id):
    conexao = None
    cursor = None

    try:
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute("DELETE FROM cadastros WHERE id = %s",(id,))
        conexao.commit()

        return redirect(url_for("inicio"))

    except mysql.connector.Error as erro:
        print(f"Erro ao excluir pet: {erro}")

    finally:
        if cursor:
            cursor.close()
        if conexao:
            conexao.close()

if __name__ == "__main__":
    app.run(debug=True)