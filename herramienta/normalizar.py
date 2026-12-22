"""MatIA · Funciones para depurar texto y códigos. Retos 2 y 4."""

TILDES = {"Á": "A", "É": "E", "Í": "I", "Ó": "O", "Ú": "U", "Ü": "U"}


def normalizar_codigo(texto):
    """' bn022r ' -> 'BN022R' ; '8393184.0' -> '8393184' ; '' -> ''."""
    res = str(texto).strip().upper()
    # si viene de excel con .0 al final y el resto son numeros lo quitamos
    if res.endswith(".0") and res[:-2].isdigit():
        res = res[:-2]
    return res


def normalizar_texto(texto):
    """' Mosquito  curvo ' -> 'MOSQUITO CURVO': mayúsculas, sin tildes, sin espacios sobrantes."""
    limpio = str(texto).strip().upper()
    sin_tildes = ""
    for letra in limpio:
        if letra in TILDES:
            sin_tildes += TILDES[letra]
        else:
            sin_tildes += letra
    while "  " in sin_tildes:
        sin_tildes = sin_tildes.replace("  ", " ")
    return sin_tildes


def es_codigo_fabricante(codigo):
    """True si el código (ya normalizado) tiene la forma habitual: 2 letras, 3 cifras, 1 letra y
    quizá 1 cifra al final. 'BN022R' -> True ; '8393184' -> False ; 'CONMED' -> False."""
    if len(codigo) != 6 and len(codigo) != 7:
        return False
    if not codigo[0:2].isalpha():
        return False
    if not codigo[2:5].isdigit():
        return False
    if not codigo[5].isalpha():
        return False
    if len(codigo) == 7 and not codigo[6].isdigit():
        return False
    return True


def codigo_de_nombre(nombre):
    """'0b181205-NB114R_18_JPG.rf.XYZ' -> 'NB114R'. Formato: hash-CODIGO_indice_...  ('' si no encaja)."""
    texto = str(nombre)
    if "-" not in texto:
        return ""
    despues_guion = texto.split("-", 1)[1]
    if "_" not in despues_guion:
        return ""
    codigo = despues_guion.split("_", 1)[0]
    return normalizar_codigo(codigo)


def pruebas_reto2():
    assert normalizar_codigo(" bn022r ") == "BN022R"
    assert normalizar_codigo("8393184.0") == "8393184"
    assert normalizar_codigo("") == ""
    assert normalizar_texto(" Mosquito  curvo ") == "MOSQUITO CURVO"
    assert normalizar_texto("Disección") == "DISECCION"
    assert normalizar_texto("") == ""
    assert es_codigo_fabricante("BN022R") and es_codigo_fabricante("EA831R5")
    assert not es_codigo_fabricante("8393184") and not es_codigo_fabricante("CONMED") and not es_codigo_fabricante("")


def pruebas_reto4():
    assert codigo_de_nombre("0b181205-NB114R_18_JPG.rf.XYZ") == "NB114R"
    assert codigo_de_nombre("CAJA_cirugiaGeneralA_s3_01") == ""
    assert codigo_de_nombre("abc-SINGUIONBAJO") == ""
