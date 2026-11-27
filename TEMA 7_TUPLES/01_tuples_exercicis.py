#EXERCICIS SOBRE TUPLES

# Exercici 1: Crea una tupla amb els noms de 5 ciutats i mostra la segona i la penúltima ciutat.
ciutats=("barcelona", "madrid", "valencia", "sevilla", "bilbao")
print("La segona ciutat es:", ciutats[1])
print("La penultima ciutat es:", ciutats[-2])
# Exercici 2: Donada una tupla amb números enters, compta quantes vegades apareix el número 3 a la tupla.
numeros=(1,2,3,4,2,3)
recompte=numeros.count(3)
print("Nombre de vegades que apareix el numero 3 en la tupla: ", recompte)
# Exercici 3: Crea una funció que rebi una tupla amb números i retorni una tupla nova amb els números ordenats de menor a major.
def ordenar_tupla(desordre):
    return tuple(sorted(desordre))
# Utilitzem la funcio per poder crear una nova tupla (PQ NO PODEM EDITARLA), despres agafa la llista, l'ordena i la torna a convertir en tupla, y despres ensenyem en pantalla la nova tupla.

desorde=(6,5,4,3,2,1)
print("Tupla ordenada de menor a major:", ordenar_tupla(desorde))

# CORRECCIÓ
# def ordenar_tupla(tupla_numeros):
#    return tuple(sorted(tupla_numeros))
# numeros_desordenats = (9, 3, 7, 1, 5)
# numeros_ordenats = ordenar_tupla(numeros_desordenats)
#print("Tupla ordenada:", numeros_ordenats)