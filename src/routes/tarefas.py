from flask import Blueprint, render_template, request, redirect, url_for
from src.database import conectar

tarefas_bp = Blueprint("tarefas", __name__)


@tarefas_bp.route("/tarefas/cadastrar", methods=["GET", "POST"])
def cadastrar():
    if request.method == "POST":
        titulo = request.form.get("titulo")
        descricao = request.form.get("descricao")
        status = request.form.get("status")

        conexao = conectar()

        try:
            with conexao.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO tarefas (titulo, descricao, status)
                    VALUES (%s, %s, %s)
                    """,
                    (titulo, descricao, status)
                )

            conexao.commit()

        finally:
            conexao.close()

        return redirect(url_for("tarefas.listar"))

    return render_template("tarefas.html")


@tarefas_bp.route("/tarefas")
def listar():
    conexao = conectar()

    try:
        with conexao.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM tarefas ORDER BY id DESC"
            )
            tarefas = cursor.fetchall()

    finally:
        conexao.close()

    return render_template(
        "lista_tarefas.html",
        tarefas=tarefas
    )


@tarefas_bp.route("/tarefas/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    conexao = conectar()

    try:
        with conexao.cursor() as cursor:
            if request.method == "POST":
                titulo = request.form.get("titulo")
                descricao = request.form.get("descricao")
                status = request.form.get("status")

                cursor.execute(
                    """
                    UPDATE tarefas
                    SET titulo = %s, descricao = %s, status = %s
                    WHERE id = %s
                    """,
                    (titulo, descricao, status, id)
                )

                conexao.commit()
                return redirect(url_for("tarefas.listar"))

            cursor.execute(
                "SELECT * FROM tarefas WHERE id = %s",
                (id,)
            )

            tarefa = cursor.fetchone()

            if tarefa is None:
                return "Tarefa não encontrada.", 404

    finally:
        conexao.close()

    return render_template("editar_tarefa.html", tarefa=tarefa)


@tarefas_bp.route("/tarefas/excluir/<int:id>", methods=["POST"])
def excluir(id):
    conexao = conectar()

    try:
        with conexao.cursor() as cursor:
            cursor.execute(
                "DELETE FROM tarefas WHERE id = %s",
                (id,)
            )

        conexao.commit()

    finally:
        conexao.close()

    return redirect(url_for("tarefas.listar"))
