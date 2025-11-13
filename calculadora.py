from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route('/soma/<int:n1>/<int:n2>')
def soma (n1,n2):
    resultado=n1+n2
    return f'resultado é: {resultado}'

@app.route('/subtração/<int:n1>/<int:n2>')
def subtração(n1,n2):
    resultado=n1-n2
    return f'resultado é:{resultado}'

@app.route('/multiplicação/<int:n1>/<int:n2>')
def multiplicação(n1,n2):
    resultado=n1*n2
    return f'resultado é:{resultado}'

@app.route('/divisão/<int:n1>/<int:n2>')
def divisão(n1,n2):
    if n2 == 0:
        return "Erro: não é possivel dividir por zero!"
    resultado = n1/n2
    return f'0 resultado da divisão é: {resultado}'

if __name__ == "__main__":
    app.run(debug=True)