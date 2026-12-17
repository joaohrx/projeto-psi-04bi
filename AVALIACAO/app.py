from flask import Flask, render_template, request

from dados import oficinas
from processamento import filtrar_oficinas, validar_grupo

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def consultar():
    if request.method == "GET":
        return render_template("oficinas.html")

    texto = request.form.get("pessoas", "")
    resultado, erro = validar_grupo(texto)

    # 3. Substitua a resposta provisória abaixo pela integração da consulta.
    # O template oficinas.html espera as variáveis resultado e erro.
    return render_template("oficinas.html", resultado=resultado, erro=erro)


if __name__ == "__main__":
    app.run()
