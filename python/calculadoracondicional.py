print("==================")
print("   Mi calculadora" )
print("==================")
while True:
    print("")
    print("¿que operacion deseas realizar?")
    print("1.-sumar")
    print("2.-resta")
    print("3.-multiplicar")
    print("4.-divicion")
    print("5.-potencia")
    print("6.-radicacion")
    print("7.-salir")
    print("-------------------------------")

    opcion = input("elige una opcion: ")

    if opcion =="1":
        num1 = input ("ingresa al primer numero: ")
        num1 = int (num1)
        num2 = input ("ingresa al segundo numero:")
        num2 = int (num2)
        print("el resultado de la suma es:",num1+num2 )

    elif opcion == "2":
        num1 = input("ingrese el primer numero: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero: ")
        num2 = int(num2)
        print("el resultado de la resta es :",num1-num2)
    elif opcion =="3":
        num1 = input("ingrese el primer numero: ")
        num1 = int(num1)
        num2 = input("ingrese el segundo numero: ")
        num2 = int(num2)
        print("el resultado de la multiplicacion:",num1*num2)
    elif opcion =="4":
        num1 = input("ingrese el primer numero: ")
        num1 = int(num1)
        num2 = input("ingrese el segundo numero: ")
        num2 = int(num2)
        print("el resultado de la divicion es:",num1/num2)
    elif opcion =="5":
        num1 = input("ingrese el primer numero:")
        num1 = int(num1)
        num2 = input("ingrese el segundo numero:")
        num2 = int(num2)
        print("el resultado de la potencia es",num1**num2)
    elif opcion =="6":
        num1 = input("ingrese el primer numero:")
        num1 = int(num1)
        num2 = input("ingrese el segundo numero:")
        num2 =  int(num2)
        print( "la radicacion es",num1**(1/num2))
    elif opcion =="7":
        print("gracias por usar la calculadora")
        break

print("====================")
print("==hasta pronto======")   
print("====================")

    





