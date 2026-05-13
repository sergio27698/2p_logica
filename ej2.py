edad=int(input("Ingrese su edad:"))
if edad>=18:
    print("Acceso concedidio del sistema")
elif edad < 0:
    print("Edad no valida")    
else:
    print("Acceso denegado.Eres menor de edad")