from flask import request, render_template, url_for, redirect, session as flask_session, flash
from werkzeug.security import generate_password_hash, check_password_hash

from controllers.auth import auth_bp
from database import session
from models.models import Usuario
from utils.validacoes import validar_texto

@auth_bp.route("/cadastro", methods=["POST", "GET"])
def cadastrar():
    if request.method == "POST":
        nome, erro_nome = validar_texto(request.form.get("nome"), "Nome")
        email, erro_email = validar_texto(request.form.get("email"), "E-mail")
        senha = request.form.get("senha") or ""

        if erro_nome or erro_email:
            flash(erro_nome or erro_email, "erro")
            return redirect(url_for("auth.cadastrar"))
        if len(senha) < 8:
            flash("A senha deve ter no mínimo 8 caracteres.", "erro")
            return redirect(url_for("auth.cadastrar"))

        usuario_existente = session.query(Usuario).filter_by(email=email).first()
        if usuario_existente:
            flash("Esse e-mail já está cadastrado.", "erro")
            return redirect(url_for("auth.cadastrar"))

        usuario_novo = Usuario(nome=nome, email=email, senha=generate_password_hash(senha))
        session.add(usuario_novo)
        session.commit()
        flash("Cadastro realizado! Faça login.", "sucesso")
        return redirect(url_for("auth.login"))
    return render_template("auth/cadastro.html")

@auth_bp.route("/login", methods=["POST", "GET"])
def login():
    if request.method == "POST":
        email = (request.form.get("email") or "").strip()
        senha = request.form.get("senha") or ""

        usuario = session.query(Usuario).filter_by(email=email).first()
        if usuario and check_password_hash(usuario.senha, senha):
            flask_session["usuario_id"] = usuario.id
            flask_session["usuario_nome"] = usuario.nome
            return redirect(url_for("lancamentos.listar"))
        else:
            flash("Informações incorretas.", "erro")
            return redirect(url_for("auth.login"))
    return render_template("auth/login.html")

@auth_bp.route("/logout")
def logout():
    flask_session.clear()
    return redirect(url_for("auth.login"))
