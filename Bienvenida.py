def pedir_monto(concepto: str) -> float:
    while True:
        entrada = input(f"Monto de '{concepto}': ").strip().replace(",", ".")
        try:
            monto = float(entrada)
            if monto < 0:
                print("El monto no puede ser negativo. Intenta de nuevo.")
                continue
            return monto
        except ValueError:
            print("Ingresa un número válido (ejemplo: 150.50).")


def mostrar_resumen(gastos: list[dict]) -> None:
    if not gastos:
        print("\nNo se registraron gastos.")
        return

    total = sum(item["monto"] for item in gastos)
    print("\n--- Resumen de gastos ---")
    for i, item in enumerate(gastos, start=1):
        print(f"{i}. {item['concepto']}: ${item['monto']:.2f}")
    print(f"Total: ${total:.2f}")


def main() -> None:
    gastos = []
    print("Registro de gastos (escribe 'fin' en el concepto para terminar)\n")

    while True:
        concepto = input("Concepto del gasto: ").strip()
        if concepto.lower() == "fin":
            break
        if not concepto:
            print("El concepto no puede estar vacío.")
            continue

        monto = pedir_monto(concepto)
        gastos.append({"concepto": concepto, "monto": monto})
        print("Gasto agregado.\n")

    mostrar_resumen(gastos)


if __name__ == "__main__":
    main()
