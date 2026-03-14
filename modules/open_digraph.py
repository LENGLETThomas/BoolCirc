import sys
import os
import webbrowser
root = os.path.normpath(os.path.join(__file__, './../..'))
sys.path.append(root)

from typing import Iterable
from random import sample
from typing import Self
from modules.matrice import *

class Node:

    def __init__(self, identity : int, label : str, parents : dict[int, int], children : dict[int, int]):
        """
        `identity`: unique id in the graph
        `label`: string
        `parents`: int->int dict, maps a parent node's id to its multiplicity
        `children`: int->int dict, maps a child node's id to its multiplicity
        """
        self.id : int = identity
        self.label : str = label
        self.parents : dict[int, int] = parents
        self.children : dict[int, int] = children
    
    def __repr__(self):
        return f"Node({self.id}, \"{self.label}\", {self.parents}, {self.children})"
    
    def __str__(self):
        return f"({self.id}, \"{self.label}\", {list(self.parents.keys())}, {list(self.children.keys())})"

    def __eq__(self, other):
        return other != None and (self.id == other.id and self.label == other.label 
                and self.children == other.children and self.parents == other.parents)


    def __hash__(self):
        return hash(self.get_id())

    def copy(self):
        return Node(self.id, self.label, self.parents.copy(), self.children.copy())

    #######  Get  #######
    def get_id(self):
        return self.id

    def get_label(self):
        return self.label

    def get_parents (self):
        return self.parents

    def get_children(self):
        return self.children

    ####### Set #######
    def set_id(self, ide : int):
        self.id = ide

    def set_label (self, l : str):
        self.label = l

    def set_children(self, newChildren : dict[int, int]):
        self.children = newChildren

    def set_parents(self, newParents : dict[int, int]):
        self.parents = newParents

    ####### Add #######
    def add_child_id(self, ide : int, val : int):
        """Ajoute val à la multiplicité du fils d'indice ide, le cree si besoin"""
        if ide in self.children.keys():
            self.children[ide] = self.children[ide] + val
        else:
            self.children[ide] = val

    def add_parent_id(self, ide : int, val : int):
        """Ajoute val à la multiplicité du parent d'indice ide, le cree si besoin"""
        if ide in self.parents.keys():
            self.parents[ide] = self.parents[ide] + val
        else:
            self.parents[ide] = val

    #######  Remove  #######
    def remove_parent_once(self, id_parent : int):
        """
        retire une seule occurence du parent donné en paramètres
        """
        if(id_parent in self.parents):
            self.parents[id_parent]-=1
        else:
            raise RuntimeError("ce n'est pas un parent du noeud")
        
        if(self.parents[id_parent]==0):
            del self.parents[id_parent]
        
    def remove_child_once(self, id_child:int):
        """
        retire une seule occurence de l'enfant donné en paramètres
        """
        if(id_child in self.children):
            self.children[id_child]-=1
        else:
            raise RuntimeError("ce n'est pas un enfant du noeud")
        
        if(self.children[id_child]==0):
            del self.children[id_child]

    def remove_parent_id(self, id_parent:int):
        """
        retire toutes les occurences du parent donné
        """
        if(id_parent in self.parents):
            del self.parents[id_parent]
        else:
            # print("Noeud:", self, " A enlever:", id_parent)
            raise RuntimeError("ce n'est pas un parent du noeud")
        
    def remove_child_id(self, id_child:int):
        """
        retire toutes les occurences de l'enfant donné
        """
        if(id_child in self.children):
            del self.children[id_child]
        else:
            raise RuntimeError("ce n'est pas un enfant du noeud")

    ####### Degree #######
    def indegree(self) ->int:
        """
        Renvoie le degré entrant du noeud
        """
        # nb = 0
        # for i in self.parents.values():
        #     nb += i
        # return nb
        return sum(self.parents.values())   # test
    
    def outdegree(self) ->int:
        """
        Renvoie le degré sortant du noeud
        """
        nb = 0
        for i in self.children.values():
            nb += i
        return nb
    
    def degree(self):
        """
        Renvoie le degré total du noeud
        """
        return self.indegree() + self.outdegree()


########################################################

def graph_from_adjacency_matrix(M:list[list[int]]):
    """
    renvoie un multigraphe à partir de la matrice M donnée en paramètre\n
    On suppose M une matrice carrée.\n
    M : list->list->int
    """
    g = Open_digraph([],[],[])
    t_M = [len(v) for v in M]
    #Ajout de tous les noeuds au graphe sans aucunes spécifications
    for i in range(max(t_M)): #max de noeuds dans une ligne
        n = g.add_node()

    #Ajout des relations entre chaque noeud
    for i in range(len(t_M)): #nb de lignes
        for j in range(t_M[i]): #nb de colonnes dans la lignes
            multi = M[i][j]
            if((multi>0)):
                #print(multi)
                for k in range(multi):
                    g.add_edge(i,j)
    return g

########################################################

