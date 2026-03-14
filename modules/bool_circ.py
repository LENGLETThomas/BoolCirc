# #from more_itertools.more import circular_shifts

from modules.open_digraph import *
from random import randint

class Bool_circ (Open_digraph):

    def __init__(self, g):
        if isinstance(g, Open_digraph):
            #def __init__(self, inputs : list[int], outputs : list[int], nodes : Iterable[Node]):
            super().__init__(g.inputs, g.outputs, g.get_nodes())
        else:
            raise ValueError("g n'est pas un open_diagraph")
        # if not(self.is_well_formed()):
        #     raise ValueError("Le circuit n'est pas bien formé")

    @classmethod
    def from_formule(cls, args :list[str])-> tuple[Self, list[str]]:
        """
        Renvoie un circuit booléen à partir d'une ou plusieurs formules ainsi que la liste
        des noms de variable dont l'ordre correspond à celui des
        inputs. Les xn doivent bien être TOUJOURS entouré de parenthèses\n
        `exemple d'une formule`: "((x0)&((x1)&(x2)))|((x1)&(~(x2)))"\n
        `args`: list[string]
        """
        graphes : list[Open_digraph]= []
        for formule in args:
            g = Open_digraph.empty()
            g.add_node('', {}, {})
            g.add_output_node(0)
            current_node = 0
            s2 = ''
            inputs=[]
            remove = []
            
            #print(g)
            for c in formule:
                id_s2_in = -1
                id_s2_real = -1
                children_s2 = {}

                if c == '(':
                    if len(s2)>1 and s2[len(s2)-1].isnumeric():
                        if not(s2 in inputs):
                            inputs.append(s2)
                        #s2 = ''

                    g[current_node].set_label(g[current_node].get_label() + s2)
                    nid = g.add_node('', {}, {})
                    g.add_edge(nid, current_node)
                    current_node = nid
                    s2 = ''

                elif c == ')':
                    if len(s2)>1 and s2[len(s2)-1].isnumeric():
                        if not(s2 in inputs):
                            inputs.append(s2)
                            g.add_input_id(current_node)
                            #print(g)
                        else:
                            id_s2_in = inputs.index(s2) #on récupère la place du noeud s2 dans les inputs
                            id_s2_real = g.get_input_ids()[id_s2_in] #on récupère son id dans la liste des inputs
                            children_s2 = g[id_s2_real].get_children() #on récupère les enfants qu'il avait déjà
                        
                        #s2 = ''
                        
                    
                    g[current_node].set_label(g[current_node].get_label() + s2)
                    if(id_s2_real>0):
                        for c,m in children_s2.items():
                            g[current_node].add_child_id(c,m)
                            g[c].add_parent_id(current_node,m)
                        remove.append(id_s2_real)
                        g.add_input_id(current_node)
                    current_node = list(g[current_node].get_children().keys())[0]
                    s2 = ''

                else :
                    s2 = s2 + c
            g.remove_nodes_by_id(remove)
            graphes.append(g)  

        thegraphe = Open_digraph.empty()
        for gr in graphes:
            #print(gr)
            thegraphe.iparallel(gr)

        okidoki = False
        while(not okidoki):
            tgin = thegraphe.get_input_ids().copy()
            okidoki = True
            for i in tgin:
                #print(i)
                if(i not in thegraphe.get_input_ids()):
                    continue
                tgin2 = thegraphe.get_input_ids().copy()
                for i2 in tgin2:
                    #=)àprint("i2 : "+ str(i2))
                    if(i2 not in thegraphe.get_input_ids()):
                        continue
                    if (i!=i2 and thegraphe[i].get_label() == thegraphe[i2].get_label()):
                        #print(thegraphe)
                            #print(i)
                            #print(i2)
                        thegraphe.fusion_nodes(i, i2)    #si un noeud existe déja, on le fusionne avec celui présent dans le graphe final
                        noeuds = thegraphe.get_nodes_ids() #on récup dernier noeud créer par la fusion
                        thegraphe.add_input_id(noeuds[-1])

                            #print(tgin)
                        okidoki = False
                        break                            
        #print(thegraphe.get_input_ids())
        tous_inputs= []
        tginids = thegraphe.get_input_ids().copy()
        for id in tginids:
            #print("id : "+ str(id))
            tous_inputs.append(thegraphe[id].get_label())
            thegraphe[id].set_label("") #on enlève tous les labels
            thegraphe.add_input_node(id)
            thegraphe.inputs.remove(id)
            #print(thegraphe)
        return thegraphe, tous_inputs 

    @classmethod
    def random(cls, n : int, nbInputs:(int | None) = None, nbOutputs:(int | None) = None, path=None):
        """ Genere un circuit booleen aleatoire a n noeuds
        On suppose le nb d'entrees / sorties >= 1 """
        # variables utiles
        ops_unaires = ['~']
        ops_binaires = ['&', '|', '^']
        # creation du graphe
        g = super().random(n, 1, 0, 0, "dag")
        if path != None:    # debug
            g.save_as_dot_file(path)
            print("\n", path)
            print(g.adjacency_matrix())
        # ajout parents / enfants
        for nid in g.get_nodes_ids():
            if g[nid].get_parents() == {}:
                g.add_input_node(nid)
            if g[nid].get_children() == {}:
                g.add_output_node(nid)
        # gestion nb parents / enfants
        if nbInputs != None:
            nidsPrincipaux = [nid for nid in g.get_nodes_ids() if nid not in g.get_input_ids() and nid not in g.get_outputs_ids()]
            while len(g.get_input_ids()) < nbInputs:
                g.add_input_node(nidsPrincipaux[randint(0, len(nidsPrincipaux)-1)])
            while len(g.get_input_ids()) > nbInputs:    # stp python me decoit pas
                nid1 = g.get_input_ids()[randint(0, len(g.get_input_ids())-1)]
                g.inputs.remove(nid1)
                nid2 = g.get_input_ids()[randint(0, len(g.get_input_ids())-1)]
                g.inputs.remove(nid2)
                g.add_node(children={nid1 : 1, nid2 : 1}, input=True)
        if nbOutputs != None:
            nidsPrincipaux = [nid for nid in g.get_nodes_ids() if nid not in g.get_input_ids() and nid not in g.get_outputs_ids()]
            while len(g.get_outputs_ids()) < nbOutputs:
                g.add_output_node(nidsPrincipaux[randint(0, len(nidsPrincipaux)-1)])
            while len(g.get_outputs_ids()) > nbOutputs:    # stp python me decoit pas
                nid1 = g.get_outputs_ids()[randint(0, len(g.get_input_ids())-1)]
                g.outputs.remove(nid1)
                nid2 = g.get_outputs_ids()[randint(0, len(g.get_input_ids())-1)]
                g.outputs.remove(nid2)
                g.add_node(children={nid1 : 1, nid2 : 1}, output=True)
        # gestion des noeuds
        for nid in g.get_nodes_ids():   # attention si on modifie les nodes ids
            nbp = sum(g[nid].get_parents().values())
            nbc = sum(g[nid].get_children().values())
            if nbp == 1 and nbc == 1:
                # noeud unaire
                g[nid].set_label(ops_unaires[randint(0, len(ops_unaires)-1)])
            elif nbp == 1 and nbc > 1:
                pass   # noeud de copie
            elif nbp > 1 and nbc == 1:  # nbp == 2
                # noeud binaire
                g[nid].set_label(ops_binaires[randint(0, len(ops_binaires)-1)])
            elif nbp > 1 and nbc > 1:   # nbp == 2
                # noeud binaire + copie
                g[nid].set_label(ops_binaires[randint(0, len(ops_binaires)-1)])
                ncpid = g.add_node('', {nid : 1}, g[nid].get_children())
                g[nid].set_children({ncpid : 1})
                # c'est tout je pense?
        return Bool_circ(g)

    def is_well_formed(self, checkGraphe=False) -> bool:
        """
        Vérifie les conditions suivantes:
        - Le graphe est acyclique
        - Un nœud de copie doit avoir exactement une seule entrée.
        - Une porte ET, OU, ou XOR doit avoir exactement une sortie.
        - Une porte NON doit avoir exactement une entrée et une sortie.
        :return: boolean
        """
        if checkGraphe and not super().is_well_formed():
            print("Le graphe n'est pas well formed")
            return False
        # if self.is_cyclic():
        #    print("Le graphe est cyclique")
        #    return False
        for n in self.get_nodes():
            lab = n.get_label()
            if lab == "":
                    if n.indegree() > 1:
                        print("Noeud de copie a un degres entrant diffférent de 1")
                        return False
            elif lab == "|" or lab == "&" or lab == '^':
                    if n.outdegree() != 1:
                        print("Noeud OU ou ET a un degres sortant diffférent de 1")
                        return False
            elif lab == "~":
                    if (n.indegree() != 1) or (n.outdegree() != 1):
                        print("Noeud negation a le mauvais nb d'entrees")
                        return False
            elif lab == "0" or lab == "1":
                    if (n.indegree() != 0 or n.outdegree() != 1):
                        print("Constante 0 ou 1 mal placee")
                        return False
        return True
    
    def eval_noeud(self, nid : int) -> bool:
        """ Effectue une etape de l'evaluation du noeud d'id nid si possible \n
        Sous-fonction de evaluate, eviter de l'utiliser seule."""
        if not self.is_well_formed():
            print("Attention! Evaluation d'un graphe non well formed")
        n = self[nid]
        l = n.get_label()
        if l == "" and n.indegree() == 1:
            parent = self[list(n.get_parents().keys())[0]]
            if (parent.get_label() == "0" or parent.get_label() == "1") and parent.indegree() == 0:
                for childid in n.get_children().keys():
                    newnid = self.add_node(label=parent.get_label())
                    for i in range(n.get_children()[childid]):
                        self.add_edge(newnid, childid)
                self.remove_node_by_id(parent.get_id())
                self.remove_node_by_id(nid)
                print("Simpli copie")
                return True
        elif l == "~" and n.indegree() == 1:
            parent = self[list(n.get_parents().keys())[0]]
            if parent.indegree() == 0:
                if parent.get_label() == "0":
                    n.set_label("1")
                elif parent.get_label() == "1":
                    n.set_label("0")
                else:
                    return False
                self.remove_node_by_id(parent.get_id())
                print("Simpli non")
                return True
        elif l == "&":
            if n.indegree() == 0:
                n.set_label("1")
                return True
            else :
                parent = self[list(n.get_parents().keys())[0]]  # on suppose que tous les noeuds ont des valeurs
                if parent.indegree() == 0:
                    if parent.get_label() == "0":
                        self.add_edge(parent.get_id(), list(n.get_children().keys())[0])   # On suppose que n a un seul enfant!
                        self.remove_parallel_edges(parent.get_id(), nid)
                        for parentid in n.get_parents().keys():
                            newid = self.add_node("")
                            self.add_edge(parentid, newid)
                        self.remove_node_by_id(nid)
                        print("Simpli et")
                        return True
                    elif parent.get_label() == "1":
                        self.remove_node_by_id(parent.get_id())
                        print("Simpli et")
                        return True
        elif l == "|":
            if n.indegree() == 0:
                n.set_label("0")
                return True
            else :
                parent = self[list(n.get_parents().keys())[0]]  # on suppose que tous les noeuds ont des valeurs
                if parent.indegree() == 0:
                    if parent.get_label() == "1":
                        self.add_edge(parent.get_id(), list(n.get_children().keys())[0])   # On suppose que n a un seul enfant!
                        self.remove_parallel_edges(parent.get_id(), nid)
                        for parentid in n.get_parents().keys():
                            newid = self.add_node("")
                            self.add_edge(parentid, newid)
                        self.remove_node_by_id(nid)
                        print("Simpli ou")
                        return True
                    elif parent.get_label() == "0":
                        self.remove_node_by_id(parent.get_id())
                        print("Simpli ou")
                        return True
        elif l == "^":
            if n.indegree() == 0:
                n.set_label("0")
                print("Simpli xor")
                return True
            else:
                parent = self[list(n.get_parents().keys())[0]]  # on suppose que tous les noeuds ont des valeurs
                if parent.indegree() == 0:
                    if parent.get_label() == "1":
                        self.remove_node_by_id(parent.get_id())
                        newnid = self.add_node("~")
                        childid = list(n.get_children().keys())[0]
                        self.remove_parallel_edges(nid, childid)
                        self.add_edge(nid, newnid)
                        self.add_edge(newnid, childid)  # on suppose enfant unique
                        print("Simpli xor")
                        return True
                    elif parent.get_label() == "0":
                        self.remove_node_by_id(parent.get_id())
                        print("Simpli xor")
                        return True
        return False
    

    def evaluate(self, maxLoops = 1000):
        """ Simplifie le graphe au maximum en evaluant ses noeuds tant que possible.
        Toutes les variables sont supposees instanciees (les inputs sont a 0 ou 1)"""
        nids = self.get_nodes_ids().copy()
        for nid in nids:
            lab = self[nid].get_label()
            if lab == "0" or lab == "1":
                for childid in self[nid].get_children().keys():
                    newnid = self.add_node(lab)
                    for i in range(self[nid].get_children()[childid]):
                        self.add_edge(newnid, childid)
                self.remove_node_by_id(nid)
        self.save_as_dot_file("saves/tests/eval_tmp.dot")
        print(self)
        toutOk = False
        while not toutOk and maxLoops > 0:
            maxLoops -= 1
            toutOk = True
            for nid in self.get_nodes_ids():
                # print(nid, ":", self[nid].indegree())
                if (self[nid].indegree() == 0 and self[nid].outdegree() >= 1):  # on suppose co-feuille 0 ou 1 a un fils
                    print("Co-feuille trouvee:", nid, ", val =", self[nid].get_label())
                    aRegarder = True
                    if self[nid].get_label() not in ["|", "&", "^"]:
                        for childid in self[nid].get_children().keys(): # normalement
                            if (childid in self.get_outputs_ids()):
                                aRegarder = False
                                break
                    if aRegarder:
                        l = self[nid].get_label()
                        nid2 = nid
                        if l == "0" or l == "1":
                            nid2 = list(self[nid].get_children().keys())[0]
                        print(">> Eval noeud", nid2, "val =", self[nid2].get_label(), type(l))
                        if self.eval_noeud(nid2):
                            print("ok")
                            toutOk = False
                            break  
                

    def simplifie_noeud(self, nid : int) -> bool:
        """ Effectue une etape de la simplification du noeud d'id nid si possible \n
        Sous-fonction de simplifie, eviter de l'utiliser seule."""
        if not self.is_well_formed():
            print("Attention! Evaluation d'un graphe non well formed")
            self.save_as_dot_file("saves/tests/simpl_err.dot")
            raise RuntimeError("bop")
        n = self[nid]
        l = n.get_label()
        if l == "^":
            for parentid in n.get_parents().keys():
                plab = self[parentid].get_label()
                if plab == "^":
                    for pparentid in self[parentid].get_parents().keys():
                        for i in range(self[parentid].get_parents()[pparentid]):
                            self.add_edge(pparentid, nid)
                    self.remove_node_by_id(parentid)
                    return True
                elif plab == "" and n.get_parents()[parentid] > 1:
                    m = n.get_parents()[parentid]
                    self.remove_parallel_edges(parentid, nid)
                    if m % 2 == 1:
                        self.add_edge(parentid, nid)
                    return True
                elif plab == "~" and self[parentid].indegree() == 1:
                    self.add_edge(list(self[parentid].get_parents().keys())[0], nid)
                    self.remove_edge(list(self[parentid].get_parents().keys())[0], parentid)
                    self.remove_edge(parentid, nid)
                    self.add_edge(parentid, list(n.get_children().keys())[0])   # on suppose n a bien un fils
                    self.remove_edge(nid, list(n.get_children().keys())[0])
                    self.add_edge(nid, parentid)
                    return True
        elif l == "":
            if n.outdegree() == 0 and n.indegree() == 1:
                parentid = list(n.get_parents().keys())[0]
                self.remove_node_by_id(nid)
                for pparentid in self[parentid].get_parents().keys():
                    newid = self.add_node("")
                    self.add_edge(pparentid, newid)
                self.remove_node_by_id(parentid)
                return True
            for parentid in n.get_parents().keys():
                plab = self[parentid].get_label()
                if plab == "" and self[parentid].indegree() == 1:
                    self.add_edge(list(self[parentid].get_parents().keys())[0], nid)
                    for cousinid in self[parentid].get_children().keys():
                        if cousinid != nid:
                            for i in range(self[parentid].get_children()[cousinid]):
                                self.add_edge(nid, cousinid)
                    self.remove_node_by_id(parentid)
                    return True
                elif plab == "~":
                    self.add_edge(list(self[parentid].get_parents().keys())[0], nid)
                    self.remove_node_by_id(parentid)
                    childrenids = list(n.get_children().keys())
                    for childid in childrenids:
                        newid = self.add_node("~")
                        m = n.get_children()[childid]
                        self.remove_parallel_edges(nid, childid)
                        for i in range(m):
                            self.add_edge(nid, newid)
                            self.add_edge(newid, childid)
                    return True
        elif l == "~":
            parentid = list(n.get_parents().keys())[0]
            if self[parentid].get_label() == "~":
                self.add_edge(list(self[parentid].get_parents().keys())[0], list(self[nid].get_children().keys())[0])
                self.remove_node_by_id(nid)
                self.remove_node_by_id(parentid)
                return True
        return False
    
    def simplifie(self, maxLoops = 200):
        """ Simplifie le graphe au maximum en simplifiant les xor, copies et non"""
        nids = self.get_nodes_ids().copy()
        for nid in nids:
            lab = self[nid].get_label()
            if lab == "0" or lab == "1":
                for childid in self[nid].get_children().keys():
                    newnid = self.add_node(lab)
                    for i in range(self[nid].get_children()[childid]):
                        self.add_edge(newnid, childid)
                self.remove_node_by_id(nid)
        print(self)
        self.save_as_dot_file("saves/tests/simpl_tmp.dot")
        toutOk = False
        while not toutOk and maxLoops > 0:
            maxLoops -= 1
            toutOk = True
            for nid in self.get_nodes_ids():
                # print(nid, ":", self[nid].indegree())
                if (nid not in self.get_input_ids() and nid not in self.get_outputs_ids()):
                    print("Noeud trouve:", nid, ", val =", self[nid].get_label())
                    aRegarder = True
                    if self[nid].get_label() not in ["|", "&", "^"]:
                        for childid in self[nid].get_children().keys(): # normalement
                            if (childid in self.get_outputs_ids()):
                                aRegarder = False
                                break
                    if aRegarder:
                        l = self[nid].get_label()
                        nid2 = nid
                        if l == "0" or l == "1":
                            nid2 = list(self[nid].get_children().keys())[0]
                        print(">> Simpl noeud", nid2, "val =", self[nid2].get_label(), type(l))
                        if self.simplifie_noeud(nid2):
                            print("simpl")
                            toutOk = False
                            break  
                        elif self.eval_noeud(nid2):
                            print("eval")
                            toutOk = False
                            break  

    @classmethod
    def circ_of_int(cls, n:int, size=8):
        """
        Fonction qui renvoie le circuit booléen représentant l'entier n en binaire sur size bits
        Exemple: n=11, size=8 renvoie le circuit 0 0 0 0 1 0 1 1
        :param n: int
        :param size: int (valeur de base = 8)
        :return: boolCirc
        """
        circ = Bool_circ(Open_digraph([],[],[]))
        repBin =  bin(n)[2:]
        if len(repBin) > size:
            raise Exception(f"Nombre trop grand pour être stocké sur {size} bits")
        for i in range(size-1, -1, -1):
            if i < len(repBin):
                circ.add_node(repBin[len(repBin)-i-1],{},{})
            else:
                circ.add_node(0, {}, {})

        return circ

    #---------------------Adder-----------------------#

    def adder0(self, bit1 : str, bit2 : str, r : str):
        """
        Renoive un adder0 qui additionne les deux bits passés en parametre
        :param bit1: int
        :param bit2: int
        :param r: int (la retenue)
        :return: Bool_Circ
        """

        #les 4 noeuds de copie
        c1 = Node(0,str(bit1),{},{4:1, 6:1})
        c2 = Node(1, str(bit2), {}, {4:1, 6:1})
        c3 = Node(2, '', {4:1}, {7:1, 5:1})
        c4 = Node(3, str(r), {}, {7:1, 5:1})

        #Les deux noeuds xor
        x1 = Node(4, '^', {0:1, 1:1}, {2:1})
        x2 = Node(5, '^', {2:1, 3:1}, {10:1})

        #Les deux noeuds and
        a1 = Node(6, '&', {0:1, 1:1}, {8:1})
        a2 = Node(7, '&', {2:1, 3:1}, {8:1})

        #le noeud or
        o1 = Node(8, '|', {6:1, 7:1}, {9:1})

        #les outputs
        carry = Node(9, '', {8:1}, {})
        res = Node(10, '', {5:1}, {})

        return Bool_circ(Open_digraph([0,1,3], [9,10], [c1,c2,c3,c4,x1,x2,a1,a2,o1,res,carry])), c4, res, carry


    def adder2n(self, reg1 : str, reg2:str, c:str):
        """
        Renvoie un adder qui additionne reg1, reg2.
        reg1 et reg2 sont passé en string pour des facilités implementation, on les suppose de même taille
        :param reg1: string
        :param reg2: string
        :param    c: int
        :return    : (BoolCirc,
        """
        if len(reg1) == 1:
            tmp, ci, res, cout = self.adder0(reg1[0], reg2[0], "")
            return tmp, [ci], [res], [cout]

        #On sépare le bit de poid faible du reste:
        reg1_faible = reg1[-1]
        reg2_faible = reg2[-1]
        reg1_deb = reg1[:-1]
        reg2_deb = reg2[:-1]

        #On construit l'adder0 associé à ces bits
        tmp_adder0, ci, res, cout = self.adder0(reg1_faible, reg2_faible, c)

        #Appel récursif sur le reste des bits non traités, on transmet la retenue
        adder_reccu, c_input, sum0, c_out = self.adder2n(reg1_deb, reg2_deb, "")

        #on fusionne
        tmp_adder0.iparallel(adder_reccu)

        tmp_adder0.add_edge(cout.get_id(), c_input[-1].get_id())
        c_input.append(ci)
        c_out.append(cout)
        sum0.append(res)

        for i in c_out[1:]:
            tmp_adder0.remove_output_id(i.get_id())
            c_out.remove(i)

        for i in c_input[:-1]:
            tmp_adder0.remove_input_id(i.get_id())
            c_input.remove(i)

        return tmp_adder0, c_input, sum0, c_out


    @classmethod
    def get_res_adder(cls,reg1, reg2, r):
        a = Bool_circ(Open_digraph.empty()).adder2n(reg1, reg2, r)[0]
        accu = ""
        a.evaluate()
        #a.save_as_dot_file("test.dot")
        out = a.get_nodes_by_ids(a.get_outputs_ids())
        out.sort(key=lambda x : x.get_id())
        carry = out[0]
        res = out[1:]
        carry = a.get_node_by_id(list(carry.get_parents().keys())[0])
        for i in res:
            accu = accu + a.get_node_by_id(list(i.get_parents().keys())[0]).get_label()
        print("Le resultat de la somme est: " + accu + " le retenue est : " + carry.get_label())
        return carry.get_label(), accu
        return tmp_adder0, c_input, sum0
  
    @classmethod
    def encodeur(cls):
        """
        Renvoie le cicuit booléen qui implémente l'encodeur ainsi que le label
        des inputs dans l'ordre.

        """
        enco, enco_inputs = Bool_circ.from_formule(["(x0)^(x1)(x3)","(x0)^(x2)(x3)","(x1)^(x2)(x3)"])
        #print(enco_inputs)
        #print(enco)
        for i in enco.get_input_ids():
            e = list(enco[i].get_children().keys())
            
            o = enco.add_node(parents={e[0]:1},output=True)

        return Bool_circ(enco), enco_inputs
        
        
    @classmethod
    def decodeur(cls)->Self:
        """
        Renvoie le decodeur
        """

        g = Open_digraph(  inputs = [20, 21, 22, 23, 28, 29, 30],
            outputs = [32, 36, 43, 48],
            nodes = [ Node(10, "^", {15:1, 16:1, 19:1, 28:1}, {37:1}),
                Node(5, "^", {15:1, 18:1, 19:1, 29:1}, {38:1}),
                Node(0, "^", {16:1, 18:1, 19:1, 30:1}, {39:1}),
                Node(15, "", {20:1}, {10:1, 5:1, 31:1}),
                Node(16, "", {21:1}, {10:1, 0:1, 35:1}),
                Node(18, "", {22:1}, {5:1, 0:1, 42:1}),
                Node(19, "", {23:1}, {0:1, 10:1, 5:1, 46:1}),
                Node(20, "", {}, {15:1}),
                Node(21, "", {}, {16:1}),
                Node(22, "", {}, {18:1}),
                Node(23, "", {}, {19:1}),
                Node(28, "", {}, {10:1}),
                Node(29, "", {}, {5:1}),
                Node(30, "", {}, {0:1}),

                Node(31, "^", {15:1,33:1}, {32:1}),
                Node(32, "", {31:1}, {}),
                Node(33, "&", {34:1, 37:1, 38:1}, {31:1}),
                Node(34, "~", {39:1}, {33:1}),
                Node(35, "^", {40:1, 16:1}, {36:1}),
                Node(36, "", {35:1}, {}),
                Node(40, "&", {41:1, 37:1, 39:1}, {35:1}),
                Node(41, "~", {38:1}, {40:1}),
                Node(42, "^", {44:1, 18:1}, {43:1}),
                Node(43, "", {42:1}, {}),
                Node(44, "&", {45:1, 38:1, 39:1}, {42:1}),
                Node(45, "~", {37:1}, {44:1}),
                Node(46, "^", {47:1, 19:1}, {48:1}), #///////////////////////
                Node(48, "", {46:1}, {}),
                Node(47, "&", {37:1, 38:1, 39:1}, {46:1}),
                Node(37, "", {10:1}, {33:1, 40:1, 45:1, 47:1}),
                Node(38, "", {5:1}, {41:1, 44:1, 33:1, 47:1}),
                Node(39, "", {0:1}, {34:1, 40:1, 44:1, 47:1})
                ])
    
        print(g.is_well_formed())
        return Bool_circ(g)


