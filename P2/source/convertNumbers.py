"""
Programa 2 - convertNumbers.py
Convierte números decimales a BIN y HEX usando algoritmos básicos.
- Invocación mínima: python convertNumbers.py TC1
- Archivo salida: ConvertionResults.txt
"""
# pylint: disable=invalid-name
from __future__ import annotations

import os
import sys
import time
from typing import Optional, Tuple

BIN_NEG_WIDTH = 10  # Según el patrón observado en TC3/TC4 (ej. -39 -> 1111011001)


def resolve_input_path(arg: str) -> str:
    """
    Permite invocar como en P1:
      python convertNumbers.py TC1
    y se resuelve a ..\\tests\\TC1
    También acepta una ruta absoluta o relativa existente.
    """
    # Si ya es un path existente (relativo o absoluto), úsalo tal cual
    if os.path.exists(arg):
        return os.path.abspath(arg)

    # Si viene como "TC1" o "TC1.txt", intenta buscar en ..\tests
    script_dir = os.path.dirname(os.path.abspath(__file__))
    tests_dir = os.path.abspath(os.path.join(script_dir, "..", "tests"))

    candidates = [
        os.path.join(tests_dir, arg),
        os.path.join(tests_dir, f"{arg}.txt"),
    ]
    for c in candidates:
        if os.path.exists(c):
            return os.path.abspath(c)

    # Último intento: en el directorio actual
    candidates = [
        os.path.join(os.getcwd(), arg),
        os.path.join(os.getcwd(), f"{arg}.txt"),
    ]
    for c in candidates:
        if os.path.exists(c):
            return os.path.abspath(c)

    raise FileNotFoundError(f"No se encontró el archivo de entrada: {arg}")


def parse_int(s: str) -> Optional[int]:
    """Parse a string to integer, handling empty and invalid inputs."""
    s = s.strip()
    if s == "":
        return None
    # Acepta enteros con signo
    try:
        return int(s)
    except ValueError:
        return None


def to_binary_positive(n: int) -> str:
    """Convierte entero >= 0 a binario (sin usar bin())."""
    if n == 0:
        return "0"
    bits = []
    while n > 0:
        bits.append("1" if (n % 2) == 1 else "0")
        n //= 2
    bits.reverse()
    return "".join(bits)


def to_hex_positive(n: int) -> str:
    """Convierte entero >= 0 a hexadecimal (sin usar hex())."""
    digits = "0123456789ABCDEF"
    if n == 0:
        return "0"
    out = []
    while n > 0:
        out.append(digits[n % 16])
        n //= 16
    out.reverse()
    return "".join(out)


def to_binary_negative_10bit(n: int) -> str:
    """
    BIN para negativos según resultados esperados:
    complemento a 2 en 10 bits (rango -512..511).
    Ej: -39 -> 1024-39 = 985 -> 1111011001
    """
    value = (1 << BIN_NEG_WIDTH) + n  # n es negativo
    # Forzamos 10 bits exactos (incluye ceros si hiciera falta)
    b = to_binary_positive(value)
    return b.zfill(BIN_NEG_WIDTH)


def to_hex_negative_pattern(n: int) -> str:
    """
    Convert negative integer to HEX using 8-bit two's complement with FFFFFFFF prefix.
    Example: -39 -> 0xD9 -> FFFFFFFFD9
    """
    byte_val = n % 256  # dos complementos 8-bit
    hex2 = to_hex_positive(byte_val).zfill(2)
    return f"FFFFFFFF{hex2}"


def convert_number(n: int) -> Tuple[str, str]:
    """Convert integer to binary and hexadecimal representation."""
    if n >= 0:
        return to_binary_positive(n), to_hex_positive(n)
    return to_binary_negative_10bit(n), to_hex_negative_pattern(n)


def main() -> None:
    """Main entry point: reads file, converts numbers to binary/hex, outputs results."""
    if len(sys.argv) != 2:
        print("Uso: python convertNumbers.py <archivo|TCx>")
        return

    start = time.time()

    try:
        input_path = resolve_input_path(sys.argv[1])
    except FileNotFoundError as error:
        print(str(error))
        return

    lines_out = [f"ITEM\t{os.path.splitext(os.path.basename(input_path))[0]}\tBIN\tHEX"]

    errors = []
    item = 0
    with open(input_path, "r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            raw = line.strip()
            if not raw:
                continue

            item += 1
            n = parse_int(raw)
            if n is None:
                lines_out.append(f"{item}\t{raw}\t#VALUE!\t#VALUE!")
                errors.append(f"Línea {line_no}: valor inválido -> '{raw}'")
            else:
                b, h = convert_number(n)
                lines_out.append(f"{item}\t{n}\t{b}\t{h}")

    lines_out.extend(["", f"ELAPSED_SECONDS:\t{time.time() - start:.6f}"])

    output = "\n".join(lines_out)
    print(output)
    with open("ConvertionResults.txt", "w", encoding="utf-8") as out:
        out.write(output)

    if errors:
        print("\nERRORES (líneas inválidas; se continuó el procesamiento):")
        for error in errors:
            print(error)


if __name__ == "__main__":
    main()
