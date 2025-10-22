from flask import Flask, render_template
from mysql.connector import (connection)

app = Flask (__name__)

def conexao():
    cnx = connection.MySQLConnection(
        user = "root",
        password = "labinfo",
        host = "127.0.0.1",
        database = "academico")

    return cnx

@app.route("/um")
def um():
    con = conexao()
    cursor = con.cursor(dictionary=True)
    sql = "select nome,cidade \
    from alunos order by alunos.nome asc"
    cursor.execute(sql)
    resposta = cursor.fetchall()

    return render_template('um.html', bd = resposta)

@app.route("/dois")
def dois():
    con = conexao()
    cursor = con.cursor(dictionary=True)
    sql = "select aluno_id, nome, email from alunos where nome like 'A%'"
    cursor.execute(sql)
    resposta = cursor.fetchall()

    return render_template('dois.html', bd = resposta)

@app.route("/tres")
def tres():
    con = conexao()
    cursor = con.cursor(dictionary=True)
    sql = "select nome, cidade, nota_media from alunos where nota_media > 8.0"
    cursor.execute(sql)
    resposta = cursor.fetchall()

    return render_template('tres.html', bd = resposta)

@app.route("/quatro")
def quatro():
    con = conexao()
    cursor = con.cursor(dictionary=True)
    sql = "select nome, nota_media	from alunos where nota_media < 7.0"
    cursor.execute(sql)
    resposta = cursor.fetchall()

    return render_template('quatro.html', bd = resposta)

@app.route("/cinco")
def cinco():
    con = conexao()
    cursor = con.cursor(dictionary=True)
    sql = "select count(*) as quantidade from alunos where cidade = 'Natal'"
    cursor.execute(sql)
    resposta = cursor.fetchone()

    return render_template('cinco.html', bd = resposta)

@app.route("/seis")
def seis():
    con = conexao()
    cursor = con.cursor(dictionary=True)
    sql = "SELECT alunos.nome AS aluno, cursos.nome AS curso, matriculas.status from alunos,cursos,matriculas where alunos.aluno_id = matriculas.aluno_id and matriculas.curso_id = cursos.curso_id;"
    cursor.execute(sql)
    resposta = cursor.fetchall()

    return render_template('seis.html', bd = resposta)

@app.route("/sete")
def sete():
    con = conexao()
    cursor = con.cursor(dictionary=True)
    sql = "SELECT alunos.nome AS aluno, cursos.nome AS curso, matriculas.data_matricula from alunos, cursos, matriculas where matriculas.aluno_id = alunos.aluno_id and matriculas.curso_id = cursos.curso_id \
    and matriculas.status = 'Ativa' and preco > 700"
    cursor.execute(sql)
    resposta = cursor.fetchall()

    return render_template('sete.html', bd = resposta)

@app.route("/oito")
def oito():
    con = conexao()
    cursor = con.cursor(dictionary=True)
    sql = "SELECT alunos.nome AS aluno, cursos.nome AS curso, matriculas.status\
    from alunos, matriculas, cursos where matriculas.aluno_id = alunos.aluno_id and matriculas.curso_id = cursos.curso_id \
    and cursos.area = 'Tecnologia';"
    cursor.execute(sql)
    resposta = cursor.fetchall()

    return render_template('oito.html', bd = resposta)