class Open_digraph:

    def __init__(self, inputs : list[int], outputs : list[int], nodes : Iterable[Node]):
        """
        `inputs`: the ids of the input nodes\n
        `outputs`: the ids of the output nodes\n
        `nodes`: node iter
        """
        self.inputs : list[int] = inputs
        self.outputs : list[int] = outputs
        self.nodes : dict[int, Node] = {node.id:node for node in nodes}
        self._max_id : int = max([node.id for node in nodes], default=-1) # pour new_id

    def __repr__(self):
        res = f"Open_digraph( inputs = {str(self.inputs)},\n outputs = {str(self.outputs)},\n nodes = [ "
        for node in self.nodes.values():
            res += repr(node) + ", "
        return res + "])"

    def __str__(self):
        res = f"Open_digraph:\n  inputs : {str(self.inputs)}\n  outputs : {str(self.outputs)}\n  nodes : [ "
        for node in self.nodes.values():
            res += str(node) + "\n    "
        return res + "]\n\n"
    
    def __eq__(self, other):
        return (sorted(self.inputs) == sorted(other.inputs) and sorted(self.outputs) == sorted(other.outputs)
                 and self.nodes == other.nodes)
        # and self._max_id == other.max_id)
        # eventuellement?
    
    def __getitem__(self, index):
        # operateur []
        # syntaxe : g[i] renvoie le noeud d'indice i
        return self.get_node_by_id(index)
    
    @classmethod    
    def empty(cls):
        """Renvoie un graphe vide."""
        # Annote avec `@classmethod` (voir doc), en gros la methode appartient a 
        # la classe pas aux objets, un peu comme les methodes static de java. 
        # Appeler Open_digraph.empty()
        return Open_digraph([], [], [])
    
    @classmethod
    def from_adjacency_matrix(cls, M : list[list[int]]):
        """Renvoie le graphe de matrice d'adjacence M.
        Alias de graph_from_adjacency_matrix(M)"""
        return graph_from_adjacency_matrix(M)
    
    @classmethod
    def random(cls, n : int, bound : int, inputs : int = 0, outputs : int = 0, form="free"):
        """
        Renvoie un graphe aleatoire respectant les contraintes donnees.\n
        Parametres:\n
        `n` : nombre de sommets\n
        `bound` : multiplicite maximale des arretes\n
        `inputs`, `outputs` : nombre de noeuds input / output (choisis aleatoirement)\n
        `form` : string donnant la forme du graphe.\n Options:\n
            `"free"` (par defaut) - pas de contrainte\n
            `"oriented"` - graphe oriente\n
            `"undirected"` - graphe non oriente\n
            `"loop-free"` - graphe sans arretes reflexives 1\n
            `"dag"` - graphe oriente acyclique\n
            `"loop-free undirected"` - graphe non oriente sans arretes reflexives
        """
        if inputs > n or outputs > n:
            raise ValueError("Plus d'inputs ou outputs que de noeuds!")
        m = [[]]
        bound += 1
        if form == "free":
            m = random_int_matrix(n, bound)
        elif form == "oriented":
            m = random_oriented_int_matrix(n, bound)
        elif form == "undirected":
            m = random_symetric_int_matrix(n, bound)
        elif form == "loop-free":
            m = random_int_matrix(n, bound, null_diag=True)
        elif form == "dag":
            m = random_triangular_int_matrix(n, bound, null_diag=True)
        elif form == "loop-free undirected":
            m = random_symetric_int_matrix(n, bound, null_diag=True)
        else:
            raise ValueError("Forme invalide, voir documentation")
        g = graph_from_adjacency_matrix(m)
        g.inputs = sample(g.get_nodes_ids(), inputs)
        g.outputs = sample(g.get_nodes_ids(), outputs)
        return g

    @classmethod
    def from_dot_file(cls, path : str):
        """
        Construit et renvoie un graphe a partir d'un fichier dot donne
        `path` : chemin jusqu'au fichier dot a lire, incluant le nom et l'extension
        ex: saves/g1.dot
        """
        try:
            f = open(path, 'r')
            lines = f.readlines()[1:-1]  # enlever les accolades exterieures
            arretes:list[tuple[int, int]] = []
            noeuds:list[Node] = []
            inputs:list[int] = []
            outputs:list[int] = []
            for l in lines:
                x = l.split()
                if len(x) == 3:
                    # arrete
                    arretes.append((int(x[0]), int(x[2])))  # (src, dest)
                else:
                    # noeud (attention ?)
                    id = int(x[0])
                    noeuds.append( Node(id, x[3][:x[3].find("id=")].strip('",'), {}, {}) ) # desole
                    if x[5].startswith("input=True"):
                        # noeud input
                        inputs.append(id)
                    if x[6].startswith("output=True"):
                        # noeud output
                        outputs.append(id)
            #print(noeuds, "\n\n", arretes)
            f.close()
            # construction du graphe
            g = Open_digraph(inputs, outputs, noeuds)
            g.add_edges(arretes)
            return g
        except (FileNotFoundError, IsADirectoryError):
            print("Fichier dot invalide")
    
    def copy(self):
        nodes = list(self.nodes.values())
        for i in range(len(nodes)):
            nodes[i] = nodes[i].copy()
        return Open_digraph(self.inputs.copy(), self.outputs.copy(), nodes)

    ####### Get #######

    def get_input_ids(self):
        return self.inputs

    def get_outputs_ids(self):
        return self.outputs

    def get_id_node_map(self):
        """
        renvoie un dictionnaire id:node
        """
        return  self.nodes

    def get_nodes(self) -> list[Node]:
        """
        renvoie liste de tous les noeuds
        """
        # res = []
        # for i in self.nodes.values():
        #     res.append(i)
        # return res
        return list(self.nodes.values())

    def get_nodes_ids(self) -> list[int]:
        """
        renvoie liste de tous les id
        """
        # res = []
        # for i in self.nodes.keys():
        #     res.append(i)
        # return res
        return list(self.nodes.keys())

    def get_node_by_id(self, ide : int) -> Node:
        return self.nodes[ide]

    def get_nodes_by_ids(self, tab : Iterable[int]) -> list[Node]:
        """
        renvoie liste de noeuds à partir d'une liste d'ids
        """
        res = []
        for i in tab:
            res.append(self.nodes[i])
        return res

    ####### Set #######
    def set_inputs(self, newInputs : list[int]):
        self.inputs = newInputs

    def set_outputs(self, newOutputs : list[int]):
        self.outputs = newOutputs

    ####### Add #######
    def add_input_id(self, ide : int):
        """
        Ajoute l'indice ide aux inputs (verifie que ce noeuds existe déjà)
        """
        if not(ide in self.inputs):
            if ide in self.nodes.keys():
                self.inputs.append(ide)
            else:
                raise RuntimeError("input ajouté n'est pas un noeud existant")
        
    def add_output_id(self, ide : int):
        """
        Ajoute l'indice ide aux outputs (verifie que ce noeuds existe déjà)
        """
        if not(ide in self.outputs):
            if ide in self.nodes.keys():
                self.outputs.append(ide)
            else:
                raise RuntimeError("output ajouté n'est pas un noeud existant")

    def remove_output_id(self, ide:int):
        """
        Enleve l'indice ide des outputs
        """
        if ide in self.outputs:
            if ide in self.nodes.keys():
                self.outputs.remove(ide)
            else:
                raise RuntimeError("le noeud n'est pas un noeud existant")
        else:
            raise RuntimeError("Le noeud n'est pas un output")

    def remove_input_id(self, ide: int):
        """
        Retire un id des inputs
        """
        if ide in self.inputs:
            if ide in self.nodes.keys():
                self.inputs.remove(ide)
            else:
                raise RuntimeError("le noeud n'est pas un noeud existant")
        else:
            raise RuntimeError("Le noeud n'est pas un input")

    def new_id(self):
        """
        Renvoie un nouvel indice non utilisé dans le graphe et le reserve\n
        Un seul appel a new_id doit etre fait par noeud cree, chaque appel incremente la valeur
        Toujours passer par cette fonction, comportement indetermine sinon
        """
        # temp =  self.get_nodes_ids()
        # if len(temp) != 0 :
        #     return max(temp) + 1
        # else:
        #     return 0
        self._max_id += 1
        return self._max_id

    def add_edge(self, src:int, tgt:int):
        """
        rajoute une arête du noeud d'id src(source) au noeud 
        d'id tgt(target) <=> ajout parent(src)+children(tgt)

        """
        if src in self.nodes.keys() and tgt in self.nodes.keys():
            node_src = self.get_node_by_id(src)
            node_tgt = self.get_node_by_id(tgt)
            
            node_tgt.add_parent_id(src,1)
            node_src.add_child_id(tgt,1)
        else:
            raise RuntimeError("la source ou le target n'est pas dans les noeuds du graphe")


    def add_edges(self, edges : list[tuple[int, int]]):
        """
        edges : liste de paires d'ids de noeuds(source,target)\n
        rajoute une arête entre chacune des ces paires
        """
        for (id1, id2) in edges:
            self.add_edge(id1, id2)                  

    def add_node(self, label : str = '', parents : dict[int, int] = None, 
                 children : dict[int, int] = None, input : bool = False, output : bool = False):
        """
        -rajoute un noeud(avec label) au graphe (en utilisant un 
        nouvel id), et le lie avec les noeuds d'ids parents et children
        (avec leur multiplicités respectives)\n
        -Si valeurs parents/children = None, attribution dict vide\n
        -renvoie l'id du nouveau noeuds
        """
    #création nouveau noeud
        new_id = self.new_id()
        n = Node(new_id, label,{},{})
        """
        if((parents==None) & (children==None)):
            n = Node(new_id, label,{},{})
        elif(parents==None):
            n = Node(new_id,label, {},children)
        elif(children==None):
            n = Node(new_id, label, parents, {})
        else:
            n = Node(new_id, label, parents, children)
        """
        #ajout du noeud dans le dictionnaire des noeuds
        self.nodes[new_id] = n

        #ajout des arêtes entre n et ses parents, et n et ses children
        l_p = []
        l_c = []
        if(parents!=None):
            for ids_p in parents.keys():
                for i in range(parents[ids_p]):
                    l_p.append((ids_p,new_id))
        if(children!=None):
            for ids_c in children.keys():
                for i in range(children[ids_c]):
                    l_c.append((new_id,ids_c))

        self.add_edges(l_p)
        self.add_edges(l_c)
        
        #ajout output/input
        if(input):
            self.add_input_id(new_id)
        if(output):
            self.add_output_id(new_id)

        return new_id

    def add_input_node(self, id : int):
        """
        Ajoute un noeud en input dans le graphe et le fait pointer
        vers le noeud d'id en paramètre
        """
        new_id = self.add_node(children={id:1}, input=True)
        #self.add_edge(new_id, id)

    def add_output_node(self,id:int):
        """
        Ajoute un noeud en output dans le graphe et le fait pointer
        vers le noeud d'id en paramètre
        """
        new_id = self.add_node(parents={id:1}, output=True)
        #self.add_edge(id, new_id) #Correction de  self.add_edge(new_id, id)

    ####### Remove #######    
    def remove_edge(self, src : int, tgt : int):
        """
        Supprime une arrete du graphe partant de src vers dest.
         `src` : id du node de depart de l'arrete
         `tgt` : id du node de fin de l'arrete
        Si la multiplicite est > 1 decremente juste la multiplicite
        """
        if not (src in self.nodes and tgt in self.nodes ):
                #and tgt in self.nodes[src].get_children()
                #and src in self.nodes[tgt].get_parents()):
            raise RuntimeError("Arrete inexistante")
        # src_children = self.nodes[src].get_children()
        # tgt_parents = self.nodes[tgt].get_parents()
        # mult = src_children[tgt]
        # # En theorie inutile si on suppose graphe bien construit
        # if mult <= 0 or mult != tgt_parents[src]:
        #     raise RuntimeError("Arrete invalide")
        # if mult == 1:
        #     src_children.pop(tgt)
        #     tgt_parents.pop(src)
        # else:   # mult > 1
        #     src_children[tgt] -= 1
        #     tgt_parents[src] -= 1
        self.nodes[src].remove_child_once(tgt)
        self.nodes[tgt].remove_parent_once(src)
    
    def remove_edges(self, edges : Iterable[tuple[int, int]]):
        """
        Appelle remove_edge sur chaque edge `(src, tgt)` de edges
        """
        for src, tgt in edges:
            self.remove_edge(src, tgt)
    
    def remove_parallel_edges(self, src : int, tgt : int):
        """
        Supprime toutes les arretes du graphe partant de src vers dest.
         `src` : id du node de depart de l'arrete
         `tgt` : id du node de fin de l'arrete
        """
        if not (src in self.nodes and tgt in self.nodes ):
                raise RuntimeError("Arrete inexistante")
        # src_children = self.nodes[src].get_children()
        # tgt_parents = self.nodes[tgt].get_parents()
        # mult = src_children[tgt]
        # # En theorie inutile si on suppose graphe bien construit
        # if mult <= 0 or mult != tgt_parents[src]:
        #     raise RuntimeError("Arrete invalide")
        self.nodes[src].remove_child_id(tgt)
        self.nodes[tgt].remove_parent_id(src)

    def remove_several_parallel_edges(self, edges : Iterable[tuple[int, int]]):
        """
        Appelle remove_parallel_edges sur chaque edge `(src, tgt)` de edges
        """
        for src, tgt in edges:
            self.remove_parallel_edges(src, tgt)

    def remove_node_by_id(self, id : int):
        """
        Supprime le noeud du graphe d'id `id` et toutes les arretes associees
        """
        # print("> Noeud a supprimer:", self[id])
        if id not in self.nodes:
            raise RuntimeError("Noeud inexistant")
        n = self.nodes[id]
        parents = list(n.get_parents().keys())
        children = list(n.get_children().keys())
        for src in parents:
            self.remove_parallel_edges(src, id)
        for tgt in children:
            self.remove_parallel_edges(id, tgt)
        if id in self.inputs:
            self.inputs.remove(id)
        if id in self.outputs:
            self.outputs.remove(id)
        del self.nodes[id]
    
    def remove_nodes_by_id(self, ids : Iterable[int]):
        for id in ids:
            self.remove_node_by_id(id)

    ####### Vérification #######
    def is_well_formed(self, check_inputs=True):
        """
        Méthode qui vérifie que le graphe vérifie les contraintes d'intégrité suivantes:
          -1 chaque nœud d'inputs et d'outputs doit être dans le graphe (i.e. son id comme clé dans nodes)
          -2 chaque nœud input doit avoir un unique fils (de multiplicité 1) et pas de parent
          -3 chaque nœud output doit avoir un unique parent (de multiplicité 1) et pas de fils
          -4 chaque clé de nodes pointe vers un nœud d'id la clé
          -5 si j a pour fils i avec multiplicité m, alors i doit avoir pour parent j avec multiplicité m, et vice-versa
        :param check_inputs: si False ne verifie pas 2. et 3.
        :return: un bool, True si le graphe respecte les contraintes, False sinon

        """
        for i in self.get_input_ids():
            if not(i in self.get_nodes_ids()):
                print("A")
                return False
            elif check_inputs:  # faire la verif de 2 et 3
                current_children = self.get_node_by_id(i).get_children()
                current_parents = self.get_node_by_id(i).get_parents()
                if (len(current_parents) != 0) or (len(current_children) != 1) or (list(current_children.values())[0] != 1):
                    print("B")
                    return False

        for i in self.get_outputs_ids():
            if not (i in self.get_nodes_ids()):
                print("C")
                return False
            elif check_inputs:  # faire la verif de 2 et 3
                current_parents = self.get_node_by_id(i).get_parents()
                current_children = self.get_node_by_id(i).get_children()
                if (len(current_children) != 0) or (len(current_parents) != 1) or (list(current_parents.values())[0] != 1):
                    print("D")
                    return False
        #les deux boucles for précédentes assure le respect de -1, -2 et -3
        nodes = self.get_id_node_map()
        for i in self.get_nodes_ids():
            if not(i in nodes.keys()) or nodes[i].get_id() != i:  #On vérifie la contrainte -4
                print("E")
                return False
            else:
                #print("ok2")
                #Partie assez indigeste. On parcours les parents et enfants de tous les noeuds du graphes
                #pour verifier la condition -5
                currenti = nodes[i]
                for j in currenti.get_children():
                    if not (j in nodes.keys()):
                        print("F")
                        return False
                    current_parents = nodes[j].get_parents()
                    if not(i in current_parents.keys()) or currenti.get_children()[j] != current_parents[i]:
                        print("G")
                        # print(nodes[j].get_id())
                        return False
                for j in currenti.get_parents():
                    if not (j in nodes.keys()):
                        print("H")
                        return False
                    current_children = nodes[j].get_children()
                    if not(i in current_children.keys()) or currenti.get_parents()[j] != current_children[i]:
                        #print("ok3")
                        #print( "i : ", i, " Keys :", current_children.keys())
                        print("I")
                        return False

        return True


    def save_as_dot_file(self, path : str, verbose=False):
        """
        Sauvegarde le graphe dans le fichier .dot spécifier par path (extension incluse)\n
        `param path`: String\n
        `param verbose`: boolean\n
        `return`: Null\n
        Par convention sauvegearder dans saves/...
        Pour les tests sauvegarder dans saves/tests/...
        """

        dot_file = open(path, "w")
        dot_file.write("digraph G{\n" )
        for n in self.get_nodes():
            is_input = False
            is_output = False
            wShape = "square"
            wColour = "white"
            dot_file.write("\t")
            if n.get_id() in self.get_input_ids():
                is_input = True
                wShape = "diamond"
                wColour = "grey"
            if n.get_id() in self.get_outputs_ids():
                is_output = True
                wShape = "diamond"
                wColour = "grey"


            dot_file.write(f"{n.get_id()}  [label = \"{n.get_label() if not verbose else n.get_label() + "id=" + str(n.get_id())}\", style=filled, input={is_input}, output={is_output}, shape={wShape},fillcolor={wColour}]; \n")

            childrens = n.get_children()
            for f_index in childrens.keys():
                for i in range (childrens[f_index]):
                    dot_file.write(f"\t{n.get_id()} -> {f_index}\n")

        dot_file.write("}")
        dot_file.close()
    


    ####### Matrices #######

    def dico_matrix(self) -> dict[int:int]:
        """
        Renvoie un dictionnaire associant à chaque id de noeud du graphe,
        un unique entier compris entre 0 et n (le nombre de noeuds)
        """
        dic = {}
        i = 0
        for n in self.get_id_node_map().keys():
            dic[i] = n
            i+=1

        return dic
    
    def adjacency_matrix(self) -> list[list[int]]:
        """
        Renvoie une matrice adjacence du graphe
        (sans gestion des inputs outputs)
        """
        id_mat = self.dico_matrix()
        t_idmat = len(id_mat)
        if(t_idmat==0):
            return [[]]
        M = [[0 for i in range(t_idmat)] for j in range(t_idmat)]
        for i in id_mat:
            n = self.get_node_by_id(id_mat[i])
            children = n.get_children()
            for j in range(t_idmat):
                if(id_mat[j] in children.keys()):
                    #recupère le noeud qui sera désormais le j-ième noeud de la matrice
                    #dans le graphe (vu qu'on a assigné une sorte de nouvel id à
                    #chaque noeud) """id_mat[j]"""
                    M[i][j] = children[id_mat[j]]
                else:
                    M[i][j] = 0

        return M
    
    # Gestion d'ids

    def min_id(self) -> int :
        ids = self.get_nodes_ids()
        if len(ids) == 0:
            return -1    # a changer evantuellement
        return min(ids)
    
    def max_id(self) -> int :
        ids = self.get_nodes_ids()
        if len(ids) == 0:
            return -1   # pour que next max_id soit 0
        return max(ids)
    
    def shift_indices(self, n : int) :
        """ Ajoute n a tous les indices du graphe """
        nodes = {}
        for nid in self.nodes: 
            # changement des ids dans les nodes
            node = self.nodes[nid]
            parents = {}
            children = {}
            nparents = node.get_parents()
            nchildren = node.get_children()
            for pid in nparents:
                parents[pid + n] = nparents[pid]
            for pid in nchildren:
                children[pid + n] = nchildren[pid]
            nodes[nid + n] = node
            node.set_children(children)
            node.set_parents(parents)
            node.set_id(node.get_id() + n)
        self.nodes = nodes
        for i in range(len(self.inputs)):
            self.inputs[i] += n
        for i in range(len(self.outputs)):
            self.outputs[i] += n
        self._max_id += n

    ####### Affichage dot #######
    
    def display(self,verbose=False)->None:
        """
        ouvre sur firefox une page GraphvizOnline et affiche le graphe en question
        """
        self.save_as_dot_file("saves/display.dot", verbose)
        with open('saves/display.dot', 'r') as f:
            lignes = f.read()
            lignes = lignes.replace('\t','')  
            lignes = lignes.replace(' ','%20')
            lignes = lignes.replace('\n', '%0A%09')
            lignes = lignes.replace(';', '%3B')
            lignes = lignes.replace('=', '%3D')
            lignes = lignes.replace(',','%2C')
            lignes = lignes.replace('{','%7B')
            lignes = lignes.replace('}','%7D')
            lignes = lignes.replace('>','%3E')
            lignes = lignes.replace('"','%22')
            lignes = lignes.replace('[', '%5B')
            lignes = lignes.replace(']', '%5D')

        url = 'https://dreampuf.github.io/GraphvizOnline/?engine=dot#'+ lignes
        #recupérer le fichier, le lire, mettre les infos dans une variable
        #string, changer les sauts de lignes en %0A%09 et les ; par
        #%3B, les = par %3D, les "," par %2C, deux espace par %20 (ou un), %7B pour {}, %3E pour >
        os.system(f'/usr/bin/firefox -url {url}')
        

    
    ####### Graphe cyclique #######
    def is_cyclic(self)->bool:
        """
        Renvoie True si le graphe est cyclique, False sinon
        """
        g = self.copy()
        def loop(G : Open_digraph):
            noeuds = G.get_nodes()
            if (len(noeuds)==0):
                return False
            for n in noeuds:
                #print(n)
                if(len(n.get_children())==0):
                    G.remove_node_by_id(n.get_id())
                    return loop(G)
            
            if (len(noeuds)==0):
                return False
            return True
        
        return loop(g)
    
    ############ Circuits ############

    def iparallel(self, g : Self):
        """ Ajoute g au graphe comme circuit parallele """
        # Les ids de self sont changes, pas de g (+ rapide), aussi ne pas changer sinon iparallel casse
        self.shift_indices(g.max_id() + 1)
        self.nodes.update(g.nodes)
        self.inputs.extend(g.get_input_ids())
        self.outputs.extend(g.get_outputs_ids())
        self._max_id = max(self._max_id, g._max_id)  # ca devrait marcher
    
    @classmethod
    def parallel(cls, g1 : Self, g2 : Self) -> Self :
        """ Renvoie la composition parallele de g1 et g2 """
        g = g1.copy()
        g.iparallel(g2)
        return g
    
    def icompose(self, g : Self):
        """ Ajoute g au graphe en composition sequentielle self o g
        tq les inputs de self sont les outputs de g, connectes par paires
        dans l'ordre de leurs ids. Les inputs/outputs intermediaires sont supprimes
        """
        nb_ins = len(self.get_input_ids())
        if nb_ins != len(g.get_outputs_ids()):
            raise ValueError("Le nb d'entrees et de sorties des 2 graphes ne coincident pas")
        self.iparallel(g)
        ins = self.get_input_ids()[:nb_ins]  # on suppose que iparallel shift les indices de self pas g
        outs = self.get_outputs_ids()[len(self.outputs)-nb_ins:]
        # self.set_inputs(self.get_input_ids()[:nb_ins])  # on garde les inputs de g
        # self.set_outputs(self.get_outputs_ids()[nb_ins:])  # et les outputs de self
        print(self)
        self.save_as_dot_file("saves/composeerr.dot")
        print(ins, outs)
        for i in range(nb_ins):
            print(self[ins[i]], self[outs[i]])
            for child_id in self[ins[i]].get_children():   # enfant de l'input
                for parent_id in self[outs[i]].get_parents(): # parent de l'output
                    for j in range(self[ins[i]].get_children()[child_id]
                            * self[outs[i]].get_parents()[parent_id]): # multiplicites
                        print(parent_id, child_id)
                        self.add_edge(parent_id, child_id)
        self.remove_nodes_by_id(ins + outs)
    
    @classmethod
    def compose(cls, g1 : Self, g2 : Self) -> Self:
        """ Renvoie la composition sequentielle g1 o g2 """
        g = g1.copy()
        g.icompose(g2)
        return g


    ##########Composantes connexes#############
    def explore_famille_noeud(self, n, previous=[], li=[]):
        """
        Fonction qui explore récursivement les ancetres et descendants d'un noeud.
        Renvoie la liste des id des noeuds liés par des chemins à n, en somme tous les noeuds qui sont connexe avec n
        :param n: Node, le noeud de départ
        :param previous: les noeuds déjà visités
        :param li: la liste à compléter recursivement
        :return: List[int], La liste des id des noeuds connexes à n
        """
        previous = previous + [n]
        explore = self.get_nodes_by_ids(list(n.get_parents().keys()) + list(n.get_children().keys())) #Liste des noeuds deja visités
        for node in previous:
            if node in explore:
                explore.remove(node) #On ne repasse pas par les nœuds déja visités
        for i in explore:
            li = li + self.explore_famille_noeud(i,previous) #On explore récursivement
        return [n.get_id()] + li

    def connected_components(self):
        """
        Fonction qui associe dans un dictionnaire les noeuds d'un graphe à l'identifiant de la composante connexe à laquelle
        ils appartiennent
        :return: dict, int : le dictionnaire des association noeud : id_composante et cpt le nombre de composantes
        """
        res = dict()
        cpt = 0
        for n in self.get_nodes():
            if not n.get_id() in res:    #Le noeud n'est pas encore visité, il appartient à une nouvelle composante
                cpt += 1
                tmp =  self.explore_famille_noeud(n)  #On récupère la famille du noeud
                for ide in tmp:
                    res[ide] = cpt #La famille du noeud est sa composante connexe
        return res, cpt


    def decomp_connexe(self):
        """
        Renvoie la décompsitionsdu graphe en composantes connexes sous la forme d'un dictionnaire
        :return: une liste d'Open_digraph, la liste des composantes connexes
        """
        compo = self.connected_components()[0]
        if len(compo) == 0:
            return []
        res = [[] for n in range (max(compo.values()))]
        for i in compo:
            current = compo[i]
            res[current-1].append(self.get_node_by_id(i))
        for j in range(len(res)):
            local_inputs = []
            local_outputs = []
            for node in res[j]:
                if node.get_id() in self.get_input_ids():
                    local_inputs.append(node.get_id())
                if node.get_id() in self.get_outputs_ids():
                    local_outputs.append(node.get_id())
            res[j] = Open_digraph(local_inputs,local_outputs, res[j])
        return res

    
    ####### Identity #######

    @classmethod
    def identity(cls, n):
        """
        Renvoie un nouveau graphe qui représente l'identité
        sur n fils.\n
        `n` : int
        """
        G = Open_digraph.empty()
        for i in range(n):
            n1 = G.add_node(input=True)
            n2 = G.add_node(output=True)
            G.add_edge(n1,n2)
        return G
  
    ######### Dijkstra #############
    def dijkstra(self, src : Node, direction : int = None, tgt : Node = None) -> tuple[dict[Node, int], dict[Node, int]]:

        """
        Renvoie un couple de dictionnaires,le premier, 
        celui des distances entre le noeud src et les autres noeuds du graphe.Le deuxième, celui contenant les distance
        aux parents du noeud.
        Si direction = 1: On calcule les distances entre src et ses enfants (src inclut).
        Si direction = -1: On calcule les distances entre src et ses parents (src inclut).
        Si tgt n'est pas None, l'algo s'arrete des que le chemin le plus court de src a tgt a ete trouve

        :param src: Node
        :param direction: None, 1 ou -1
        :param tgt: None ou id d'un noeud
        :return: dict(node->int), dict(node->int)
        """
        Q = [src]
        dist = {src : 0}
        prev = {}
        while len(Q) != 0:
            u = min(Q, key=lambda v : dist[v])
            if u == tgt:   # pas sur
                break
            Q.remove(u)
            neighbours = list()
            if direction == 1:
                neighbours = self.get_nodes_by_ids(u.get_children().keys())
            elif direction == -1:
                neighbours = self.get_nodes_by_ids(u.get_parents().keys())
            else:
                neighbours = self.get_nodes_by_ids(u.get_parents().keys()) + self.get_nodes_by_ids(u.get_children().keys())
            for v in neighbours:
                if v not in dist:
                    Q.append(v)
                if v not in dist or dist[v] > dist[u] + 1:
                    dist[v] = dist[u]+1
                    prev[v] = u
        return dist, prev
    
    def shortest_path(self, src : int, tgt : int) -> list[int]:
        """
         Renvoie le chemin le plus court de src a tgt sous la forme
         d'une liste des ids des noeuds par lesquels passer de tgt (inclus)
         a src (exclu).\n
         Renvoie None si il n'y a aucun chemin de src a tgt
        """
        dist, prev = self.dijkstra(self[src], 1, self[tgt])
        if self[tgt] not in dist:
            return None
        chemin = []
        n = self[tgt]
        for i in range(dist[self[tgt]]):
            chemin.append(n.get_id())
            n = prev[n]
        return chemin

    def commun_ancestor(self, n1:Node, n2:Node)->dict[int,tuple[int,int]]:
        """
        Renvoie un dictionnaire qui pour chaque clé, une clé étant un ancêtre
        commun aux deux noeuds passés en paramètres, associe un couple d'entier
        correspondant à la distance du noeud 1 et du 2 à l'ancêtre\n
        `n1`:Node
        `n2`:Node
        """
        #on recupère les parents des deux
        dic1, d1 = self.dijkstra(n1, direction=-1)
        dic2, d2 = self.dijkstra(n2, direction=-1)
        dico = {}
        for cle1 in dic1.keys():
            c1 = cle1.get_id()
            for cle2 in dic2.keys():
                c2 = cle2.get_id()
                if c1 == c2:
                    dico[c1] = (dic1[cle1],dic2[cle2])
                    break #la cle1 a été trouvée, ça sert à rien de continuer à la chercher
        return dico


