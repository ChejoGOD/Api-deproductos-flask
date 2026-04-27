# Nombre: Sergio Aspuac
# Proyecto: API de productos con Flask
# Descripción: API REST básica para gestionar productos

from flask import Flask, jsonify, request

app = Flask(__name__)

# Simulación de base de datos
productos = []
id_actual = 1


@app.route('/')
def inicio():
    return "API de Productos funcionando"


# Obtener todos los productos
@app.route('/productos', methods=['GET'])
def obtener_productos():
    return jsonify(productos)


# Agregar producto
@app.route('/productos', methods=['POST'])
def agregar_producto():
    global id_actual

    data = request.json

    producto = {
        "id": id_actual,
        "nombre": data.get("nombre"),
        "precio": data.get("precio")
    }

    productos.append(producto)
    id_actual += 1

    return jsonify(producto)


# Actualizar producto
@app.route('/productos/<int:id>', methods=['PUT'])
def actualizar_producto(id):
    data = request.json

    for producto in productos:
        if producto["id"] == id:
            producto["nombre"] = data.get("nombre", producto["nombre"])
            producto["precio"] = data.get("precio", producto["precio"])
            return jsonify(producto)

    return jsonify({"mensaje": "Producto no encontrado"}), 404


# Eliminar producto
@app.route('/productos/<int:id>', methods=['DELETE'])
def eliminar_producto(id):
    global productos

    productos = [p for p in productos if p["id"] != id]

    return jsonify({"mensaje": "Producto eliminado"})


if __name__ == '__main__':
    app.run(debug=True)