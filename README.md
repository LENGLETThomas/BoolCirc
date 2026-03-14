# Projet Pygmalion

## A faire
*Mettez ici les petits trucs qu'il reste a faire ou a eventuellement changer*

### General
- reparer tests de add_output_id
- messages informatifs dans well_formed
- Meilleure initialisation des matrices vides pour éviter les cas particuliers
- TD 3 exo 11? (fonction random custom dans graphe random, a passer a toutes les fonctions)

### Vl
- utiliser *args pour remove_edges (?)
- mieux tester graphe random (pas forcement essentiel)
- mieux tester compose (ca serait bien)

## Changements (notables)

- On peut maintenant ecrire g[i] pour g.get_node_by_id(i)
- Nouvel attribut _max_id pour avoir new_id() en temps constant. Les tests passent, le seul changement c'est que 2 appels consecutifs renverront 2 ids differents meme si aucun node n'a ete cree. Lire la doc
- Qqs changements dans save et from dot file