print ("***How to make a sandwich?***")

print ("The ingredientes: cheese, ham, tomatoes, butter, bread, lettuce.")

def make_sandwich(): 
    "Devuelve pasos para preparar un sandwich"
    pasos = ["Toma 2 rebanadas de pan y úntales mantequilla.",
        "Coloca 2 rebanadas de jamón y 1 rebanada de queso.",
        "Calienta el sándwich en una sartén.",
        "Agrega la lechuga al final."]
    return pasos

for i, Pasos in enumerate(make_sandwich(), start=0):
    print(f"{i}. {Pasos}")

#Exercise N.o 2

#Create a class car

class car:
    def __init__(self,color): 
        self.color= color

my_car= car('rojo')
print("mi carro es color",my_car.color)

my_car2= car('verde')
print("mi carro es color",my_car2.color)

#Ecerise N.o 4
#Create a book class

class Book:
    def __init__(self,atributes,title,author):
        self.atributes = atributes
        self.title = title
        self.author = author

mi_libro= Book ("Es muy bueno","Alicia en el pais de las maravillas","Lewis Carroll")

print("Este libro",mi_libro.atributes)
print("El titulo del libro es",mi_libro.title)
print("El autor es",mi_libro.author)


#Ejercicio #3 para como lavarse los dientes

#Inicio:

#Lo que necesitas
#si falta cepillo pasta o agua devolver un error y temrminar.

#Cepillo de dientes
#Pasta dental
#Agua

#proceso:


#Poner pasta en el cepillo.
#Cepillar superficies externas de los dientes.
#Cepillar superficies internas.
#Cepillar superficies de masticar (muelas).
#Cepillar lengua y paladar.
#Enjuagarse con agua.
#Lavar y guardar el cepillo.

#fin:
#generar un print donde te diga todo los beneficios que obtuviste:
#Dientes limpios
#Boca fresca
#Eliminación de bacterias y residuos
#Mejor aliento