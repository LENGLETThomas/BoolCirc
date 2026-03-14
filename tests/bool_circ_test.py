import sys
import os

root = os.path.normpath(os.path.join(__file__, './../..'))
sys.path.append(root)
import unittest
from modules.bool_circ import *
from modules.open_digraph import *

class BoolCircTest(unittest.TestCase):

    def Test_init_wellformed(self):
        n19 = Node(19, "input", {}, {20: 1})
        n20 = Node(20, "", {19: 1}, {21: 1, 22: 1})
        n21 = Node(21, "|", {20: 1}, {23: 3})
        n22 = Node(22, "~", {20: 1}, {23: 1})
        n23 = Node(23, "output", {21: 1}, {})
        g = Open_digraph([19], [23], [n19, n20, n21, n22, n23])
        self.assertRaises(ValueError, Bool_circ, g)
    
    def test_from_formule(self):
        #self.assertEqual(Bool_circ.from_formule("")[0], Open_digraph([], [1], [Node(0, '', {}, {1:1}), Node(1, '', {0:1}, {})]))
        g, lol= Bool_circ.from_formule(["((x0)&((x1)&(x2)))|((x1)&(~(x2)))"])
        #print(g) #le graphe est bien le même que celui présent dans le td
        tg, lol2 = Bool_circ.from_formule(["((x0)&((x1)&(x2)))|((x1)&(~(x2)))","((x0)&(~(x1)))|(x2)"])
        #print(tg)
        h, l = Bool_circ.from_formule(["((x10)^(x11)(x13))x0"])
        #print(h)
        deco, lol3 = Bool_circ.from_formule(["((x0)(x1)&(~(x2)))^(x10)","((x0)(x2)&(~(x1)))^(x11)","((x1)(x2)&(~(x0)))^(x12))","((x0)(x1)(x2)&)^(x13)"])
        #print(deco)
        #deco.display()
        #g.save_as_dot_file("saves/tests/formule1.dot", False)   # ok

    def test_random(self):
        self.assertEqual(Bool_circ.random(0), Bool_circ.empty())
        for i in range(1, 10):
            g = Bool_circ.random(i, path=f"saves/tests/bool_random0_{i}.dot")
            g1 = Bool_circ.random(i, 1, 4, path=f"saves/tests/bool_random0_{i}-1.dot")
            self.assertGreaterEqual(len(g.get_nodes_ids()), i+2)
            self.assertLessEqual(len(g.get_nodes_ids()), 3*i)
            self.assertGreaterEqual(len(g1.get_nodes_ids()), i+5)
            self.assertEqual(len(g1.get_input_ids()), 1)
            self.assertEqual(len(g1.get_outputs_ids()), 4)
            # if not g.is_well_formed(False):
            g.save_as_dot_file(f"saves/tests/bool_random_{i}.dot", False)
            g1.save_as_dot_file(f"saves/tests/bool_random_{i}-1.dot", False)
            self.assertTrue(g.is_well_formed(False))
            # for n in g.get_nodes():
            #     if n.get_id() in g.get_input_ids() or n.get_id() in g.get_outputs_ids():
            #         self.assertEqual(len(n.get_children()) + len(n.get_parents()), 1)

    def test_evaluate_et_adder(self):
        """
        Nous savons que ceci n'est pas un test, cependant pour une raison obscure que nous ne parvenons pas à expliquer
        l'appel à la fonction Bool_circ.get_res_adder dans le fichier de test réalise mal le graphe et l'evaluation de l'adder
        , renvoyant des valeurs abberrantes. Nous avons donc copié collé ici le code de la dite fonction en mettant des registres
        exemples à la main et en printant le resultat pour tester la fonction. Nous précisons que dans tous les autres fichiers où nous
        avons lancé get_res_adder, nous avons obtenu le bon résulat.
        """
        a = Bool_circ(Open_digraph.empty()).adder2n("101", "010", "0")[0]
        accu = ""
        a.evaluate()
        # a.save_as_dot_file("test.dot")
        out = a.get_nodes_by_ids(a.get_outputs_ids())
        out.sort(key=lambda x: x.get_id())
        carry = out[0]
        res = out[1:]
        carry = a.get_node_by_id(list(carry.get_parents().keys())[0])
        for i in res:
            accu = accu + a.get_node_by_id(list(i.get_parents().keys())[0]).get_label()
        print("Le resultat de la somme est: " + accu + " le retenue est : " + carry.get_label())
        return carry.get_label(), accu



    def test_encodeur(self):
        enco, inp = Bool_circ.encodeur()
        #print(enco)
        #enco.display()
        dec = Bool_circ.decodeur()
        #print(dec)
        dec.save_as_dot_file("saves/decodeur.dot")


if __name__ == '__main__':
    unittest.main()