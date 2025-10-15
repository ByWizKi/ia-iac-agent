#!/usr/bin/env python
# Olivier Georgeon, 2021.
# This code is used to teach Developmental AI.

# TODO: Uncomment the environment to test your agent in one of these more complex environment
from turtlepy_enacter import TurtlePyEnacter
# from PetitCatEnacter import PetitCatEnacter
# from turtlesim_enacter import TurtleSimEnacter # requires ROS


class Agent:
    def __init__(self, _valence_table, boredom_threshold=4, default_anticipation=0):
        """ Creating our agent """
        self._valence_table = _valence_table
        self._action = None
        self._anticipated_outcome = None

        # Memory of the last known outcome for each action
        self._memory = {0: None, 1: None}

        # Boredom and prediction tracking
        self._correct_streak = 0
        self._bored = False
        self._boredom_threshold = boredom_threshold
        self._default_anticipation = default_anticipation

    def _predict_outcome(self, action):
        """ Predict outcome based on memory, or return default if unknown """
        return self._memory[action] if self._memory[action] is not None else self._default_anticipation

    def _best_action_by_expected_valence(self):
        """ Choose action that maximizes expected valence based on anticipated outcome """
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

    def action(self, _outcome):
        """ tracing the previous cycle """
        if self._action is not None:
            anticipation_correct = (self._anticipated_outcome == _outcome)
            valence = self._valence_table[self._action][_outcome]

            # Update memory with the new outcome
            self._memory[self._action] = _outcome

            # Update boredom state
            if anticipation_correct:
                self._correct_streak += 1
            else:
                self._correct_streak = 0

            self._bored = (self._correct_streak >= self._boredom_threshold)

            print("Action: " + str(self._action) +
                  ", Anticipation: " + str(self._anticipated_outcome) +
                  ", Outcome: " + str(_outcome) +
                  ", Satisfaction: (anticipation: " + str(anticipation_correct) +
                  ", valence: " + str(valence) +
                  ", boredom: " + str(self._bored) + ")")

        # Decide next action
        if self._action is None:
            next_action = 0  # First interaction, pick 0
        else:
            if self._bored:
                next_action = 1 - self._action  # Switch action
                self._bored = False
                self._correct_streak = 0
            else:
                next_action = self._best_action_by_expected_valence()

        # Predict outcome for next action
        next_anticipated_outcome = self._predict_outcome(next_action)

        self._action = next_action
        self._anticipated_outcome = next_anticipated_outcome

        return self._action

class Agent2:
    def __init__(self, _valence_table, boredom_threshold=4, default_anticipation=0):
        """ Agent 2: prefers positive valence interactions unless bored """
        self._valence_table = _valence_table
        self._action = None
        self._anticipated_outcome = None

        # Memory of last known outcome per action
        self._memory = {0: None, 1: None}

        # Boredom management
        self._correct_streak = 0
        self._bored = False
        self._boredom_threshold = boredom_threshold
        self._default_anticipation = default_anticipation

    def _predict_outcome(self, action):
        """ Predict outcome for a given action based on past observation """
        return self._memory[action] if self._memory[action] is not None else self._default_anticipation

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

    def action(self, _outcome):
        """ Agent's main loop: learn, detect boredom, decide next action """
        if self._action is not None:
            anticipation_correct = (self._anticipated_outcome == _outcome)
            valence = self._valence_table[self._action][_outcome]

            # Learn outcome from action
            self._memory[self._action] = _outcome

            # Update correct prediction streak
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

        # Decide next action
        if self._action is None:
            next_action = 0  # First move
        elif self._bored:
            next_action = 1 - self._action  # Switch action to explore
            self._bored = False
            self._correct_streak = 0
        else:
            next_action = self._preferred_action()

        # Predict next outcome
        next_anticipated_outcome = self._predict_outcome(next_action)

        # Update internal state
        self._action = next_action
        self._anticipated_outcome = next_anticipated_outcome

        return self._action


class Agent3:
    def __init__(self, _valence_table, boredom_threshold=4, default_anticipation=0):
        """ Agent 3: similar to Agent 2 but with 3 actions for TurtlePy """
        self._valence_table = _valence_table
        self._action = None
        self._anticipated_outcome = None

        # Memory for each action (0: forward, 1: left, 2: right)
        self._memory = {0: None, 1: None, 2: None}

        self._correct_streak = 0
        self._bored = False
        self._boredom_threshold = boredom_threshold
        self._default_anticipation = default_anticipation

    def _predict_outcome(self, action):
        """ Predict outcome based on memory """
        return self._memory[action] if self._memory[action] is not None else self._default_anticipation

    def _preferred_action(self):
        """ Choose action with best anticipated valence """
        best_val = -float("inf")
        best_action = 0
        for a in [0, 1, 2]:
            o = self._predict_outcome(a)
            val = self._valence_table[a][o]
            if val > best_val:
                best_val = val
                best_action = a
        return best_action

    def action(self, _outcome):
        """ Main loop: learn, get bored, and choose next action """
        if self._action is not None:
            anticipation_correct = (self._anticipated_outcome == _outcome)
            valence = self._valence_table[self._action][_outcome]

            self._memory[self._action] = _outcome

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

        # Decide next action
        if self._action is None:
            next_action = 0
        elif self._bored:
            # Rotate action to explore
            next_action = (self._action + 1) % 3
            self._bored = False
            self._correct_streak = 0
        else:
            next_action = self._preferred_action()

        next_anticipated_outcome = self._predict_outcome(next_action)
        self._action = next_action
        self._anticipated_outcome = next_anticipated_outcome

        return self._action


class Environment1:
    """ In Environment 1, action 0 yields outcome 0, action 1 yields outcome 1 """
    def outcome(self, _action):
        if _action == 0:
            return 0
        else:
            return 1


class Environment2:
    """ In Environment 2, action 0 yields outcome 1, action 1 yields outcome 0 """
    def outcome(self, _action):
        if _action == 0:
            return 1
        else:
            return 0


class Environment3:
    """ Environment 3 yields outcome 1 only when the agent alternates actions 0 and 1 """
    def __init__(self):
        self.previous_action = 0

    def outcome(self, _action):
        _outcome = 1
        if _action == self.previous_action:
            _outcome = 0
        self.previous_action = _action
        return _outcome


# TODO Define the valence of interactions (action, outcome)
# valences = [[-1, 1], [-1, 1]]  # Example: action 0 with outcome 0 = -1, outcome 1 = +1

valences = [[1, -10],  # Action 0 (forward): +1 if no bump, -10 if bump
            [0, -1],   # Action 1 (turn left): neutral if free, small penalty if bump
            [0, -1]]   # Action 2 (turn right): same
# TODO Choose an agent
#a = Agent(valences, boredom_threshold=4, default_anticipation=0)
#a = Agent2(valences, boredom_threshold=4, default_anticipation=0)
a = Agent3(valences, boredom_threshold=4, default_anticipation=0)

# TODO Choose an environment
# e = Environment1()
# e = Environment2()
# e = Environment3()
e = TurtlePyEnacter()
# e = TurtleSimEnacter()

if __name__ == '__main__':
    """ The main loop controlling the interaction of the agent with the environment """
    outcome = 0
    for i in range(20):
        action = a.action(outcome)
        outcome = e.outcome(action)
