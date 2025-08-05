#importiamo la libreria che ci servira' per avere il pi greco
import math

#definiamo la scelta dell'utente in modo tale che venga utilizzata una lista ed a seconda della scelta presa, preosegua l'esecuzione del programma
def scelta_utente(scelte_possibili:list[int]) -> int:
    print("Dimmi che vuoi tra")
    if 1 in scelte_possibili:
        print("\t1) Perimetro e area del quadrato")
    
    if 2 in scelte_possibili:
        print("\t2) Perimetro e area del cerchio")
    
    if 3 in scelte_possibili:
        print("\t3) Perimetro e area del rettangolo")
# qui facciamo in modo che se l'utente inserisce un numero non corrispondente ad una delle scelte possibile, il programma riferisce che la scelta non era corretta e faccia scegliere nuovamente
# finche' l'utente non sceglie una delle possibili scelte
    ok = False
    while not ok:
        try:
            opzione:int = int(input("Scegli: "))
            if opzione in scelte_possibili:
                ok = True
            else:
                print(f"La tua scelta ({opzione}) non andava bene!")

        except ValueError:
            print("Dammi un valore numerico!!")

    return opzione

#qui ci facciamo dare un valore dall'utente finche' non inserisce un valore numerico, se immette una stringa, il programma rispondera' chiedendo un valore numerico
ok = False
while not ok:
    try:
        valore:float = float(input("Scegli un valore: "))
        ok = True

    except ValueError:
        print("Dammi un valore numerico!!")

#facciamo in modo che il perimetro e l'area abbiano solo un decimale dopo la virgola 
perimetro: float = 0.0
area: float      = 0.0
# qui definiamo in una lista le scelte che l'utente puo' prendere, e finche' la lista non e' vuota, il programma continua a chiedere all'utente coem continuare
scelte_possibili = [1, 2, 3]
while len(scelte_possibili) > 0:
    opzione = scelta_utente(scelte_possibili)
    # facciamo in modo che quando l'utente sceglie una opzione, quest'ultima venga rimossa dalla lista in modo tale da non poterla eseguire nuovamente
    scelte_possibili.remove(opzione)

    # se l'utente sceglie l'opzione 1, il programma svolgera' il perimetro e l'area del quadrato
    if opzione == 1:
        perimetro = valore * 4
        area      = valore * valore

    # se l'utente sceglie l'opzione 2, il programma svolgera' il perimetro e l'area del cerchio
    elif opzione == 2:
        perimetro = 2 * math.pi * valore
        area      = valore * valore * math.pi

    # se l'utente sceglie l'opzione 3, il programma svolgera' il perimetro e l'area del rettangolo
    elif opzione == 3:
        perimetro = 3 * valore
        area      = valore * valore / 2

    # se l'utente dovesse scegliere altro, il programma rispondera' con eccezzione impossibile, 
    else:
        raise Exception("Eccezione Impossibile!!!!11!!1!11!")

    valore = area
    # qui diamo una risposta all'utente una volta che avra' scelto l'opzione, con due decimali dopo la virgola
    print(f"Perimetro {perimetro:.2f}")
    print(f"Area      {area:.2f}")
