#main.py
from TokenType import TokenType
from Token import Token
from Scanner import Scanner

def main():
    #Declaracion de tokens que emulan la lectura del compilador 
    secuencia_tokens = [
        Token(TokenType.SENTENCIA,"avanzar", linea = 1, columna = 1, posicion = 0),
        Token(TokenType.NUMERO, 100, linea = 1, columna = 9, posicion = 8),
        Token(TokenType.NUEVA_LINEA, "\n", linea =1, columna =12, posicion =11),
        Token(TokenType.SI, "si", linea = 2, columna =1, posicion =12),
        Token(TokenType.BOOLEANO, True, linea = 2, columna =4, posicion =15),
        Token(TokenType.ENTONCES, "entonces", linea = 2, columna = 14, posicion =25),
        Token(TokenType.NUEVA_LINEA, "\n", linea = 2, columna = 22, posicion =33),
        Token(TokenType.SENTENCIA, "rotulo", linea = 3, columna = 5, posicion =38),
        Token(TokenType.CADENA, "Hola Mundo", linea = 3, columna = 12, posicion =45),
        Token(TokenType.NUEVA_LINEA, "\n", linea = 3, columna = 24, posicion =57),
        Token(TokenType.FIN_SI, "fin si", linea = 4, columna = 1, posicion =58),
        Token(TokenType.EOF, "", linea = 4, columna = 7, posicion =64),
    ]

    print("=== FLUJO DE TOKENS DEL SCANNER (SIMULADO) ===")
    for token in secuencia_tokens:
        print(token)
        print(token.is_numeric())
        print(token.is_keyword())

    print("\nHITO 1: Estructuras lexicas validadas con exito.")

    # Pruebas de validadores lexicos
    pseudocode = """
+ - * / %
== != < > <= >=
y o !
( ) { } [ ]
, . ; :
fin_si
fin_mientras
fin_para
fin_repetir
"""

    scanner = Scanner(pseudocode)
    tokens = scanner.scan_tokens()

    print("\n=== PRUEBAS DE VALIDADORES LEXICOS ===")

    for token in tokens:
        print(token)

        if token.is_arithmetic_operator():
            print("Operador aritmetico")

        if token.is_comparasion_operador():
            print("Operador de comparacion")

        if token.is_logical_operator():
            print("Operador logico")

        if token.is_delimiter():
            print("Simbolo delimitador")

        if token.is_grouping():
            print("Simbolo de agrupacion")

        if token.is_end_if():
            print("Cierre de SI")

        if token.is_end_while():
            print("Cierre de MIENTRAS")

        if token.is_end_for():
            print("Cierre de PARA")

        if token.is_end_repeat():
            print("Cierre de REPETIR")

    print("\nHITO 2: Pruebas de validadores lexicos finalizadas.")

if __name__ == "__main__":
    main()