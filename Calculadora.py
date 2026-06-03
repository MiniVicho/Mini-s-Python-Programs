# Input Deriva

Eleccion = input("Que deseas realizar?, presiona 1 para suma, presiona 2, para resta, presiona 3 para multiplicacion, presiona 4 para division: ")

# Suma (1)

if Eleccion == "1": 
  sumaX = int(input("Cual es X? "))
  sumaY = int(input("Cual es Y? "))
  print("Tu resultado es:", sumaX + sumaY)
  
# Resta (2)
  
elif Eleccion == "2":
  restaX = int(input("Cual es X? "))
  restaY = int(input("Cual es y? "))
  print("Tu resultado es:", restaX - restaY)
  
# Multiplicacion (3)
  
elif Eleccion == "3":
  multiX = int(input("Cual es X? "))
  multiY = int(input("Cual es Y? "))
  print("Tu resultado es:", multiX * multiY)
  
# Division (4)

elif Eleccion == "4":
  divX = int(input("Cual es X? "))
  divY = int(input("Cual es Y? "))
  print("Tu resultado es:", divX / divY)
  
# Mensaje de error (<4)

else: print("Error, eleccion no valida")

 


