# Rapport de TP – Agent 2

**Nom :** Thiebaud Enzo

**Email :** enzo.thiebaud@etu.univ-lyon1.fr

**Numéro étudiant :** p2207446

**Sujet :** L'agent qui préférait les interactions positives (sauf s'il s'ennuie)

---

## 1. Objectif

L'agent 2 doit :

- Apprendre à prédire le résultat (outcome) de ses actions.
- Choisir l'action qui produit une interaction de valence positive, si possible.
- Se mettre à explorer une autre action quand il s'ennuie (après 4 prédictions correctes d'affilée), même si cette nouvelle action donne une valence négative.

---

## 2. Fonctionnement de l'Agent 2

Comme l'agent 1, il apprend que « même action -> même résultat ».

Il ajoute une stratégie basée sur la valence des interactions :

- Il préfère toujours l'action qui, d'après son anticipation, donnera la meilleure valence.
- Quand il s'ennuie (trop de prédictions justes), il change d'action une fois pour explorer, puis revient à l'action qui donne la valence la plus élevée.

---

## 3. Extrait de code de l'agent

```python
def _preferred_action(self):
    """ Choose the action whose anticipated outcome gives best valence """
    candidates = [0, 1]
    best_val = -float("inf")
    best_action = 0

    for a in candidates:
        o = self._predict_outcome(a)
        val = self._valence_table[a][o]
        if val > best_val:
            best_val = val
            best_action = a

    return best_action
```

L'agent évalue la valence anticipée de chaque action et choisit la meilleure.
S'il est ennuyé, il fait quand même une autre action pour sortir de la routine.

---

## 4. Résultats expérimentaux

### Environment 1

- `action 0 -> outcome 0 -> valence -1`
- `action 1 -> outcome 1 -> valence +1`

**Trace observée :**

```
Action: 0 , Anticipation: 0 , Outcome: 0 , Satisfaction: (anticipation: True , valence: -1 , boredom: True )
Action: 1 , Anticipation: 0 , Outcome: 1 , Satisfaction: (anticipation: False , valence: 1 , boredom: False )
...
```

L'agent découvre que `action 1` est meilleure, et la répète jusqu'à s'ennuyer.
Il change brièvement pour tester l'autre action, puis revient à l'interaction positive.

---

### Environment 2

- `action 0 -> outcome 1 -> valence +1`
- `action 1 -> outcome 0 -> valence -1`

**Trace observée :**

```
Action: 0 , Anticipation: 1 , Outcome: 1 , Satisfaction: (anticipation: True , valence: 1 , boredom: True )
Action: 1 , Anticipation: 0 , Outcome: 0 , Satisfaction: (anticipation: True , valence: -1 , boredom: False )
...
```

Ici, `action 0` est la meilleure dès le départ.
L'agent reste dessus, s'ennuie régulièrement, change pour l'autre (valence -1), puis revient.
Il agit comme prévu.

---

## 5. Conclusion

L'Agent 2 a un comportement hédoniste mais curieux :

- Il privilégie les interactions plaisantes
- Il apprend par exploration
- Il évite de rester bloqué même si la situation est “bonne”, grâce à l'ennui

Ce comportement est plus réaliste, car il combine recherche de plaisir et besoin de nouveauté.
