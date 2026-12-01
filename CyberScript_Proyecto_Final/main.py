import sys
from pathlib import Path
from Scanner import Scanner
from error_handler import ErrorHandler, CompilerFatalException
from error_reporter import ErrorReporter


def main():
    if len(sys.argv) > 1:
        ruta = Path(sys.argv[1])
    else:
        ruta = Path(__file__).resolve().parent / "programa.cyber"

    try:
        code = ruta.read_text(encoding="utf-8")
    except OSError as error:
        print(f"No se pudo leer el archivo: {error}")
        return

    print(f"Archivo analizado: {ruta.name}")

    print("--- INICIANDO ANÁLISIS LÉXICO (CYBERSCRIPT) ---")
    # 1. Instanciar el manejador de errores
    error_handler = ErrorHandler()

    # 2. Instanciar el Scanner inyectando el error_handler
    scanner = Scanner(code, error_handler)

    # 3. Escanear tokens controlando posibles errores fatales
    tokens = []
    try:
        tokens = scanner.scan_tokens()
    except CompilerFatalException as fatal_err:
        print(f"\n[ABORTADO] Se detectó un error fatal: {fatal_err}")

    # 4. Mostrar tokens reconocidos con su clasificación auxiliar
    print("\n=== TOKENS GENERADOS ===")
    for indice, token in enumerate(tokens, start=1):
        etiquetas = []
        if token.is_data_type():
            etiquetas.append("TIPO_DATO")
        if token.is_pos_command():
            etiquetas.append("COMANDO_POS")
        if token.is_arithmetic_operator():
            etiquetas.append("OP_ARITMETICO")
        if token.is_comparison_operator():
            etiquetas.append("OP_COMPARACION")
        if token.is_logical_operator():
            etiquetas.append("OP_LOGICO")
        if token.is_grouping():
            etiquetas.append("AGRUPACION")
        if token.is_delimiter():
            etiquetas.append("DELIMITADOR")
        if token.is_closing_keyword():
            etiquetas.append("CIERRE_BLOQUE")

        extra = f" -> [{', '.join(etiquetas)}]" if etiquetas else ""
        print(f"{indice}: {token}{extra}")

    # 5. Imprimir errores y advertencias formateados con contexto de código
    ErrorReporter.print_errors(
        error_handler.errores,
        error_handler.warnings,
        show_warnings=True,
        source_code=code,
    )

    # 6. Resumen de estado y control de ejecución posterior
    if error_handler.has_errores:
        print("\n⚠️ El análisis léxico encontró errores. La ejecución posterior se ha detenido.")
        return

    print("\n✅ Análisis léxico completado sin errores. Continuando hacia análisis sintáctico...")


if __name__ == "__main__":
    main()