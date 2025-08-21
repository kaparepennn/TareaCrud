#Importar la clase Flask y los módulos para mejorar las peticione y respuestas
from flask import Flask, request, jsonify

#Creamos la instancia de la aplicación Flask
app = Flask(__name__)

#Creación de un diccionario para almacenar Libros
#Se usará un Id para facilitar las busquedas, actualizar y eliminar

libros = {
    1: {"Titulo": "Satanas", "Autor": "Mario Mendoza"},
    2: {"Titulo": "San suerte", "Autor": "Jorge Franco"},
    3: {"Titulo": "Relato de un asesino", "Autor": "Mario Mendoza"}
}

siguiente_id = 4 #Definimos esta variable para el próximo ID disponible que utilizaremos más adelante en el método POST

#Empezamos a ejecutar las operaciones del CRUD y los métodos

#READ (R): Leer todos los libros
#Método: GET Obtener (solicita datos al servidor ) 

@app.route("/libros", methods=["GET"])
def obtener_libros():

    return jsonify({"libros": list(libros.values())}) #JsoniFy convierte el diccionari de libros en una respuesta JSON

@app.route("/libros/<int:id>", methods=["GET"]) #Variable dinámica que indica que la parte <...> es una variable
def obtener_libro_por_ID(id):

    libro = libros.get(id) #Variabe para buscar en el diccionario por ID
    if libro:
        return jsonify({"libro": libro})
    else:
        return jsonify(["Error: Libro no encontrado"])

#CREATE (C): Crear un nuevo libro
#Método: POST

@app.route("/libros", methods=["GET"])
def crear_libro():
    global siguiente_id #Usamos esta palabra para modificar la variable global
    
    datos_libro = request.json #request.json contiene los datos enviados en la petición de la operación post
    if not datos_libro or "Titulo" not in datos_libro or "Autor" not in datos_libro:
        #Si faltan datos, devuelve un error (Petición incorrecta)
        return jsonify ({"Error: Faltan datos detítulo o autos"})
    
    libros[siguiente_id] = datos_libro
    siguiente_id += 1

    return jsonify({"mensaje": "Libro creado", "libro": datos_libro}),
#Esto retorna el libro creado con un mensaje de estado (creado)

#Update (U): Actualizar un libro
#Método: PUT

@app.route("/libro/<int:id>", methods=["PUT"])
def actualizar_libro(id):
    if id not in libros:
        return jsonify({"Error: Librom no encontrado"})
    
    datos_actualizados = request.json #Obtenemos los datos del cuerpo de la petición

    if not datos_actualizados:
        return jsonify({"Error: No se proporcionaron datos para actualizar"})
    
    #Actualizar el título y el autor si estan presentes en los datos enviados
    if "Titulo" in datos_actualizados:
        libros[id]["Titulo"] = datos_actualizados["Titulo"]
    if "Autor" in datos_actualizados:
        libros[id]["Autor"] = datos_actualizados["Autor"]

        return jsonify({"mensaje": "Libro actualizado", "libro": libros[id]})
    
#Delete (D): Borrar un libro
#Método: DELETE

@app.route("/libros/<int:id>", methods=["DELETE"])
def eliminar_libro(id): #Eliminar un libro de la colección por su ID

    if id not in libros:
        return jsonify({"Error: Libro no existente"}) #Primero validamos si el libro existe
    
    libro_eliminado = libros.pop(id) #Usamos el método POP para eliminar el libro del diccionario por su ID
    return jsonify({"mensaje": "Libro eliminado", "Libro_eliminado": libro_eliminado}) 


if __name__ == "__main__":
    app.run(debug=True) #Iniciamos el servidor de Flask