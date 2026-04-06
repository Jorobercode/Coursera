# Lo primero que haremos será¡ escribir un mensaje de bienvenida al usuario
# con el nombre de la red.
print("Bienvenido a la red social de programadores")
print(" ")
print("""
              _                  __
   ____ ___  (_)  ________  ____/ /
  / __ `__ \/ /  / ___/ _ \/ __  /
 / / / / / / /  / /  /  __/ /_/ /
/_/ /_/ /_/_/  /_/   \___/\__,_/

""")
print(" ")

#nuestra segunda interacción con el usuario será pedirle su nombre de usuario
#y lo guardamos en una variable de tipo string
nombre_usuario = input("para iniciar dime como te llamas: ")
print(" ")
#ahora le damos la bienvenida al usuario con su nombre
print("hola " + nombre_usuario + " bienvenido a mi red.")
print(" ")

#como tercera interaccionse solicitará al usuario el año de nacimiento
#y lo guardamos en una variable tipo entero
año_nacimiento = int(input("para verificar tu edad, indicame en que año  naciste: "))
print(" ")
#ahora le indicaremos al usuario su edad actual, para esto restamos el año actual con el año de nacimiento
#si la edad supera los 16 años, le indicaremos que puede registrarse en la red social, de lo contrario le indicaremos que no puede registrarse
edad = 2026 - año_nacimiento
if edad >= 16:
    print("tienes " + str(edad) + " años, puedes registarte en la red social")
else:
    print("tu edad es de " + str(edad) + " años, lastimosamente no puedes realizar el registro en la red social, lo siento")

#ahora le indicaremos al usuario que puede crear su perfil, para esto le solicitaremos su nombre completo,
#su correo electrónico y una breve descripción de si mismo, y lo guardamos en variables de tipo string. 
print(" ")
print("Ahora que puedes crear tu perfil, necesitaremos un poco de informacion sobre ti.")
nombre_completo = input("Ahora indicanos tu nombre completo: ")
correo_electronico = input("Ahora indicanos tu correo electronico:")
descripcion = input("ahora indicanos una breve descripcion de ti mismo:  ")

#finalmente le indicaremos al usuario que su perfil ha sido creado exitosamente y 
# le mostraremos su información de perfil
print(" ")
print("muy bien " + nombre_usuario + " tu perfil ha sido creado existosamente, esta es tu informacion de perfil: ")
print("----------------------------------------------------------------")
print("nombre completo: " + nombre_completo)
print("correo electronico: " + correo_electronico)
print("descripcion: "+ descripcion)
print("----------------------------------------------------------------")
print("gracias por registrarte en nuestra red social, sabemos que vas a disfutar mucho de esta experiencia")




