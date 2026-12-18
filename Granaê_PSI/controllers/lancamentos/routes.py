from datetime import date
from flask import request, render_template, flash, session as flask_session, redirect, url_for

from controllers.lancamentos import lancamentos_bp
from database import session
from models.models import Lancamento, Categoria
from utils.validacoes import validar_texto, converter_valor, converter_data, calcular_resumo


@lancamentos_bp.route("/financeiro")
def listar():
    usuario_id = flask_session.get("usuario_id")
    if not usuario_id:
        return redirect(url_for("auth.login"))

    busca = (request.args.get("busca") or "").strip()
    tipo_filtro = (request.args.get("tipo") or "").strip().lower()
    categoria_id = request.args.get("categoria_id", type=int)

    query = session.query(Lancamento).filter_by(usuario_id=usuario_id)
    if busca:
        query = query.filter(Lancamento.descricao.ilike(f"%{busca}%"))
    if tipo_filtro in ("receita", "despesa"):
        query = query.filter_by(tipo=tipo_filtro)
    if categoria_id:
        query = query.filter_by(categoria_id=categoria_id)

    lancamentos = query.order_by(Lancamento.data.desc(), Lancamento.id.desc()).all()
    todos = session.query(Lancamento).filter_by(usuario_id=usuario_id).all()
    resumo = calcular_resumo(todos)
    categorias = session.query(Categoria).order_by(Categoria.nome).all()

    return render_template("lancamentos/financeiro.html", lancamentos=lancamentos, resumo=resumo, categorias=categorias, busca=busca, tipo_filtro=tipo_filtro, categoria_id=categoria_id, hoje=date.today().isoformat())

@lancamentos_bp.route("/financeiro/novo", methods=["POST"])
def novo_lancamento():
    usuario_id = flask_session.get("usuario_id")
    if not usuario_id:
        return redirect(url_for("auth.login"))

    descricao, erro_desc = validar_texto(request.form.get("descricao"), "Descrição")
    valor, erro_val = converter_valor(request.form.get("valor"))
    data_obj, erro_data = converter_data(request.form.get("data"))
    tipo = (request.form.get("tipo") or "").strip().lower()
    categoria_id = request.form.get("categoria_id")

    if erro_desc or erro_val or erro_data:
        flash(erro_desc or erro_val or erro_data, "erro")
        return redirect(url_for("lancamentos.listar"))
    if tipo not in ("receita", "despesa"):
        flash("Tipo inválido. Escolha receita ou despesa.", "erro")
        return redirect(url_for("lancamentos.listar"))

    categoria = session.query(Categoria).get(int(categoria_id)) if categoria_id and categoria_id.isdigit() else None
    if not categoria:
        flash("Selecione uma categoria válida.", "erro")
        return redirect(url_for("lancamentos.listar"))

    lancamento = Lancamento(descricao=descricao, valor=valor,tipo=tipo, data=data_obj, categoria_id=categoria.id, usuario_id=usuario_id)
    session.add(lancamento)
    session.commit()
    flash("Lançamento cadastrado.", "sucesso")
    return redirect(url_for("lancamentos.listar"))


@lancamentos_bp.route("/financeiro/editar/<int:lancamento_id>", methods=["POST", "GET"])
def editar_lancamento(lancamento_id):
    usuario_id = flask_session.get("usuario_id")
    if not usuario_id:
        return redirect(url_for("auth.login"))

    lancamento = session.query(Lancamento).get(lancamento_id)
    if not lancamento or lancamento.usuario_id != usuario_id:
        return redirect(url_for("lancamentos.listar"))
    categorias = session.query(Categoria).order_by(Categoria.nome).all()

    if request.method == "POST":
        descricao, erro_desc = validar_texto(request.form.get("descricao"), "Descrição")
        valor, erro_val = converter_valor(request.form.get("valor"))
        data_obj, erro_data = converter_data(request.form.get("data"))
        tipo = (request.form.get("tipo") or "").strip().lower()
        categoria_id = request.form.get("categoria_id")

        if erro_desc or erro_val or erro_data:
            flash(erro_desc or erro_val or erro_data, "erro")
            return render_template("lancamentos/editar_lancamento.html", lancamento=lancamento, categorias=categorias)

        lancamento.descricao = descricao
        lancamento.valor = valor
        lancamento.tipo = tipo
        lancamento.data = data_obj
        lancamento.categoria_id = int(categoria_id)
        session.commit()
        flash("Lançamento atualizado.", "sucesso")
        return redirect(url_for("lancamentos.listar"))
    return render_template("lancamentos/editar_lancamento.html", lancamento=lancamento, categorias=categorias)


@lancamentos_bp.route("/financeiro/excluir/<int:lancamento_id>", methods=["POST"])
def excluir_lancamento(lancamento_id):
    usuario_id = flask_session.get("usuario_id")
    if not usuario_id:
        return redirect(url_for("auth.login"))

    lancamento = session.query(Lancamento).get(lancamento_id)
    if lancamento and lancamento.usuario_id == usuario_id:
        session.delete(lancamento)
        session.commit()
        flash("Lançamento excluído.", "sucesso")
    return redirect(url_for("lancamentos.listar"))
