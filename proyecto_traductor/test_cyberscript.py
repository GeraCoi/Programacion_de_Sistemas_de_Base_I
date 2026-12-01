from Scanner import Scanner
from error_handler import ErrorHandler, CompilerFatalException
from error_reporter import ErrorReporter


def ejecutar_prueba(nombre_prueba: str, codigo_fuente: str):
    print("=" * 65)
    print(f"PRUEBA: {nombre_prueba}")
    print("=" * 65)

    # 1. Instanciar el manejador de errores y el Scanner
    error_handler = ErrorHandler()
    scanner = Scanner(codigo_fuente, error_handler)

    # 2. Escanear tokens
    tokens = []
    try:
        tokens = scanner.scan_tokens()
    except CompilerFatalException as fatal_err:
        print(f"\n[ABORTADO] Error fatal detectado: {fatal_err}")

    # 3. Mostrar tokens reconocidos y su clasificación auxiliar
    print("\n--- TOKENS GENERADOS ---")
    for token in tokens:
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
        print(f"{token}{extra}")

    # 4. Reportar errores y advertencias con contexto visual
    ErrorReporter.print_errors(
        error_handler.errores,
        error_handler.warnings,
        show_warnings=True,
        source_code=codigo_fuente,
    )

    # 5. Validar estado final
    if error_handler.has_errores:
        print("\n⚠️ Resultado: El análisis léxico encontró errores. La ejecución posterior se ha detenido.\n")
    else:
        print("\n✅ Resultado: Análisis léxico completado sin errores. Listo para fase sintáctica.\n")


def main():
    # =========================================================================
    # CASO 1: CÓDIGO VÁLIDO EN CYBERSCRIPT (SIN ERRORES)
    # =========================================================================
    codigo_sin_errores = """// Ticket de cobro válido - CyberScript
\tentero cant_impresiones_bn = 2;
\tentero cant_impresiones_color = 2;
\tentero cant_escaneos = 1;
\tflotante precio_bn = 1.50;
\tflotante precio_color = 5.00;
\tflotante precio_escaneo = 3.00;
\tflotante total = 0.0;
\tbooleano es_estudiante = verdadero;
\tbooleano tiene_membresia = falso;

\tmientras (cant_impresiones_bn > 0) hacer
\t\ttotal = total + precio_bn;
\t\tcant_impresiones_bn = cant_impresiones_bn - 1;
\tfin_mientras;

\ttotal = total + (cant_impresiones_color * precio_color) + (cant_escaneos * precio_escaneo);

\tsi ((es_estudiante == verdadero o tiene_membresia == verdadero) y !falso) entonces
\t\ttotal = total - (total * 0.15);
\t\tdescuento(15);
\tfin_si;

\timprimir("Total a cobrar: ");
\tcobrar(total);
"""

    # =========================================================================
    # CASO 2: CÓDIGO CON ANOMALÍAS LÉXICAS EN CYBERSCRIPT (CON ERRORES Y WARNING)
    # =========================================================================
    codigo_con_errores = """// Prueba de errores léxicos - CyberScript
\tentero copias = 4;
\tentero 123abc = 10;
\tflotante precio_unitario = 2.50.99;
\tflotante subtotal = copias @ 2.50;
\tcadena cliente = "Cliente\\zVIP";
\timprimir("Ticket de venta sin cerrar
"""

    ejecutar_prueba("1. PROGRAMA VÁLIDO (SIN ERRORES)", codigo_sin_errores)
    ejecutar_prueba("2. PROGRAMA CON ANOMALÍAS (CON ERRORES Y ADVERTENCIA)", codigo_con_errores)


if __name__ == "__main__":
    main()