# Rapport de TP – Agent 3

**Nom :** Thiebaud Enzo

**Email :** enzo.thiebaud@etu.univ-lyon1.fr

**Numéro étudiant :** p2207446

**Sujet :** L'agent qui explore un environnement physique (TurtlePy)

---

## 1. Objectif

L'objectif de cette partie est d'adapter l'Agent 2 pour créer un Agent 3 capable de se déplacer dans un environnement graphique avec la bibliothèque `turtle`, en interagissant avec TurtlePyEnacter.

L'agent doit apprendre à éviter les murs, à corriger son comportement après une collision, et à explorer l'environnement tout en gérant l'ennui.

---

## 2. Fonctionnement de l'Agent 3

### Actions possibles

L'agent peut choisir parmi 3 actions :

- `0` : avancer tout droit
- `1` : tourner à gauche
- `2` : tourner à droite

### Outcomes

L'environnement renvoie :

- `0` : pas de collision (déplacement libre)
- `1` : collision avec le bord de la fenêtre

### Valences utilisées

```python
valences = [
    [1, -10],  # action 0 : +1 si libre, -10 si collision
    [0, -1],   # action 1 : neutre si libre, -1 si collision
    [0, -1]    # action 2 : idem
]
```

Cela pousse l'agent à avancer s'il peut, à éviter les murs, et à tourner si nécessaire.

---

## 3. Extraits de code de l'Agent 3

### Initialisation et mémoire

```python
self._memory = {0: None, 1: None, 2: None}
self._boredom_threshold = 4
self._default_anticipation = 0
```

L'agent mémorise le dernier outcome de chaque action et s'ennuie après 4 prédictions correctes.

---

### Choix préféré d'action

```python
def _preferred_action(self):
    best_val = -float("inf")
    best_action = 0
    for a in [0, 1, 2]:
        o = self._predict_outcome(a)
        val = self._valence_table[a][o]
        if val > best_val:
            best_val = val
            best_action = a
    return best_action
```

L'agent choisit l'action dont l'outcome anticipé a la valence maximale.

---

### Gestion de l'ennui et décision

```python
if self._bored:
    next_action = (self._action + 1) % 3
    self._bored = False
    self._correct_streak = 0
else:
    next_action = self._preferred_action()
```

L'agent change d'action quand il s'ennuie pour explorer.

---

## 4. Analyse de la trace (résultats)

### Extrait de trace

```
Action: 0 , Anticipation: 0 , Outcome: 0 , valence: 1 , boredom: False
...
Action: 0 , Anticipation: 0 , Outcome: 0 , valence: 1 , boredom: True
Action: 1 , Anticipation: 0 , Outcome: 1 , valence: -1 , boredom: False
Action: 0 , Anticipation: 0 , Outcome: 1 , valence: -10 , boredom: False
...
Action: 1 , Anticipation: 0 , Outcome: 0 , valence: 0 , boredom: True
```

### Comportement observé

L'Agent 3 commence par avancer en ligne droite sans rencontrer d'obstacle, ce qui lui permet d'obtenir des interactions de valence positive. Après plusieurs prédictions correctes, il s'ennuie et décide d'explorer une autre action (tourner à gauche), mais se cogne contre un mur. Il tente alors différentes actions (tourner à droite, avancer à nouveau), ce qui entraîne plusieurs collisions. Progressivement, il apprend à identifier quelles actions évitent les murs et stabilise son comportement autour d'interactions de valence neutre ou positive. On observe que l'agent adapte bien ses choix en fonction des conséquences de ses actions et change de stratégie lorsqu'il s'ennuie, ce qui montre une capacité à apprendre et à explorer efficacement son environnement spatial.

---

## 5. Conclusion

L'Agent 3 est capable :

- d'explorer un environnement visuel,
- d'éviter les obstacles après apprentissage,
- de changer d'action pour éviter l'ennui,
- de s'adapter aux conséquences de ses choix d'action (murs, directions...).

Ce comportement est plus complexe car l'environnement est spatial et dynamique.
L'agent combine ici apprentissage, stratégie de maximisation de récompense, et curiosité.
