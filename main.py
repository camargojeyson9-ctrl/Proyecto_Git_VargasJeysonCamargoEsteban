# creo las opciones de interaccion del usuario con una funcion

def mostrar_menu():
    print("=" * 42)
    print("  MIBOLSILLO - CONTROL DE GASTOS ")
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

def listar_gastos(gastos):
    if len(gastos) == 0:
        print("No hay gastos registrados.\n")
        return

    print("\n--- LISTA DE GASTOS ---")
    numero = 1
    for gasto in gastos:
        valor_texto = f"{float(gasto['valor']):,.0f}".replace(",", ".")
        print(f"{numero}. {gasto['descripcion']} | {gasto['categoria']} | ${valor_texto}")
        numero = numero + 1
    print()

def ver_total(gastos):
    total = 0
    for gasto in gastos:
        total = total + float(gasto["valor"])

    total_texto = f"{total:,.0f}".replace(",", ".")
    print(f"\nGastos registrados: {len(gastos)}")
    print(f"Total gastado: ${total_texto}\n")

def main():
    gastos = []
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ").strip()
        if opcion == "1":
            registrar_gasto(gastos)

        elif opcion == "2":
            listar_gastos(gastos)

        elif opcion == "3":
            ver_total(gastos)

        elif opcion == "4":
            print("Saliendo de MiBolsillo. ¡Hasta pronto!\n")
            break

        else:
            print("Opcion no valida. Intente de nuevo\n")

if __name__ == "__main__":
    main()
