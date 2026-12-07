# creo las opciones de interaccion del usuario con una funcion

def mostrar_menu():
    print("=" * 42)
    print("  MIBOLSILLO - FINANZAS PERSONALES ")
    print("=" *42)
    print("1. Registrar gasto")
    print("2. Listar gastos")
    print("3. Ver total gastado")
    print("4. Salir")
    print("=" * 42)

def registrar_gasto(gastos):
    descripcion = input("Descripción: ").strip()
    categoria = input("Categoría: ").strip()

    while True:
        entrada_valor = input("Valor: ").strip().replace(",", ".")
        try:
            valor = float(entrada_valor)
        except ValueError:
            print("Valor no válido. Ingrese un número (no letras ni símbolos).")
            continue

        if valor <= 0:
            print("El valor debe ser mayor que cero (no se permiten ceros ni negativos).")
            continue

        break

    gasto = {
        "descripcion": descripcion,
        "categoria": categoria,
        "valor": valor,
    }
    gastos.append(gasto)
    print(f'Gasto "{descripcion}" registrado correctamente.')

def main():
    gastos = []
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ").strip()
        if opcion == "1":
            registrar_gasto(gastos)

        elif opcion == "2":
            print("Opcion 'Listar gastos' en desarrollo\n")

        elif opcion == "3":
            print("Opcion 'Ver total gastado' en desarrollo\n")

        elif opcion == "4":
            print("Saliendo de MiBolsillo. ¡Hasta pronto!\n")
            break

        else:
            print("Opcion no valida. Intente de nuevo\n")

if __name__ == "__main__":
    main()
