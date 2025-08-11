def sumar(x, y):
    return x + y

def restar(x, y):
    return x - y

def multiplicar(x, y):
    return x * y

def dividir(x, y):
    try:
        return x / y
    except ZeroDivisionError:
        print("❌ Error: No se puede dividir entre cero.")
        return None

def calculadora():
    while True:
        print("\n📌 Calculadora en Python")
        print("1. Sumar")
        print("2. Restar")
        print("3. Multiplicar")
        print("4. Dividir")
        print("5. Salir")

        opcion = input("Elige una opción (1/2/3/4/5): ")

        if opcion == '5':
            print("👋 Saliendo de la calculadora...")
            break

        if opcion in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Ingresa el primer número: "))
                num2 = float(input("Ingresa el segundo número: "))
            except ValueError:
                print("⚠ Error: Ingresa valores numéricos válidos.")
                continue

            if opcion == '1':
                print("✅ Resultado:", sumar(num1, num2))
            elif opcion == '2':
                print("✅ Resultado:", restar(num1, num2))
            elif opcion == '3':
                print("✅ Resultado:", multiplicar(num1, num2))
            elif opcion == '4':
                resultado = dividir(num1, num2)
                if resultado is not None:
                    print("✅ Resultado:", resultado)
        else:
            print("⚠ Opción no válida, intenta de nuevo.")