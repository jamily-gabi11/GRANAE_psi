from datetime import date
from werkzeug.security import generate_password_hash

from database import criando_banco, session
from models.models import Usuario, Categoria, Lancamento


def popular_banco():
    criando_banco()

    usuario_existente = session.query(Usuario).filter_by(email="Joaildo@granae.local").first()
    if usuario_existente:
        print("Os dados de demonstração já existem.")
        return

    usuario = Usuario(
        nome="Joaildo Maia",
        email="Joaildo@granae.local",
        senha=generate_password_hash("psi1234"),
    )
    session.add(usuario)
    session.flush()

    categoria_moradia = Categoria(nome="Moradia", tipo_padrao="despesa", usuario_id=usuario.id)
    categoria_educacao = Categoria(nome="Educação", tipo_padrao="despesa", usuario_id=usuario.id)
    categoria_alimentacao = Categoria(nome="Alimentação", tipo_padrao="despesa", usuario_id=usuario.id)
    categoria_transporte = Categoria(nome="Transporte", tipo_padrao="despesa", usuario_id=usuario.id)
    categoria_freelance = Categoria(nome="Freelance", tipo_padrao="receita", usuario_id=usuario.id)
    categoria_salario = Categoria(nome="Salário", tipo_padrao="receita", usuario_id=usuario.id)
    categoria_mesada = Categoria(nome="Mesada / Bolsa", tipo_padrao="receita", usuario_id=usuario.id)
    session.add_all([
        categoria_moradia, categoria_educacao, categoria_alimentacao,
        categoria_transporte, categoria_freelance, categoria_salario, categoria_mesada
    ])
    session.flush()

    lancamentos = [
        Lancamento(descricao="Aluguel", valor=800.00, tipo="despesa", data=date(2026, 12, 1), categoria_id=categoria_moradia.id, usuario_id=usuario.id),
        Lancamento(descricao="Curso Online", valor=200.00, tipo="despesa", data=date(2026, 12, 3), categoria_id=categoria_educacao.id, usuario_id=usuario.id),
        Lancamento(descricao="Job", valor=400.00, tipo="receita", data=date(2026, 12, 5), categoria_id=categoria_freelance.id, usuario_id=usuario.id),
        Lancamento(descricao="Salário Mensal", valor=2800.00, tipo="receita", data=date(2026, 12, 6), categoria_id=categoria_salario.id, usuario_id=usuario.id),
        Lancamento(descricao="Restaurante", valor=85.00, tipo="despesa", data=date(2026, 12, 10), categoria_id=categoria_alimentacao.id, usuario_id=usuario.id),
        Lancamento(descricao="Combustível", valor=120.00, tipo="despesa", data=date(2026, 12, 12), categoria_id=categoria_transporte.id, usuario_id=usuario.id),
        Lancamento(descricao="Supermercado", valor=530.00, tipo="despesa", data=date(2026, 12, 15), categoria_id=categoria_alimentacao.id, usuario_id=usuario.id),
    ]
    session.add_all(lancamentos)
    session.commit()
    print("Banco populado! Login: Joaildo@granae.local | Senha: psi1234")


if __name__ == "__main__":
    popular_banco()
