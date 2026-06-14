def obtener_recomendacion(categoria):
    recomendaciones = {
        "construccion": "Puedes investigar sobre BIM, AutoCAD o planificación de obras.",
        "tecnologia": "Puedes aprender sobre inteligencia artificial, programación o ciberseguridad.",
        "educacion": "Puedes usar plataformas como Google Classroom, Moodle o recursos digitales.",
        "salud": "Puedes revisar información sobre hábitos saludables y prevención.",
        "medio ambiente": "Puedes investigar sobre reciclaje, energías renovables o eficiencia energética."
    }

    categoria = categoria.lower()

    if categoria in recomendaciones:
        return recomendaciones[categoria]
    else:
        return "No hay una recomendación disponible para esa categoría."


print("Sistema de recomendación simple")
categoria_usuario = input("Ingrese una categoría: ")
resultado = obtener_recomendacion(categoria_usuario)
print("Recomendación:", resultado)