####### TRI TOPOLOGIQUE #######
    def tri_topo(self, ignore_inoutputs=False) -> list[list[int]]:
        """ Renvoie le tri topologique du graphe suppose acyclique sous la forme
          d'une liste de listes d'ids de noeuds. La premiere liste contient les 
          noeuds racines, la suivante ceux de profondeur 1, puis 2, etc.
          \n Leve une erreur si le graphe est cyclique.
          \n Si `ignore_inoutputs` est True, les noeuds d'input et d'output ne seront
          pas pris en compte.
          \n A ne pas trop utiliser (inefficace)"""
        res = list[list[int]]()
        nodes_ids = list[int]()
        for nid in self.get_nodes_ids():
            if not ignore_inoutputs or not (nid in self.get_input_ids() or nid in self.get_outputs_ids()):
                nodes_ids.append(nid)
        while len(nodes_ids) > 0:
            tmp = list[int]()
            for nid in nodes_ids:
                racine = True
                for pid in self[nid].get_parents():
                    if pid in nodes_ids:
                        racine = False
                        break
                if racine:
                    tmp.append(nid)
            if len(tmp) == 0 and len(nodes_ids) > 0:
                raise ValueError("Le graphe est cyclique")
            else:
                res.append(tmp)
                for nid in tmp:
                    nodes_ids.remove(nid)
        return res


    def longest_path(self, src:int, tgt:int)-> tuple[int,list[int]]:
        """
        Renvoie un couple contenant un entier et une liste d'ids de noeuds. 
        Le chemin le plus long étant contenu dans la liste et la distance étant l'entier.\n
        Fonctionne uniquement si le target est plus haut que la source, sinon ne renvoie rien
        `src`:int (source)
        `tgt`:int (target)
        """
        tri = self.tri_topo()
        dist = {src : 0}
        prev = {}
        way = []
        k = -1
        for i in range(len(tri)):
            if src in tri[i]:
                k = i
        for j in range(k+1, len(tri)):  #On parcours le tri topologique
            for w in tri[j]:
                current = self.get_node_by_id(w)
                neighbours = self.get_nodes_by_ids(current.get_parents().keys())
                dist_max = -1
                max_parents = -1
                for n in neighbours:
                    if n.get_id() in dist:
                        if dist[n.get_id()] > dist_max:  #On cherche la distance maximale d'un parent du noeud courant
                            dist_max = dist[n.get_id()]
                            max_parents = n.get_id()
                            dist[w] = dist_max + 1
                            prev[w] = max_parents
                if w==tgt:                               #On a trouvé la cible
                    parkour = tgt
                    while parkour != src:
                        way.insert(0, parkour)
                        parkour = prev[parkour]
                    way.insert(0,src)
                    return dist[tgt], way

    def fusion_nodes(self, id1, id2):
            """
            Fonction qui fusionne deux noeuds\n
            :param id1: l'id du premier noeud à fusionner\n
            :param id2:  l'id du deuxieme noeud à fusionner\n
            :return: rien
            """
            n1 = self.get_node_by_id(id1)
            n2 = self.get_node_by_id(id2)
            new_label = n1.get_label()
            new_parents = dict(n1.get_parents())
            new_kids = dict(n1.get_children())

            for j in n2.get_parents():
                if j in new_parents:
                    new_parents[j] = max(new_parents[j], n2.get_parents()[j])
                else:
                    new_parents[j] = dict(n2.get_parents())[j]
            for j in n2.get_children():
                if j in new_kids:
                    new_kids[j] = max(new_kids[j], n2.get_children()[j])
                else:
                    new_kids[j] = n2.get_children()[j]

            self.add_node(new_label, new_parents, new_kids)
            self.remove_node_by_id(id1)
            self.remove_node_by_id(id2)




    def profondeur(self, id:int)->int:
        """Renvoie la profondeur du noeud donné en paramètre.
        \nRetourne -1 si le noeud n'est pas présent dans le graphe
        \n`id`:int
        """
        p=-1
        topo = self.tri_topo()
        for l in topo:
            p+=1
            if id in l:
              return p
        return -1        


