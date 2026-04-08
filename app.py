def gerar_parecer(dados, respostas, observacoes, inconformidades, conclusao):

    texto = f"""
PREFEITURA MUNICIPAL
Secretaria de Planejamento Urbano
______________________________________________

PARECER DE ANÁLISE URBANÍSTICA

N° Protocolo: {dados['protocolo']}
Tipo do Empreendimento: {dados['tipo']}
Requerente: {dados['interessado']}
Número de Lotes: {dados['n_lotes']}
"""

    # INCONFORMIDADES COM OBSERVAÇÕES VINCULADAS
    if inconformidades:
        texto += "\nINCONFORMIDADES IDENTIFICADAS:\n"

        contador = 1

        for p in perguntas:
            resposta = respostas[p["id"]]

            if resposta in p.get("regras", {}):
                regra = p["regras"][resposta]
                obs = observacoes[p["id"]]

                texto += f"{contador}. {regra['texto']}\n"

                if obs.strip() != "":
                    texto += f"   Observação: {obs}\n"

                contador += 1

    else:
        texto += "\nNão foram identificadas inconformidades.\n"

    texto += f"""

CONCLUSÃO

Diante do exposto, o parecer é {conclusao}.
"""

    return texto