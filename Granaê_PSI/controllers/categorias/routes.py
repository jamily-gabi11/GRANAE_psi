from flask import request, render_template, flash, session as flask_session, redirect, url_for

from controllers.categorias import categorias_bp
from database import session
from models.models import Categoria
from utils.validacoes import validar_texto


@categorias_bp.route("/categorias", methods=["GET"])
def listar():
    if not flask_session.get("usuario_id"):
        return redirect(url_for("auth.login"))
    categorias = session.query(Categoria).order_by(Categoria.nome).all()
    return render_template("categorias/categorias.html", categorias=categorias)


@categorias_bp.route("/categorias/nova", methods=["POST"])
def cadastro_categoria():
    if not flask_session.get("usuario_id"):
        return redirect(url_for("auth.login"))

    nome, erro = validar_texto(request.form.get("nome"), "Nome")
    tipo_padrao = (request.form.get("tipo_padrao") or "despesa").strip().lower()

    if erro:
        flash(erro, "erro")
        return redirect(url_for("categorias.listar"))

    existente = session.query(Categoria).filter_by(nome=nome).first()
    if existente:
        flash("Essa categoria já foi cadastrada.", "erro")
        return redirect(url_for("categorias.listar"))

    nova = Categoria(nome=nome, tipo_padrao=tipo_padrao, usuario_id=flask_session["usuario_id"])
    session.add(nova)
    session.commit()
    flash("Categoria cadastrada com sucesso.", "sucesso")
    return redirect(url_for("categorias.listar"))
