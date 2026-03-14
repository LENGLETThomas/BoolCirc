import sys
import os

root = os.path.normpath(os.path.join(__file__, './../..'))
sys.path.append(root)
import unittest
from modules.open_digraph import *
from modules.matrice import *




class MatriceTest(unittest.TestCase):

    def test_random_int_matrix(self):
        m1 = random_int_matrix(0, 4)
        m2 = random_int_matrix(1, 4)
        m2n = random_int_matrix(1, 4, null_diag=True)
        m3 = random_int_matrix(6, 10)
        m3n = random_int_matrix(6, 10, null_diag=True)
        self.assertEqual(len(m1), 1)
        self.assertEqual(len(m2), 1)
        self.assertEqual(len(m2[0]), 1)
        self.assertEqual(m2n[0][0], 0)
        self.assertEqual(len(m3), 6)
        for i in range(6):
            self.assertEqual(len(m3[i]), 6)
            self.assertEqual(len(m3n[i]), 6)
            self.assertEqual(m3n[i][i], 0)
            for j in range(6):
                self.assertGreaterEqual(m3[i][j], 0)
                self.assertLess(m3[i][j], 10)  # bound exclu

    def test_random_symetric_int_matric(self):
        m1 = random_symetric_int_matrix(0, 4)
        m2 = random_symetric_int_matrix(1, 4)
        m2n = random_symetric_int_matrix(1, 4, null_diag=True)
        m3 = random_symetric_int_matrix(6, 10)
        m3n = random_symetric_int_matrix(6, 10, null_diag=True)
        self.assertEqual(len(m1), 1)
        self.assertEqual(len(m2), 1)
        self.assertEqual(len(m2[0]), 1)
        self.assertEqual(m2n[0][0], 0)
        self.assertEqual(len(m3), 6)
        for i in range(6):
            self.assertEqual(len(m3[i]), 6)
            self.assertEqual(len(m3n[i]), 6)
            self.assertEqual(m3n[i][i], 0)
            for j in range(6):
                self.assertGreaterEqual(m3[i][j], 0)
                self.assertLess(m3[i][j], 10)  # bound exclu
                self.assertEqual(m3[i][j], m3[j][i])
                self.assertEqual(m3n[i][j], m3n[j][i])

    def test_random_oriented_int_matrix(self):
        m1 = random_oriented_int_matrix(0, 4)
        m2 = random_oriented_int_matrix(1, 4)
        m2n = random_oriented_int_matrix(1, 4, null_diag=True)
        m3 = random_oriented_int_matrix(6, 10)
        m3n = random_oriented_int_matrix(6, 10, null_diag=True)
        self.assertEqual(len(m1), 1)
        self.assertEqual(len(m2), 1)
        self.assertEqual(len(m2[0]), 1)
        self.assertEqual(m2n[0][0], 0)
        self.assertEqual(len(m3), 6)
        for i in range(6):
            self.assertEqual(len(m3[i]), 6)
            self.assertEqual(len(m3n[i]), 6)
            self.assertEqual(m3n[i][i], 0)
            for j in range(6):
                self.assertGreaterEqual(m3[i][j], 0)
                self.assertLess(m3[i][j], 10)  # bound exclu
                self.assertEqual(m3[i][j] * m3[j][i], 0)    # au moins une des valeurs est 0
                self.assertEqual(m3n[i][j] * m3n[j][i], 0)

    def test_random_triangular_int_matrix(self):
        m1 = random_triangular_int_matrix(0, 4)
        m2 = random_triangular_int_matrix(1, 4)
        m2n = random_triangular_int_matrix(1, 4, null_diag=True)
        m3 = random_triangular_int_matrix(6, 10)
        m3n = random_triangular_int_matrix(6, 10, null_diag=True)
        self.assertEqual(len(m1), 1)
        self.assertEqual(len(m2), 1)
        self.assertEqual(len(m2[0]), 1)
        self.assertEqual(m2n[0][0], 0)
        self.assertEqual(len(m3), 6)
        for i in range(6):
            self.assertEqual(len(m3[i]), 6)
            self.assertEqual(len(m3n[i]), 6)
            self.assertEqual(m3n[i][i], 0)
            for j in range(6):
                self.assertGreaterEqual(m3[i][j], 0)
                self.assertLess(m3[i][j], 10)  # bound exclu
                if i > j:
                    self.assertEqual(m3[i][j], 0)
                    self.assertEqual(m3n[i][j], 0)

    def test_graph_from_adjacency_matrix(self):
        n0 = Node(0, '', {}, {1: 1, 2:3})
        n1 = Node(1, '', {0: 1}, {})
        n2 = Node(2, '', {0: 3}, {})
        g1 = Open_digraph([], [], [n0, n1, n2])
        m1 = [[0, 1, 3], [0, 0, 0], [0, 0, 0]]
        n0 = Node(0, '', {3:1}, {1:1, 2:3})
        n1 = Node(1, '', {0:1, 3:2}, {})
        n2 = Node(2, '', {0:3}, {})
        n3 = Node(3, '', {}, {0:1, 1:2})
        g2 = Open_digraph([], [], [n0, n1, n2, n3])
        m2 = [[0, 1, 3, 0], [0, 0, 0, 0], [0, 0, 0, 0], [1, 2, 0, 0]]
        self.assertEqual(graph_from_adjacency_matrix(m1), g1)
        self.assertEqual(graph_from_adjacency_matrix(m2), g2)
        self.assertEqual(graph_from_adjacency_matrix([[]]), Open_digraph.empty())
        self.assertEqual(graph_from_adjacency_matrix([[0]]), Open_digraph([], [], [Node(0, '', {}, {})]))
        self.assertEqual(graph_from_adjacency_matrix([[1]]), Open_digraph([], [], [Node(0, '', {0:1}, {0:1})]))



if __name__ == '__main__':
    unittest.main()