from flask import Flask, render_template, request

app = Flask(__name__, template_folder="../frontend",
            static_folder="static")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/pedido", methods=["POST"])
def pedido():
    nombre = request.form["nombre"]
    producto = request.form["producto"].lower()
    cantidad_texto = request.form["cantidad"]

    if not nombre or not nombre.strip():
        return render_template("resultado.html",
            clase="mensaje-rechazado",
            mensaje="Pedido rechazado: El nombre no puede estar vacío.")

    precios = {
        "café": 3000,
        "té": 2500,
        "jugo": 4000,
        "agua": 2000,
        "chocolate": 3500
    }

    try:
        cantidad = int(cantidad_texto)

        if cantidad < 1 or cantidad > 10:
            return render_template("resultado.html",
                clase="mensaje-rechazado",
                mensaje="Pedido rechazado: La cantidad debe ser entre 1 y 10.")

        if producto not in precios:
            return render_template("resultado.html",
                clase="mensaje-rechazado",
                mensaje="Pedido rechazado: Producto no válido (elija café, té, jugo, agua o chocolate).")

        total = precios[producto] * cantidad

        archivo = open("pedidos.txt", "a")
        archivo.write(f"Cliente: {nombre} /// Producto: {producto} /// Cantidad: {cantidad} /// Total: {total}\n")
        archivo.close()

        return render_template("resultado.html",
                clase="mensaje-aprobado",
                mensaje=f"Pedido aprobado. Total a pagar: ${total}")

    except:
        return render_template("resultado.html",
                clase="mensaje-rechazado",
                mensaje="Pedido rechazado: La cantidad debe ser un número válido.")

if __name__ == "__main__":
    app.run(debug=True)