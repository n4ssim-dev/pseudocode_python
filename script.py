from typing import List
from time import sleep
# --------------------------------
# ------ Exercice 1 --------------
# --------------------------------

# ----- part 1

def exo1():
    List_Carre : List[int] = [i * i for i in range(1,15)]
    Dict_cube : dict = {key : value for key, value in zip([i for i in range(1,15)] , enumerate(List_Carre))}

    return Dict_cube;

# ----- part 2

def exo1_2():
    N : List[int] = [17,12,4,6,8,15,21]
    N.pop(N.index(21))
    N.insert(-1,7)
    N.sort()
    N.reverse()

    return N;

# --------------------------------
# ------ Exercice 2 --------------
# --------------------------------

def exo2(pos):
    A : str = 'Chocolatine'
    T: List[str] = list(A)

    return T[pos]

def exo3():
    EspAnimal : dict = {
        'Mammifère': 'Eléphant',
        'poisson': 'dorade',
        'insecte': 'mouche',
        'reptile': 'crocodile',
        'oiseau': 'pigeon'
    }

    EspAnimal['Mammifère'] = 'Lion'

    return EspAnimal;

# --------------------------------
# ------ Exercice notes ----------
# --------------------------------

def exo_notes_1():
    notes: List[int] = [12, 5, 18, 9, 14, 7, 10, 16, 3, 11]

    print(notes)
    #
    #
    print(len(notes))
    print(max(notes))
    print(min(notes))
    noteMoyenne : float = sum(notes) / (len(notes))
    print(noteMoyenne)

    Admis : List[int] = [x for x in notes if x >= 10]
    Ajournes : List[int] = [x for x in notes if x < 10]

    print(Admis)
    print(Ajournes)

    notes.append(15)
    notes.pop(notes.index(7))
    notes.insert(1,20)
    notes.sort()
    notes.reverse()

    cp_note : List[int] = [x for x in notes if x != notes.max()]
    secondMaxValue = max(cp_note)
    print(secondMaxValue)

# --------------------------------
# ------ Mini Exercice -----------
# --------------------------------

def compte_a_rebours(tsec: int):
    recursive : bool = True

    for i in range(tsec, 0):
        if i < tsec / 2:
            if i % 2 != 0:
                recursive = False
                sleep(1)
                print(f'{i}/{tsec}')

            elif recursive == True and i%2 == 0:
                compte_a_rebours(i)
                return;
        else:
            print(f'{i}, le compte à rebours est terminé !')

        if i > 0:
            sleep(1)
            print(f'{i}/{tsec}')
        else:
            print(f'{i}, le compte à rebours est terminé !')
        
        return;

compte_a_rebours(60)

