from enum import Enum, auto


class TokenType(Enum):
    # Tipos de datos (declaraciones de CyberScript)
    TIPO_ENTERO = auto()
    TIPO_FLOTANTE = auto()
    TIPO_BOOLEANO = auto()
    TIPO_CADENA = auto()

    # Instrucciones / Comandos del punto de venta
    IMPRIMIR = auto()
    VENDER = auto()
    COBRAR = auto()
    DESCUENTO = auto()

    # Literales primitivos
    NUMERO_ENTERO = auto()
    NUMERO_FLOTANTE = auto()
    CADENA = auto()
    BOOLEANO = auto()

    # Delimitadores
    COMA = auto()
    DOS_PUNTOS = auto()
    PUNTO = auto()
    PUNTO_COMA = auto()

    # Operadores aritméticos
    SUMA = auto()
    RESTA = auto()
    MULTIPLICACION = auto()
    DIVISION = auto()
    MODULO = auto()
    ASIGNACION = auto()

    # Operadores de comparación
    IGUAL = auto()
    DIFERENTE = auto()
    MENOR = auto()
    MAYOR = auto()
    MENOR_IGUAL = auto()
    MAYOR_IGUAL = auto()

    # Operadores lógicos
    AND = auto()
    OR = auto()
    NOT = auto()

    # Estructuras de control (apertura y cierre)
    SI = auto()
    ENTONCES = auto()
    SINO = auto()
    FIN_SI = auto()
    MIENTRAS = auto()
    HACER = auto()
    FIN_MIENTRAS = auto()
    PARA = auto()
    FIN_PARA = auto()
    REPETIR = auto()
    FIN_REPETIR = auto()

    # Símbolos de agrupación
    LLAVE_IZQ = auto()
    LLAVE_DER = auto()
    CORCHETE_IZQ = auto()
    CORCHETE_DER = auto()
    PAREN_IZQ = auto()
    PAREN_DER = auto()

    # Identificadores y funciones
    ID = auto()
    FUNCION = auto()

    # Especiales
    COMENTARIO = auto()
    NUEVA_LINEA = auto()
    EOF = auto()