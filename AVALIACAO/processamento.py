
def validar_grupo(texto):
    """Recebe texto. Devolve (tamanho, None) ou (None, mensagem)."""
    texto = texto.strip()

    if texto == "":
        return None, "O tamanho do grupo é obrigatório"
    try:
        tamanho = int(texto)
    except ValueError:
        return None, "O tamanho deve ser um valor inteiro"
    if tamanho < 1 or tamanho > 8:
        return None, "O grupo só pode ter entre 1 e 8 membros"
    
    return tamanho, None
    


def filtrar_oficinas(oficinas, tamanho):
    """Recebe uma lista e um inteiro válido. Devolve uma lista de oficinas."""
    lista_oficinas = []
    for oficina in oficinas:
        if oficina["aberta"] == True and oficina["vagas"] >= tamanho:
            lista_oficinas.append(oficina)
    return lista_oficinas


# 4. Explique uma decisão. Complete os comentários abaixo.
# Trecho que decide a inclusão:

# Robótica e Cinema para um grupo de 4 pessoas:
# Cinema não entra por que a oficina está marcada como Fechada.

# Se precisasse sobrar uma vaga após acomodar o grupo (regra e resultado):
# A regra mudaria para oficina["vagas"] >= tamanho + 1. Isso resultaria na inclusão de Robótica, Cordel e Fotografia no grupo de 2 e de Fotografia no grupo de 4.
# Todas as demais oficinas seriam excluídas com essa nova regra.
