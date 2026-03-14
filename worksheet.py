from modules.open_digraph import *
from modules.matrice import *
from modules.bool_circ import *
import inspect


# g0 = Bool_circ(Open_digraph.empty())
# g1, _, _, _ = g0.adder2n("1010", "0011", "0")
# g1.save_as_dot_file("saves/tests/eval_0.dot")
# # g1.evaluate()
# g1.simplifie()
# g1.save_as_dot_file("saves/tests/eval_1.dot")

# carry, sum = Bool_circ.get_res_adder("100","010","0")

# print(sum)
# g2 = Bool_circ.random(10, 3, 3)
# for nid in g2.get_input_ids():
#     g2[nid].set_label(str(randint(0, 1)))
# g2.save_as_dot_file("saves/tests/simpl_r0.dot")
# g2.evaluate()
# g2.save_as_dot_file("saves/tests/simpl_r1.dot")

for i in range(4):
    enc, _ = Bool_circ.encodeur()
    dec = Bool_circ.decodeur()
    outid = enc.get_outputs_ids()[i]
    enc[outid].set_label("~")
    enc.add_output_node(outid)
    enc.outputs.remove(outid)
    for nid in enc.get_input_ids():
        enc[nid].set_label("1")
    enc.save_as_dot_file("saves/encodeur.dot")
    dec.save_as_dot_file("saves/decodeur.dot")
    dec.icompose(enc)
    dec.save_as_dot_file("saves/encodeco1.dot")
    dec.simplifie()
    dec.save_as_dot_file(f"saves/id_{i}.dot")

    enc, _ = Bool_circ.encodeur()
    dec = Bool_circ.decodeur()
    outid = enc.get_outputs_ids()[0]
    enc[outid].set_label("~")
    enc.add_output_node(outid)
    enc.outputs.remove(outid)
    outid = enc.get_outputs_ids()[1]
    enc[outid].set_label("~")
    enc.add_output_node(outid)
    enc.outputs.remove(outid)
    for nid in enc.get_input_ids():
        enc[nid].set_label("1")
    enc.save_as_dot_file("saves/encodeur.dot")
    dec.save_as_dot_file("saves/decodeur.dot")
    dec.icompose(enc)
    dec.save_as_dot_file("saves/encodeco.dot")
    dec.simplifie()
    dec.save_as_dot_file(f"saves/pas_id.dot")