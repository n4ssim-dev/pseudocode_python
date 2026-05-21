from typing import List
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

def exo_notes_1():
    notes: List[int] = [12, 5, 18, 9, 14, 7, 10, 16, 3, 11]
    print(notes)
    
    return;