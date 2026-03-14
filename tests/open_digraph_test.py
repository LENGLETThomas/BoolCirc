import sys
import os
root = os.path.normpath(os.path.join(__file__, './../..'))
sys.path.append(root)
import unittest
from random import randint
from modules.open_digraph import *

class OpenDigraphTest(unittest.TestCase):

    def test_init_Node(self):
        n0 = Node(0, 'i', {}, {1:1})
        self.assertEqual(n0.id, 0)
        self.assertEqual(n0.label, 'i')
        self.assertEqual(n0.parents, {})
        self.assertEqual(n0.children, {1:1})
        self.assertIsInstance(n0, Node)


    def test_init_open (self):
        n0 = Node(0, 'i', {}, {1:1})
        n1 = Node(1, 'i', {2:1}, {4: 1})
        digraph = Open_digraph([1,2,3], [13,24,35], [n0 ,n1])
        self.assertIsInstance(digraph, Open_digraph)
        self.assertEqual(digraph.inputs, [1,2,3])
        self.assertEqual(digraph.outputs, [13, 24, 35])
        assert(digraph.nodes == {0 : n0,
                                 1 : n1})
    
    def test_copy_node(self):
        n0 = Node(0, 'i', {}, {1:1})
        n1 = Node(1, 'j', {2:1}, {4: 1})
        n0c = n0.copy()
        n1c = n1.copy()
        self.assertEqual(n0, n0c)
        self.assertEqual(n1, n1c)
        self.assertEqual(n0.copy(), n0.copy())
        self.assertEqual(n1, n1c.copy())
        self.assertIsNot(n0, n0c)
        self.assertIsNot(n0.parents, n0c.parents)
        self.assertIsNot(n0.children, n0c.children)
        n0.id = 2
        n1.children[4] = 2
        self.assertNotEqual(n0, n0c)
        self.assertNotEqual(n1, n1c)
    
    def test_copy_graph(self):
        n0 = Node(0, 'i', {}, {1:1})
        n1 = Node(1, 'j', {0:1}, {4:1})
        g0 = Open_digraph.empty()
        g1 = Open_digraph([0], [1], [n0, n1])
        inodes = [Node(i, str(i), {}, {j+5:1 for j in range(5)}) for i in range(5)]
        onodes = [Node(i, str(i), {j-5:1 for j in range(5, 10)}, {}) for i in range(5, 10)]
        g2 = Open_digraph(list(range(5)), list(range(5, 10)), inodes + onodes)
        g0c = g0.copy()
        g1c = g1.copy()
        g2c = g2.copy()
        self.assertEqual(g0, g0c)
        self.assertEqual(g1, g1c)
        self.assertEqual(g2, g2c)
        self.assertEqual(g1.copy(), g1.copy())
        self.assertEqual(g2, g2c.copy())
        self.assertIsNot(g1, g1c)
        self.assertIsNot(g1.inputs, g1c.inputs)
        self.assertIsNot(g1.outputs, g1c.outputs)
        self.assertIsNot(g1.nodes, g1c.nodes)
        for i in range(len(g2.nodes)):
            self.assertIsNot(g2.nodes[i], g2c.nodes[i])
        g0.outputs.append(0)
        g1.nodes[0] = Node(42, 'n', {}, {})
        self.assertNotEqual(g0, g0c)
        self.assertNotEqual(g1, g1c)

    def test_setters(self):
        n1 = Node(1, 'j', {0:1}, {4:1})
        n0 = Node(0, 'i', {}, {1: 1})
        g1 = Open_digraph([0], [1], [n0, n1])

        self.assertEqual(n1.get_id(), 1)
        self.assertEqual(n1.get_label(), "j")
        self.assertEqual(n1.get_parents(), {0:1})
        self.assertEqual(n1.get_children(), {4:1})

        self.assertEqual(g1.get_nodes(), [n0, n1])
        self.assertEqual(g1.get_outputs_ids(), [1])
        self.assertEqual(g1.get_input_ids(), [0])
        self.assertEqual(g1.get_id_node_map(), {0 : n0, 1 : n1})
        self.assertEqual(g1.get_node_by_id(1), n1)
        self.assertEqual(g1.get_nodes_ids(), [0,1])
        self.assertEqual(g1.get_nodes_by_ids([0,1]), [n0, n1])


    def test_getters(self):
        n1 = Node(1, 'j', {0:1}, {4:1})
        n0 = Node(0, 'i', {}, {1: 1})
        g1 = Open_digraph([0], [1], [n0, n1])

        n1.set_id(3)
        n1.set_label("test")
        n1.set_parents({34 : 2, 56 : 4})
        self.assertEqual(n1.get_parents(), {34: 2, 56: 4})
        n1.set_children({5 : 3, 6 : 7})
        self.assertEqual(n1.get_children(), {5: 3, 6: 7})
        n1.add_child_id(5, 1)
        self.assertEqual(n1.get_children(), {5: 4, 6: 7})
        n1.add_parent_id(34, 1)
        self.assertEqual(n1.get_parents(), {34: 3, 56: 4})

        self.assertEqual(n1.get_id(), 3)
        self.assertEqual(n1.get_label(), "test")

        g1.set_inputs([1,3])
        g1.set_outputs([45,67])
        self.assertEqual(g1.get_input_ids(), [1, 3])
        self.assertEqual(g1.get_outputs_ids(), [45, 67])

        # g1.add_input_id(12)
        # g1.add_output_id(21)

        # self.assertEqual(g1.get_input_ids(), [1, 3, 12])
        # self.assertEqual(g1.get_outputs_ids(), [45, 67, 21])

    def test_newid(self):
        n1 = Node(1, 'j', {0: 1}, {4: 1})
        n0 = Node(0, 'i', {}, {1: 1})
        g1 = Open_digraph([0], [1], [n0, n1])

        self.assertEqual(g1.new_id(), 2)

        n2 = Node(345, 'j', {0: 1}, {4: 1})
        g2 = Open_digraph([0], [1], [n0, n1, n2])
        self.assertEqual(g2.new_id(), 346)

        g0 = Open_digraph([0], [1], [])
        self.assertEqual(g0.new_id(), 0)

    def test_addedge(self):
        n1 = Node(1, 'j', {}, {})
        n0 = Node(0, 'i', {}, {})
        g1 = Open_digraph([0], [1], [n0, n1])
        
        g1.add_edge(n1.get_id(), n0.get_id())
        self.assertEqual(n1.children,{0:1})
        self.assertEqual(n0.parents,{1:1})

    def test_addedges(self):
        n1 = Node(1, 'j', {}, {})
        n0 = Node(0, 'i', {}, {})
        n2 = Node(2, 'k', {}, {})
        n3 = Node(3, 'l', {}, {})
        g1 = Open_digraph([0], [1], [n0, n1, n2, n3])
        
        g1.add_edges([(n0.get_id(),n1.get_id()),(n2.get_id(),n3.get_id())])
        self.assertEqual(n0.children,{1:1})
        self.assertEqual(n1.parents,{0:1})
        self.assertEqual(n2.children,{3:1})
        self.assertEqual(n3.parents,{2:1})

        g1.add_edges([(n0.get_id(),n1.get_id()),(n2.get_id(),n3.get_id())])
        self.assertEqual(n0.children,{1:2})
        self.assertEqual(n1.parents,{0:2})
        self.assertEqual(n2.children,{3:2})
        self.assertEqual(n3.parents,{2:2})

    def test_addnode(self):
        g1 = Open_digraph([], [], [])
        self.assertEqual(g1.add_node('a',input=True),0)
        self.assertEqual(g1.get_input_ids(),[0])
        self.assertEqual(g1.get_nodes_ids(),[0])
        self.assertEqual(g1.get_node_by_id(0).children,{})
        self.assertEqual(g1.get_node_by_id(0).parents,{})

        self.assertEqual(g1.add_node('b',{0:2},output=True),1)
        self.assertEqual(g1.get_input_ids(),[0])
        self.assertEqual(g1.get_outputs_ids(),[1])
        self.assertEqual(g1.get_nodes_ids(),[0,1])
        self.assertEqual(g1.get_node_by_id(1).parents,{0:2})
        self.assertEqual(g1.get_node_by_id(1).children,{})

        self.assertEqual(g1.add_node('c',{0:1},{1:3},output=True),2)
        self.assertEqual(g1.get_input_ids(),[0])
        self.assertEqual(g1.get_outputs_ids(),[1,2])
        self.assertEqual(g1.get_nodes_ids(),[0,1,2])
        self.assertEqual(g1.get_node_by_id(2).parents,{0:1})
        self.assertEqual(g1.get_node_by_id(2).children,{1:3})

    def test_remove(self):
        g1 = Open_digraph([], [], [])
        id_n0 = g1.add_node('a',input=True)
        id_n1 = g1.add_node('b',{0:2},output=True)
        id_n2 = g1.add_node('c',{0:2},{1:3},output=True)
        id_n3 = g1.add_node('d',{1:6,0:2},{2:4},input=True)

        n0 = g1.get_node_by_id(id_n0)
        n1 = g1.get_node_by_id(id_n1)
        n2 = g1.get_node_by_id(id_n2)
        n3 = g1.get_node_by_id(id_n3)
        
        n1.remove_parent_once(id_n0)
        self.assertEqual(n1.parents,{0:1,2:3})
        n1.remove_parent_once(id_n0)
        self.assertEqual(n1.parents,{2:3})
        self.assertRaises(RuntimeError, n1.remove_parent_once, id_n0)
        
        n2.remove_child_once(id_n1)
        self.assertEqual(n2.children,{1:2})
        n2.remove_child_id(id_n1)
        self.assertEqual(n2.children,{})

        n3.remove_parent_once(id_n1)
        self.assertEqual(n3.parents,{1:5,0:2})
        n3.remove_parent_id(id_n0)
        self.assertEqual(n3.parents,{1:5})
        n3.remove_parent_id(id_n1)
        self.assertEqual(n3.parents,{})
        n3.remove_child_id(id_n2)
        self.assertEqual(n3.children,{})

    def test_add_out_input_node(self):
        g1 = Open_digraph([], [], [])
        id_n0 = g1.add_node('a')
        id_n1 = g1.add_node('b',{0:2})
        id_n2 = g1.add_node('c',{0:2},{1:3})
        id_n3 = g1.add_node('d',{1:6,0:2},{2:4})

        n0 = g1.get_node_by_id(id_n0)
        n1 = g1.get_node_by_id(id_n1)
        n2 = g1.get_node_by_id(id_n2)
        n3 = g1.get_node_by_id(id_n3)
        
        g1.add_input_node(id_n1)
        n4 = g1.get_node_by_id(4)
        self.assertEqual(g1.get_input_ids(), [4])
        self.assertEqual(n1.parents,{0:2,2:3,4:1})
        self.assertEqual(n1.children, {3:6})
        self.assertEqual(n4.children, {1:1})

        g1.add_output_node(id_n2)
        n5 = g1.get_node_by_id(5)
        self.assertEqual(g1.get_outputs_ids(), [5])
        self.assertEqual(n2.parents,{0:2,3:4})
        self.assertEqual(n2.children, {1:3, 5:1})
        self.assertEqual(n5.parents, {2:1})
        self.assertEqual(n5.children, {})

    def test_remove_edge(self):
        n0 = Node(0, 'i', {}, {1: 1, 2:3})
        n1 = Node(1, 'j', {0: 1}, {})
        n2 = Node(2, 'k', {0: 3}, {})
        g1 = Open_digraph([0], [1], [n0, n1, n2])
        g1.remove_edge(0, 1)
        self.assertNotIn(1, g1.get_node_by_id(0).get_children()) # 1 n'est pas dans les cles
        self.assertNotIn(0, g1.get_node_by_id(1).get_parents())
        g1.remove_edge(0, 2)
        self.assertEqual(g1.get_node_by_id(0).get_children()[2], 2)
        self.assertEqual(g1.get_node_by_id(2).get_parents()[0], 2)
        self.assertRaises(RuntimeError, g1.remove_edge, 1, 2)
        self.assertRaises(RuntimeError, g1.remove_edge, 0, 1)
        self.assertRaises(RuntimeError, g1.remove_edge, 44, 1)
        self.assertRaises(RuntimeError, g1.remove_edge, 2, 0)
        self.assertRaises(RuntimeError, g1.remove_edge, 0, 44)
        g1.remove_edges([(0, 2), (0, 2)])
        self.assertNotIn(2, g1.get_node_by_id(0).get_children())
        self.assertRaises(RuntimeError, g1.remove_edge, 0, 2)
        for node in g1.get_nodes():
            self.assertEqual(node.get_children(), {})
            self.assertEqual(node.get_parents(), {})

    def test_remove_parallel_edges(self):
        n0 = Node(0, 'i', {}, {1: 1, 2:3})
        n1 = Node(1, 'j', {0: 1}, {})
        n2 = Node(2, 'k', {0: 3}, {})
        g1 = Open_digraph([0], [1], [n0, n1, n2])
        g1.remove_parallel_edges(0, 1)
        self.assertNotIn(1, g1.get_node_by_id(0).get_children()) # 1 n'est pas dans les cles
        self.assertNotIn(0, g1.get_node_by_id(1).get_parents())
        g1.remove_parallel_edges(0, 2)
        self.assertRaises(RuntimeError, g1.remove_parallel_edges, 1, 2)
        self.assertRaises(RuntimeError, g1.remove_parallel_edges, 0, 1)
        self.assertRaises(RuntimeError, g1.remove_parallel_edges, 44, 1)
        self.assertRaises(RuntimeError, g1.remove_parallel_edges, 2, 0)
        self.assertRaises(RuntimeError, g1.remove_parallel_edges, 0, 44)
        self.assertNotIn(2, g1.get_node_by_id(0).get_children())
        self.assertNotIn(0, g1.get_node_by_id(2).get_parents())
        self.assertRaises(RuntimeError, g1.remove_parallel_edges, 0, 2)
        for node in g1.get_nodes():
            self.assertEqual(node.get_children(), {})
            self.assertEqual(node.get_parents(), {})
        
    def test_remove_node(self):
        n0 = Node(0, 'i', {3:1}, {1:1, 2:3})
        n1 = Node(1, 'j', {0:1, 3:2}, {})
        n2 = Node(2, 'k', {0:3}, {})
        n3 = Node(3, 'l', {}, {0:1, 1:2})
        g1 = Open_digraph([0, 3], [1, 3], [n0, n1, n2, n3])
        for id in [3, 0, 1, 2]:
            g1.remove_node_by_id(id)
            self.assertNotIn(id, g1.get_nodes_ids())
            self.assertNotIn(id, g1.get_input_ids())
            self.assertNotIn(id, g1.get_outputs_ids())
            for n in g1.get_nodes():
                self.assertNotIn(id, n.get_parents())
                self.assertNotIn(id, n.get_children())
        self.assertEqual(g1, Open_digraph.empty())
        g2 = Open_digraph([0], [1], [n0, n1, n2, n3])
        g2.add_edges([(0, 1), (0, 2), (3, 1), (3, 1)])
        g2.remove_nodes_by_id(range(4))
        self.assertEqual(g2, Open_digraph.empty())

    def test_well_formed(self):
        # Test 1: Graphe vide -> bien formé
        g0 = Open_digraph.empty()
        self.assertTrue(g0.is_well_formed())

        # Test 2: Graphe simple avec un input et un output valides
        n0 = Node(0, "input", {}, {1: 1})
        n1 = Node(1, "output", {0: 1}, {})
        g1 = Open_digraph([0], [1], [n0, n1])
        self.assertTrue(g1.is_well_formed())

        # Test 3: Graphe invalide avec un input qui a plusieurs enfants
        n2 = Node(2, "input", {}, {3: 1, 4: 1})  # Mauvais : input a plusieurs enfants
        n3 = Node(3, "node", {2: 1}, {})
        n4 = Node(4, "node", {2: 1}, {})
        g2 = Open_digraph([2], [], [n2, n3, n4])
        self.assertFalse(g2.is_well_formed())

        # Test 4: Graphe invalide avec un input ayant une mauvaise multiplicité
        n5 = Node(5, "input", {}, {6: 2})  # Mauvais : multiplicité != 1
        n6 = Node(6, "node", {5: 2}, {})
        g3 = Open_digraph([5], [], [n5, n6])
        self.assertFalse(g3.is_well_formed())

        # Test 5: Graphe invalide avec un output qui a plusieurs parents
        n7 = Node(7, "output", {8: 1, 9: 1}, {})  # Mauvais : output a plusieurs parents
        n8 = Node(8, "node", {}, {7: 1})
        n9 = Node(9, "node", {}, {7: 1})
        g4 = Open_digraph([], [7], [n7, n8, n9])
        self.assertFalse(g4.is_well_formed())

        # Test 6: Graphe invalide avec un output ayant une mauvaise multiplicité
        n10 = Node(10, "output", {11: 2}, {})  # Mauvais : multiplicité != 1
        n11 = Node(11, "node", {}, {10: 2})
        g5 = Open_digraph([], [10], [n10, n11])
        self.assertFalse(g5.is_well_formed())

        # Test 7: Graphe invalide avec une incohérence dans les relations parent/enfant
        n12 = Node(12, "node", {}, {13: 1})  # Dit avoir 1 enfant
        n13 = Node(13, "node", {}, {})  # Dit n'avoir aucun parent -> Incohérence
        g6 = Open_digraph([], [], [n12, n13])
        self.assertFalse(g6.is_well_formed())

        # Test 8: Graphe invalide avec un identifiant incorrect
        n14 = Node(14, "node", {}, {15: 1})
        n15 = Node(16, "node", {14: 1}, {})  # Mauvais : id devrait être 15
        g7 = Open_digraph([], [], [n14, n15])
        self.assertFalse(g7.is_well_formed())

        # Test 9: Graphe valide avec plusieurs noeuds connectés correctement
        n16 = Node(16, "input", {}, {17: 1})
        n17 = Node(17, "middle", {16: 1}, {18: 1})
        n18 = Node(18, "output", {17: 1}, {})
        g8 = Open_digraph([16], [18], [n16, n17, n18])
        self.assertTrue(g8.is_well_formed())

        # Test 10: Graphe complexe mais bien formé
        n19 = Node(19, "input", {}, {20 : 1})
        n20 = Node(20, "middle", {19: 1}, {21: 1, 22: 1})
        n21 = Node(21, "middle", {20: 1}, {23: 1})
        n22 = Node(22, "middle", {20: 1}, {})
        n23 = Node(23, "output", {21: 1}, {})
        g9 = Open_digraph([19], [23], [n19, n20, n21, n22, n23])
        self.assertTrue(g9.is_well_formed())
        #On retire et ajoute des noeuds
        g9.remove_node_by_id(22)
       # self.assertTrue(g9.is_well_formed())
        g9.add_node("middle", {20:1},{})
        self.assertTrue(g9.is_well_formed())
        g9.remove_edge(20,21)
       # self.assertTrue(g9.is_well_formed())
        g9.add_edge(20,21)
       # self.assertTrue(g9.is_well_formed())
        g9.add_input_node(20)
        #self.assertTrue(g9.is_well_formed())
        g9.add_output_node(21)
        #self.assertTrue(g9.is_well_formed())

        #self.assertTrue(g9.is_well_formed())
    
    def test_dicomat_adjacencymatrix(self):
        g0 = Open_digraph.empty()
        self.assertEqual(g0.adjacency_matrix(),[[]])

        n2 = Node(2, "input", {}, {16: 5})
        n16 = Node(16, "output", {2: 5}, {})
        g1 = Open_digraph([2], [16], [n2, n16])
        self.assertEqual(g1.adjacency_matrix(),[[0,5],[0,0]])

        A = [
            [0,1,1,0,0],
            [0,0,0,1,2],
            [0,0,1,2,0],
            [1,0,0,0,1],
            [0,0,0,0,0]
        ] 
        B = [[0]]
        G = graph_from_adjacency_matrix(A)
        self.assertEqual(G.is_well_formed(),True)
        M = G.adjacency_matrix()
        self.assertEqual(M,A)

    def test_save_graphe(self):
        n19 = Node(19, "input", {}, {20: 1})
        n20 = Node(20, "middle", {19: 1}, {21: 3, 22: 1})
        n21 = Node(21, "middle", {20: 1}, {23: 1})
        n22 = Node(22, "middle", {20: 1}, {})
        n23 = Node(23, "output", {21: 1}, {})
        g9 = Open_digraph([19], [23], [n19, n20, n21, n22, n23])
        g9.save_as_dot_file("saves/tests/test.dot", True)
        g9.save_as_dot_file("saves/tests/testwoverbose.dot", verbose=False)


    def test_save_graphe(self):
        n19 = Node(19, "input", {}, {20: 1})
        n20 = Node(20, "middle", {19: 1}, {21: 3, 22: 1})
        n21 = Node(21, "middle", {20: 1}, {23: 1})
        n22 = Node(22, "middle", {20: 1}, {})
        n23 = Node(23, "output", {21: 1}, {})
        g9 = Open_digraph([19], [23], [n19, n20, n21, n22, n23])
        g9.save_as_dot_file("saves/tests/test.dot", True)
        g9.save_as_dot_file("saves/tests/testwoverbose.dot", verbose=False)

    def test_random(self):
        self.assertEqual(Open_digraph.random(0, 2, 0, 0), Open_digraph.empty())
        g = Open_digraph.random(1, 2, 0, 1)
        self.assertEqual(g.get_input_ids(), [])
        self.assertEqual(g.get_outputs_ids(), [0])
        if len(g[0].get_children()) > 0 :
            self.assertLessEqual(g[0].get_children()[0], 2)
        try:
            self.assertRaises(ValueError, Open_digraph.random(2, 1, 3, 2))
            self.assertRaises(ValueError, Open_digraph.random(2, 1, 3, 2, "d"))
        except ValueError:
            print("ok")
        print("\n")
        G = [Open_digraph.empty()]*6
        for i in range(1, 10):
            G[0] = Open_digraph.random(i, 3, i//2, 1)
            G[1] = Open_digraph.random(i, 3, i//2, 1, "oriented")
            G[2] = Open_digraph.random(i, 3, i//2, 1, "undirected")
            G[3] = Open_digraph.random(i, 3, i//2, 1, "loop-free")
            G[4] = Open_digraph.random(i, 3, i//2, 1, "dag")
            G[5] = Open_digraph.random(i, 3, i//2, 1, "loop-free undirected")
            for j in range(len(G)):
                # print("Graphe", j, "\n", repr(G[j]))
                self.assertTrue(G[j].is_well_formed(False))
                self.assertEqual(len(G[j].get_input_ids()), i//2)
                self.assertEqual(len(G[j].get_outputs_ids()), 1)
                if len(G[j][0].get_children()) > 0 :
                    self.assertLessEqual(max(G[j][0].get_children().values()), 3)
                # on pourrait tester les caracteristiques mais bon ca a l'air de marcher
                # if i == 4:
                #     print("Graphe", j, "\n", G[j])
    
    def test_from_dot_file(self):
        Open_digraph.empty().save_as_dot_file("saves/tests/from_dot_0.dot")
        g0 = Open_digraph.from_dot_file("saves/tests/from_dot_0.dot")
        self.assertEqual(g0, Open_digraph.empty())
        for i in range(1, 10):
            g1 = Open_digraph.random(i, i//2+1, randint(0, i-1), randint(0, i), "free")
            g2 = Open_digraph.random(i, i//2+1, randint(0, i-1), randint(0, i), "undirected")
            g3 = Open_digraph.random(i, i//2+1, randint(0, i-1), randint(0, i), "dag")
            g1.save_as_dot_file(f"saves/tests/from_dot_{i}-1.dot")
            g2.save_as_dot_file(f"saves/tests/from_dot_{i}-2.dot")
            g3.save_as_dot_file(f"saves/tests/from_dot_{i}-3.dot")
            gg1 = Open_digraph.from_dot_file(f"saves/tests/from_dot_{i}-1.dot")
            gg2 = Open_digraph.from_dot_file(f"saves/tests/from_dot_{i}-2.dot")
            gg3 = Open_digraph.from_dot_file(f"saves/tests/from_dot_{i}-3.dot")
            self.assertEqual(g1, gg1)
            self.assertEqual(g2, gg2)
            self.assertEqual(g3, gg3)
            #print("ok")

    def test_iscyclic(self):
        A = [
            [0,0,0,0,0,0,1],
            [1,0,0,0,0,1,0],
            [1,1,0,0,0,0,0],
            [0,0,1,0,0,0,0],
            [0,1,0,1,0,0,0],
            [0,0,0,0,1,0,0],
            [0,0,0,0,0,1,0]
        ] 
        G = graph_from_adjacency_matrix(A)
        G.save_as_dot_file(f"saves/tests/cyclic_G.dot")
        self.assertEqual(G.is_cyclic(),True)
        B = [
            [0,1,1,1,0],
            [0,0,0,0,0],
            [0,0,0,0,0],
            [0,0,0,0,1],
            [0,0,0,0,0]
        ] 
        #print('B......')
        G2 = graph_from_adjacency_matrix(B)
        G2.save_as_dot_file(f"saves/tests/cyclic_G2.dot")
        self.assertEqual(G2.is_cyclic(), False)

    def test_shift_indices(self):
        n0 = Node(0, 'i', {}, {1: 1, 2:3})
        n1 = Node(1, 'j', {0: 1}, {})
        n2 = Node(2, 'k', {0: 3}, {})
        g1 = Open_digraph([0], [1], [n0, n1, n2])
        g2 = g1.copy()
        g2.shift_indices(0)
        self.assertEqual(g1, g2)
        g2.shift_indices(1)
        self.assertEqual(g2.get_nodes_ids(), [1, 2, 3])
        g2.shift_indices(-1)
        self.assertEqual(g1, g2)
        for i in range(10):
            g = Open_digraph.random(i, i, randint(0, i), randint(0, i))
            gg = g.copy()
            gg.shift_indices(i)

            ids1 = sorted(g.get_nodes_ids())
            ids2 = sorted(gg.get_nodes_ids())
            ok = gg.is_well_formed(False)
            # print(i, g, gg, ids1, ids2)
            # gg.save_as_dot_file("saves/tests/erreur.dot", True)
            # g.save_as_dot_file("saves/tests/erreur-1.dot", True)
            if not ok:
                print(f"i : {i}")
                raise RuntimeError("Problememe")
            self.assertTrue(ok)
            self.assertEqual(len(ids1), len(ids2))
            for j in range(len(ids1)):
                self.assertEqual((ids1[j] + i), ids2[j])
    
    def test_parallel(self):
        g0 = Open_digraph.empty()
        self.assertEqual(Open_digraph.parallel(g0, g0), Open_digraph.empty())
        g0.iparallel(g0)
        self.assertEqual(g0, Open_digraph.empty())
        for i in range(10):
            g1 = Open_digraph.random(i, i//2, randint(0, i//2), randint(0, i//3), "dag")
            g2 = Open_digraph.random(i, i//3, randint(0, (1+i)//3), randint(0, i//2), "dag")
            self.assertEqual(Open_digraph.parallel(g1, g0), g1)
            g1.save_as_dot_file(f"saves/tests/parallel_{i}_g1.dot", verbose=True)
            g1.iparallel(g2)
            g2.save_as_dot_file(f"saves/tests/parallel_{i}_g2.dot", verbose=True)
            g1.save_as_dot_file(f"saves/tests/parallel_{i}_res.dot", verbose=True)
            if not g1.is_well_formed(False):
                print("Probleme i =", i)
            self.assertTrue(g1.is_well_formed(False))
            self.assertFalse(g1.is_cyclic())
            self.assertEqual(len(g1.get_nodes_ids()), 2*i)
            with open(f"saves/tests/parallel_{i}_g1.dot", "rb") as f1:
                with open(f"saves/tests/parallel_{i}_g2.dot", "rb") as f2:
                    with open(f"saves/tests/parallel_{i}_res.dot", "rb") as f3:
                        num_lines1 = sum(1 for _ in f1)
                        num_lines2 = sum(1 for _ in f2)
                        num_lines3 = sum(1 for _ in f3)
                        #print("i =", i, ":", num_lines1, "+", num_lines2, "=", num_lines3+2)
                        self.assertEqual(num_lines3, num_lines1 + num_lines2 - 2)
            
    def test_compose(self):
        g0 = Open_digraph.empty()
        self.assertEqual(Open_digraph.compose(g0, g0), Open_digraph.empty())
        g0.icompose(g0)
        self.assertEqual(g0, Open_digraph.empty())
        g1 = Open_digraph.from_adjacency_matrix([[0, 2, 1, 0], 
                                                 [0, 0, 0, 2], 
                                                 [0, 0, 0, 1], 
                                                 [0, 0, 0, 0]])
        g1.add_input_id(0)
        g1.add_output_id(3)
        g2 = Open_digraph.from_adjacency_matrix([[0, 2, 1, 0], 
                                                 [0, 0, 0, 1], 
                                                 [0, 0, 0, 1], 
                                                 [0, 0, 0, 0]])
        g2.add_input_id(0)
        g2.add_output_id(3)
        c = Open_digraph.compose(g1, g2)
        #c.save_as_dot_file("saves/compose_1_ne_pas_supprimer.dot", True)
        gg = Open_digraph.from_dot_file("saves/compose_1_ne_pas_supprimer.dot")
        self.assertEqual(c, gg)
        # TODO a completer peut etre

    def test_conneceted_components(self):
        n19 = Node(19, "input", {}, {20: 1})
        n20 = Node(20, "middle", {19: 1}, {21: 1, 19:1})
        n21 = Node(21, "middle", {20: 1}, {})
        n22 = Node(22, "middle", {}, {23:1})
        n23 = Node(23, "output", {22: 1}, {})
        g9 = Open_digraph([19], [23], [n20, n22, n19, n21, n23])
        g10 = Open_digraph([], [], [])
        self.assertEqual(g9.connected_components()[1], 2)
        self.assertEqual(g10.connected_components()[1], 0)

        n1 = Node(1, "input", {}, {})
        n2 = Node(2, "middle", {}, {})
        n3 = Node(3, "middle", {}, {})
        n4 = Node(4, "middle", {}, {})
        n5 = Node(5, "output", {}, {})
        g1 = Open_digraph([19], [23], [n1, n2, n3, n4, n5])
        self.assertEqual(g1.connected_components()[1], 5)

    def decomp_connexe(self):
        n19 = Node(19, "input", {}, {20: 1})
        n20 = Node(20, "middle", {19: 1}, {21: 1, 19: 1})
        n21 = Node(21, "middle", {20: 1}, {})
        n22 = Node(22, "middle", {}, {23: 1})
        n23 = Node(23, "output", {22: 1}, {})
        g9 = Open_digraph([19], [23], [n19, n20, n21, n22, n23])
        g10 = Open_digraph([], [], [])
        self.assertEqual(g9.connected_components(), [Open_digraph([19], [], [n19, n20, n21]),Open_digraph([], [23], [n22, n23])])
        self.assertEqual(g10.connected_components(), [])

        n1 = Node(1, "input", {}, {})
        n2 = Node(2, "middle", {}, {})
        n3 = Node(3, "middle", {}, {})
        n4 = Node(4, "middle", {}, {})
        n5 = Node(5, "output", {}, {})
        g1 = Open_digraph([2], [5], [n1, n2, n3, n4, n5])
        print(g1.decomp_connexe())
        self.assertEqual(g1.connected_components(), [Open_digraph([],[],[n1]),Open_digraph([2],[],[n2]),Open_digraph([],[],[n3]),Open_digraph([],[],[n4]), Open_digraph([],[5],[n5])])


    def test_identity(self):
        #G = Open_digraph.identity(4).display(verbose=True)
        G = Open_digraph.identity(0)
        self.assertEqual(G, Open_digraph.empty())
        for i in range(10):
            g1 = Open_digraph.identity(i)
            self.assertEqual(len(g1.get_nodes_ids()), 2*i)
            self.assertEqual(len(g1.get_input_ids()), i)
            self.assertEqual(len(g1.get_outputs_ids()), i)
            #self.assertEqual(Open_digraph.compose(g1, g1), g1)

    def test_shortest_path(self):
        g = Open_digraph.from_dot_file("saves/compose_1_ne_pas_supprimer.dot")
        g.remove_parallel_edges(6, 1)
        # g.display
        self.assertEqual(g.shortest_path(4, 4), [])
        self.assertEqual(g.shortest_path(4, 5), [5])
        self.assertEqual(g.shortest_path(4, 1), [1, 5])
        c = g.shortest_path(4, 3)
        self.assertTrue(c == [3, 1, 5] or c == [3, 2, 6])
        self.assertEqual(g.shortest_path(2, 4), None)
        self.assertEqual(g.shortest_path(3, 1), None)
        g1 = Open_digraph.random(6, 2, 0, 0, "undirected")
        g2 = Open_digraph.random(6, 2, 0, 0, "dag")
        for i in g1.get_nodes_ids():
            self.assertEqual(g1.shortest_path(i, i), [])
            c1 = g1.shortest_path(0, i)
            # if c1 != None:
            #     self.assertEqual(c1[1:].reverse(), g1.shortest_path(i, 0)[1:])
            c2 = g2.shortest_path(0, i)
            if c2 != None:
                self.assertGreaterEqual(len(c2), 0)
                if len(c2) > 0:
                    self.assertEqual(c2[0], i)
                    self.assertIn(c2[-1], g2[0].get_children())


    def dijkstra_test(self):
        n19 = Node(19, "input", {}, {20: 1})
        n20 = Node(20, "middle", {19: 1}, {21: 1, 19: 1})
        n21 = Node(21, "middle", {20: 1}, {})
        g9 = Open_digraph([19], [21], [n19, n20, n21])
        self.assertEqual(g9.dijkstra(n20)[0], {n20: 0, n19: 1, n21: 1})
        self.assertEqual(g9.dijkstra(n21)[0], {n20: 1, n19: 2, n21: 0})

        n1 = Node(1, "input", {}, {2: 3})
        n2 = Node(2, "middle", {1: 3}, {3: 2})
        n3 = Node(3, "output", {2: 2}, {})
        g = Open_digraph([1], [3], [n1, n2, n3])
        self.assertEqual(g.dijkstra(n1)[0], {n1: 0, n2: 1, n3: 2})
        self.assertEqual(g.dijkstra(n3)[0], {n1: 2, n2: 1, n3: 0})

        n4 = Node(4, "input", {}, {5: 1})
        n5 = Node(5, "middle", {4: 1}, {6: 1})
        n6 = Node(6, "middle", {5: 1}, {4: 1})
        g2 = Open_digraph([4], [6], [n4, n5, n6])
        self.assertEqual(g2.dijkstra(n4)[0], {n4: 0, n5: 1, n6: 2})
        self.assertEqual(g2.dijkstra(n6)[0], {n4: 1, n5: 1, n6: 0})

        n10 = Node(10, "input", {}, {11: 2, 13:1})
        n11 = Node(11, "middle", {10: 2}, {12: 2})
        n12 = Node(12, "middle", {10: 5, 11 : 4}, {13: 1})
        n13 = Node(13, "output", { 12: 1, 10:1}, {})
        g4 = Open_digraph([10], [13], [n10, n11, n12, n13])
        self.assertEqual(g4.dijkstra(n10)[0], {n10: 0, n11: 1, n12: 2, n13: 1})
        self.assertEqual(g4.dijkstra(n13)[0], {n10: 1, n11: 2, n12: 1, n13: 0})


    def test_tri_topo(self):
        self.assertEqual(Open_digraph.empty().tri_topo(), [])
        g = Open_digraph.from_dot_file("saves/compose_1_ne_pas_supprimer.dot")
        self.assertEqual(g.tri_topo(False), [[4], [5, 6], [1, 2], [3]])
        self.assertEqual(g.tri_topo(True), [[5, 6], [1, 2]])
        self.assertRaises(ValueError, Open_digraph.random(6, 2, 1, 1, "undirected").tri_topo)
        for i in range(10):
            g1 = Open_digraph.random(13, 2, 3, 1, "dag")
            tri1 = g1.tri_topo(False)
            tri2 = g1.tri_topo(True)
            self.assertGreaterEqual(len(tri1), 1)
            self.assertEqual(sum([len(l) for l in tri1]), 13)
            self.assertGreaterEqual(sum([len(l) for l in tri2]), 9)
            self.assertLessEqual(sum([len(l) for l in tri2]), 10)

    def test_longest_path(self):
        A = [
            [0,0,1,1,0,0,0],
            [0,0,1,0,0,1,0],
            [0,0,0,0,1,0,0],
            [0,0,0,0,0,1,0],
            [0,0,0,0,0,0,0],
            [0,0,0,0,0,0,1],
            [0,0,0,0,0,0,0]
        ] 
        G = graph_from_adjacency_matrix(A)
        self.assertEqual(G.longest_path(0,6)[0],3)
        self.assertEqual(G.longest_path(0,6)[1],[0,3,5,6])


    def test_commun_ancestor(self):
        A = [
            [0,0,1,1,0,0,0],
            [0,0,1,0,0,1,0],
            [0,0,0,0,1,0,0],
            [0,0,0,0,0,1,0],
            [0,0,0,0,0,0,0],
            [0,0,0,0,0,0,1],
            [0,0,0,0,0,0,0]
        ] 
        G = graph_from_adjacency_matrix(A)
        dic = G.commun_ancestor(G[4],G[5])
        self.assertEqual(dic, {1:(2,1), 0:(2,2)})

    def test_profondeur(self):
        A = [
            [0,0,1,1,0,0,0],
            [0,0,1,0,0,1,0],
            [0,0,0,0,1,0,0],
            [0,0,0,0,0,1,0],
            [0,0,0,0,0,0,0],
            [0,0,0,0,0,0,1],
            [0,0,0,0,0,0,0]
        ] 
        G = graph_from_adjacency_matrix(A)
        self.assertEqual(G.profondeur(5),2) 
        self.assertEqual(G.profondeur(0),0)
        self.assertEqual(G.profondeur(7),-1)

        B = [[]]
        g = graph_from_adjacency_matrix(B)
        self.assertEqual(g.profondeur(0),-1)
        self.assertEqual(g.profondeur(3),-1)


    def test_fusion_nodes(self):
        #tests générés par IA

        g = Open_digraph.empty()
        id1 = g.add_node(label='A')
        id2 = g.add_node(label='B')
        g.fusion_nodes(id1, id2)
        ids = g.get_nodes_ids()
        self.assertEqual(len(ids), 1)
        m = g.get_node_by_id(ids[0])
        self.assertEqual(m.get_label(), 'A')
        self.assertEqual(m.get_parents(), {})
        self.assertEqual(m.get_children(), {})

        #Gestion de multiplicités
        g = Open_digraph.empty()
        p, c = g.add_node('P'), g.add_node('C')
        n1 = g.add_node('N1', parents={p:1}, children={c:2})
        n2 = g.add_node('N2', parents={p:3}, children={c:1})
        g.fusion_nodes(n1, n2)
        ids = set(g.get_nodes_ids())
        self.assertEqual(len(ids), 3)
        fid = (ids - {p, c}).pop()
        m = g.get_node_by_id(fid)
        self.assertEqual(m.get_label(), 'N1')
        self.assertEqual(m.get_parents()[p], 3)
        self.assertEqual(m.get_children()[c], 2)

        #erreur id absent
        g = Open_digraph.empty()
        x = g.add_node('X')
        with self.assertRaises(KeyError):
            g.fusion_nodes(x, x + 42)

        g = Open_digraph.empty()
        ids = [g.add_node(f'N{i}') for i in range(5)]
        before = len(ids)
        g.fusion_nodes(ids[1], ids[3])
        self.assertEqual(len(g.get_nodes_ids()), before - 1)


if __name__ == '__main__':
    unittest.main()
