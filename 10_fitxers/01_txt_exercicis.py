###
# EXERCICIS - Fitxers TXT
# Treballa amb rutes rebudes per paràmetre i encoding="utf-8".
# Fes les proves dins de TemporaryDirectory per conservar les dades existents.
###

from pathlib import Path
from tempfile import TemporaryDirectory

# Exercici 1 - Bàsic - Desar un missatge
# Implementa desar_missatge(ruta, missatge) i llegir_missatge(ruta).
# Escriu tot el missatge amb mode w i recupera'l amb read().
# Entrada de prova, "Sensor de tensió actiu\n".
# llegir_missatge ha de retornar el mateix text amb el salt final.
# Cas límit, el missatge "" es recupera com "".
missatge_inicial = "Sensor de tensió actiu\n"

def desar_missatge(ruta, missatge):
        with open(ruta, "w", encoding="utf-8") as fitxer:
            fitxer.write(f"{missatge}")
    
def llegir_missatge(ruta):
    with open(ruta, "r", encoding="utf-8") as fitxer:
        text = fitxer.read()
    return text

# with TemporaryDirectory() as carpeta:
#     ruta = Path(carpeta) / "estat.txt"

#     desar_missatge(ruta, missatge_inicial)
#     llegir_missatge(ruta)

# Exercici 2 - Bàsic - Comptar lectures
# Implementa comptar_lectures(ruta). Compta les línies que no queden buides
# després d'aplicar strip(), sense convertir-les a nombres.
# Contingut inicial, "20.0\n\n21.5\n   \n". Resultat esperat, 2.
# Un fitxer buit ha de donar 0. Si falta, propaga FileNotFoundError.
contingut_registre = "20.0\n\n21.5\n   \n"

def comptar_lectures(ruta):
    comptador = 0
    with open(ruta, "r", encoding="utf-8") as fitxer:
        for linia in fitxer:
            if linia.strip():
                comptador += 1
    return comptador

# with TemporaryDirectory() as carpeta:
#     ruta = Path(carpeta) / "contingut_registre.txt"
#     desar_missatge(ruta, contingut_registre)
#     print(comptar_lectures(ruta))

# Exercici 3 - Intermedi - Recuperar valors vàlids
# Implementa llegir_valides(ruta). Converteix cada línia no buida amb float.
# Si una línia genera ValueError, ignora-la i continua amb la següent.
# El contracte d'aquest exercici només inclou decimals finits o text invàlid.
# Entrada, "20.0\nerror\n\n22.0\n". Sortida, [20.0, 22.0].
# Cas límit, totes les línies invàlides o buides han de retornar [].
contingut_amb_error = "20.0\nerror\n\n22.0\n"

def llegir_valides(ruta):
     with open(ruta, "r", encoding="utf-8") as fitxer:
             valides = []
             for linia in fitxer:
                  if linia.strip():
                    try:
                         valides.append(float(linia.strip()))
                    except ValueError:
                         pass
     return valides
                         
with TemporaryDirectory() as carpeta:
    ruta = Path(carpeta) / "contingut_amb_error.txt"
    desar_missatge(ruta, contingut_amb_error)
    print(llegir_valides(ruta))

# Exercici 4 - Repte opcional - Registre acumulatiu
# Implementa afegir_esdeveniment(ruta, missatge) amb mode a.
# Cada crida afegeix el missatge i un salt de línia.
# Precondició, el missatge rebut no conté salts de línia.
# Amb un fitxer inicialment absent i les crides amb "Inici" i "Aturada",
# la lectura completa ha de donar "Inici\nAturada\n".
# Repetir "Inici" ha d'afegir una tercera línia, conservant les dues anteriors.
esdeveniments = ["Inici", "Aturada"]
