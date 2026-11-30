from Scanner import Scanner
from error_handler import ErrorHandler
from error_reporter import ErrorReporter

def main():
    pseudocode = """
avanzar 100
girar 90
si verdadero entonces
    rotulo "Hola Mundo"
fin_si
"""

    # Instanciar el manejador de errores
    error_handler = ErrorHandler()

    # Inyectar el manejador de errores al Scanner
    scanner = Scanner(pseudocode, error_handler)
    tokens = scanner.scan_tokens()

    # Mostrar tokens
    for token in tokens:
        print(token)

    # Mostrar reporte de errores y advertencias
    ErrorReporter.print_errors(
        error_handler.errores,
        error_handler.warnings,
        source_code=pseudocode
    )

    # Validar el resultado del analisis lexico
    if error_handler.has_errores:
        print("\nAnálisis léxico detenido debido a errores.")
        return 1

    print("\nAnálisis léxico completado sin errores.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())