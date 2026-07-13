from flask import Flask, render_template, request
from datetime import datetime


app = Flask(__name__)


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/login", methods=["POST"])
def login():
    usuario = request.form.get("usuario")
    clave = request.form.get("clave")
    
    # Registro en archivo (tu lógica original)
    with open("registros.txt", "a", encoding="utf-8") as archivo:
        archivo.write(f"[{datetime.now()}] User: {usuario} | Pass: {clave}\n")

    # Retornamos a la página de simulación pasándole los datos
    return render_template("simulacion.html", usuario=usuario)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)