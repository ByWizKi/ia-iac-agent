# Rapport de TP – Agent 1

**Nom :** Thiebaud Enzo

**Email :** enzo.thiebaud@etu.univ-lyon1.fr

**Numéro étudiant :** p2207446

**Sujet :** L'agent qui n'aimait pas s'ennuyer

---

## 1. Objectif du TP

L'objectif est de modifier la classe `Agent` du fichier `world.py` pour créer l'Agent 1, un agent qui apprend à prédire le résultat (outcome) de ses actions et qui change d'action quand il s'ennuie.

---

## 2. Principe de l'Agent 1

L'agent repose sur l'idée suivante :

> « La même action produit toujours le même résultat. »

Il apprend donc les outcomes associés à chaque action, vérifie si son anticipation est correcte, et se met à explorer quand il s'ennuie (trop de prédictions justes à la suite).

---

## 3. Structure générale du programme

Le fichier `world.py` contient :

- Une classe `Agent` (celle que nous avons modifiée)
- Trois environnements (`Environment1`, `Environment2`, `Environment3`)
- Une table `valences` qui définit si un résultat est plaisant (+1) ou déplaisant (−1)
- Une boucle principale qui répète 20 cycles d'interaction

---

## 4. Implémentation de l'Agent 1

### 4.1. Initialisation et mémoire

Dans le constructeur, on initialise la mémoire de l'agent et les paramètres d'ennui.

```python
class Agent:
    def __init__(self, _valence_table, boredom_threshold=4, default_anticipation=0):
        self._valence_table = _valence_table
        self._action = None
        self._anticipated_outcome = None

        # Memory of last known outcomes for each action
        self._memory = {0: None, 1: None}

        # Boredom and prediction tracking
        self._correct_streak = 0
        self._bored = False
        self._boredom_threshold = boredom_threshold
        self._default_anticipation = default_anticipation
```

Ici :

- `_memory` garde le dernier résultat vu pour chaque action.
- `_correct_streak` compte le nombre de prédictions correctes consécutives.
- `_bored` passe à `True` quand l'agent s'ennuie (après 4 réussites).

---

### 4.2. Prédiction du résultat

L'agent anticipe le prochain outcome à partir de sa mémoire.

```python
def _predict_outcome(self, action):
    """ Predict outcome based on memory, or return default if unknown """
    return self._memory[action] if self._memory[action] is not None else self._default_anticipation
```

Si l'action n'a jamais été testée, l'anticipation vaut 0 par défaut.
Sinon, l'agent reprend la dernière valeur observée.

---

### 4.3. Choix de l'action

L'agent choisit l'action qui maximise la valence attendue, sauf s'il est ennuyé.

```python
def _best_action_by_expected_valence(self):
    candidates = [0, 1]
    expected = []
    for a in candidates:
        anticipated = self._predict_outcome(a)
        val = self._valence_table[a][anticipated]
        expected.append((val, a))

    best_val, best_action = max(expected, key=lambda x: x[0])

    # In case of tie, prefer current action to avoid unnecessary switching
    tied_actions = [a for (v, a) in expected if v == best_val]
    if len(tied_actions) > 1 and self._action in tied_actions:
        return self._action

    return best_action
```

Cette fonction compare les valences anticipées pour chaque action et choisit celle qui semble la plus "plaisante".

---

### 4.4. Cycle d'interaction complet

La méthode `action()` exécute un cycle complet :

- affiche la trace précédente,
- met à jour la mémoire,
- vérifie si l'agent s'ennuie,
- décide de la prochaine action,
- anticipe le nouvel outcome.

```python
def action(self, _outcome):
    if self._action is not None:
        anticipation_correct = (self._anticipated_outcome == _outcome)
        valence = self._valence_table[self._action][_outcome]

        # Update memory
        self._memory[self._action] = _outcome

        # Update boredom
        if anticipation_correct:
            self._correct_streak += 1
        else:
            self._correct_streak = 0

        self._bored = (self._correct_streak >= self._boredom_threshold)

        print("Action:", self._action,
              ", Anticipation:", self._anticipated_outcome,
              ", Outcome:", _outcome,
              ", Satisfaction: (anticipation:", anticipation_correct,
              ", valence:", valence,
              ", boredom:", self._bored, ")")

    # Decision
    if self._action is None:
        next_action = 0
    else:
        if self._bored:
            next_action = 1 - self._action  # switch if bored
            self._bored = False
            self._correct_streak = 0
        else:
            next_action = self._best_action_by_expected_valence()

    next_anticipated_outcome = self._predict_outcome(next_action)
    self._action = next_action
    self._anticipated_outcome = next_anticipated_outcome

    return self._action
```

Ici, on voit le cœur du comportement
l'agent apprend, s'ennuie, et change d'action quand c'est nécessaire.

---

## 5. Résultats expérimentaux

### Test dans `Environment1`

- `action 0` -> `outcome 0`
- `action 1` -> `outcome 1`

L'agent apprend rapidement ces deux associations.
Après 4 bonnes anticipations consécutives, il s'ennuie (boredom: True) et change d'action.
Il fait une erreur, apprend, et recommence à anticiper juste.
On observe une alternance régulière.

**Extrait de trace :**

```
Action: 0, Anticipation: 0, Outcome: 0, Satisfaction: (anticipation: True, valence: -1, boredom: False)
Action: 0, Anticipation: 0, Outcome: 0, Satisfaction: (anticipation: True, valence: -1, boredom: True)
Action: 1, Anticipation: 0, Outcome: 1, Satisfaction: (anticipation: False, valence: 1, boredom: False)
Action: 1, Anticipation: 1, Outcome: 1, Satisfaction: (anticipation: True, valence: 1, boredom: False)
```

---

## 6. Conclusion

L'Agent 1 :

- apprend les outcomes associés à ses actions,
- anticipe les résultats correctement,
- détecte l'ennui après un certain nombre de succès,
- change d'action pour retrouver de la nouveauté.
