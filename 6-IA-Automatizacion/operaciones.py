import argparse

def mostrar_suma(a: float, b: float) -> None:
    """Calcula e imprime la suma de dos números."""
    resultado = a + b
    print(f"La suma de {a} + {b} es: {resultado}")

def tabla_multiplicar(numero: int, limite: int = 5) -> None:
    """Imprime la tabla de multiplicar hasta un límite dado."""
    print(f"--- Tabla del {numero} ---")
    for i in range(1, limite + 1):
        print(f"{numero} x {i} = {numero * i}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Script de operaciones matemáticas")
    parser.add_argument("--numero", type=int, default=4, help="Número para la tabla de multiplicar")
    parser.add_argument("--limite", type=int, default=5, help="Límite de la tabla de multiplicar")
    parser.add_argument("--a", type=float, default=7, help="Primer número para la suma")
    parser.add_argument("--b", type=float, default=3, help="Segundo número para la suma")
    parser.add_argument("--interactivo", action="store_true", help="Modo interactivo con input de ID")

    args = parser.parse_args()

    mostrar_suma(args.a, args.b)

    if args.interactivo:
        id = input("Ingresa tu ID: ")
        print(f"Tu ID es: {id}")
        print()

    tabla_multiplicar(args.numero, args.limite)
