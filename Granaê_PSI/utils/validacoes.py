from datetime import datetime


def validar_texto(valor, nome_campo):
    texto = (valor or "").strip()
    if not texto:
        return None, f"O campo {nome_campo} é obrigatório e não pode conter apenas espaços."
    return texto, None


def converter_valor(valor_str):
    texto = (valor_str or "").strip()
    if not texto:
        return None, "O campo Valor é obrigatório."
    if "," in texto:
        texto = texto.replace(".", "").replace(",", ".")
    try:
        valor = float(texto)
    except ValueError:
        return None, "Informe um valor numérico válido (ex.: 85,50)."
    if valor <= 0:
        return None, "O valor deve ser maior que zero."
    return round(valor, 2), None


def converter_data(data_str):
    texto = (data_str or "").strip()
    if not texto:
        return None, "A data é obrigatória."
    try:
        return datetime.strptime(texto, "%Y-%m-%d").date(), None
    except ValueError:
        return None, "Formato de data inválido."


def calcular_resumo(lancamentos):
    total_entradas = sum(l.valor for l in lancamentos if l.tipo == "receita")
    total_saidas = sum(l.valor for l in lancamentos if l.tipo == "despesa")
    qtd_entradas = sum(1 for l in lancamentos if l.tipo == "receita")
    qtd_saidas = sum(1 for l in lancamentos if l.tipo == "despesa")
    return {
        "saldo": round(total_entradas - total_saidas, 2),
        "total_entradas": round(total_entradas, 2),
        "total_saidas": round(total_saidas, 2),
        "qtd_entradas": qtd_entradas,
        "qtd_saidas": qtd_saidas,
    }
