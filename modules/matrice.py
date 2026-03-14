import random
from typing import Iterable
#from .open_digraph import *

def random_int_list(n:int, bound:int, ligne=(-1)) -> list[int]:
    """
    Renvoie une liste de taille n de valeurs aléatoires entières
    comprises entre 0 et bound (exclus)
    :param n: int La taille de la liste
    :param bound: int
    :param: ligne : int, parametre auxiliaire utile pour random_matrix_int
    :return: list[int]
    """
    if n == 0:
        return [[]]
    l = [0]*n
    for i in range (n):
        if i == ligne:
            continue
        else:
            l[i] = int(random.randrange(0, bound))
    return l

def random_int_matrix(n:int, bound:int, null_diag=False)->list[list[int]]:
    """
    Renvoie une matrice carrée n*n de valeurs aléatoires comprises
    entre 0 et bound exclus. Si le flag null_diag est à vrai alors la diagonale de
    la matrice sera constituée uniquement de 0.

    :param n: int
    :param bound: int
    :param: diag : bool
    :return: list[list[int]]
    """
    if n == 0:
        return [[]]
    l = [[0]]*n
    for i in range(n):
        if null_diag :
            l[i] = random_int_list(n, bound, i)
        else:
            l[i] = random_int_list(n, bound)
    return l


def random_symetric_int_matrix(n:int, bound:int, null_diag=False)->list[list[int]]:
    """
    Fonction qui renvoie une matrice carrée n*n de valeurs entieres aleatoires entre
    0 et bound exclus. Si le flage null_diag est à vrai, la diagoinale est nulle
    :param n: int
    :param bound: int
    :param diag: bool
    :return: list[list[int]]
    """
    if n == 0:
        return [[]]
    l =  [[0] * n for k in range(n)]
    for i in range(n):
        for j in range(0, i+1):
            if null_diag and i==j:
                l[i][j] = 0
                l[j][i] = 0
            else:
                r = int(random.randrange(0, bound))
                l[i][j] = r
                l[j][i] = r
    return l


def random_oriented_int_matrix(n:int, bound:int, null_diag=False)->list[list[int]]:
    """
    Fonction qui renvoie une matrice carrée n*n de valeurs entières aléatoires entre O et bound exclus
    d'un oriented graph, i.e. si la case [i][j] a une valeur
    non nulle alors la case [j][i] a une valeur nulle. Si le flage null_diag
    est True, la diagonale est nulle

    :param n: int
    :param bound: int
    :param diag: bool
    :return: list[list[int]]
    """
    if n == 0:
        return [[]]
    l = [[0] * n for k in range(n)]
    for i in range(n):
        for j in range(n):
            if null_diag and i == j:
                l[i][j] = 0
            elif l[i][j] == 0 and l[j][i] == 0:
                if int(random.randrange(0, 1000))%2 == 0:
                    l[i][j] = int(random.randrange(0, bound))
                    l[j][i] = 0
                else :
                    l[j][i] = int(random.randrange(0, bound))
                    l[i][j] = 0
    return l



def random_triangular_int_matrix(n:int, bound:int, null_diag=False):
    """
       Fonction qui renvoie une matrice carrée triangulaire supérieure
       n*n de valeurs entières aléatoires entre O et bound exclus
       d'un oriented graph, i.e. les cases [i][j] où i > j ont une valeur nulle.
       Si le flage null_diag est True, la diagonale est nulle

       :param n: int
       :param bound: int
       :param diag: bool
       :return: list[list[int]]
       """
    if n == 0:
        return [[]]
    l = [[0] * n for k in range(n)]
    for i in range(n):
        for j in range(i, n):
             if null_diag and i == j:
                 l[i][j] = 0
                 l[j][i] = 0
             else:
                r = int(random.randrange(0, bound))
                l[i][j] = r
    return l

#print( random_oriented_int_matrix(0, 10))


