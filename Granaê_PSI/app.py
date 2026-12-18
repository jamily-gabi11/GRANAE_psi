from flask import Flask, redirect, url_for, session as flask_session
from database import criando_banco
from controllers.auth import auth_bp
from controllers.categorias import categorias_bp
from controllers.lancamentos import lancamentos_bp

app = Flask(__name__)
app.secret_key = "chave_secreta_granae"
app.register_blueprint(auth_bp)
app.register_blueprint(categorias_bp)
app.register_blueprint(lancamentos_bp)

criando_banco()

@app.route("/")
def index():
    if flask_session.get("usuario_id"):
        return redirect(url_for("lancamentos.listar"))
    return redirect(url_for("auth.login"))


if __name__ == "__main__":
    app.run(debug=True)