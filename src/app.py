from flask import Flask
from src.database import criar_tabela
from src.routes.tarefas import tarefas_bp

app = Flask(__name__)

app.register_blueprint(tarefas_bp)


@app.route("/")
def inicio():
    return """
    <h1>Bem-vindo ao TaskFlow!</h1>
    <p>Sistema de gerenciamento de tarefas.</p>
    <p>Organize, acompanhe e gerencie suas atividades.</p>
    """


if __name__ == "__main__":
    criar_tabela()
    app.run(debug=True)
