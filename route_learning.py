"""
route_learning.py

ARA MANET Routing Version 2.0

Route Learning Module
"""


class RouteLearning:

    def __init__(self):

        self.history = {}

    # ===========================================

    def reward(self, path):

        key = tuple(path)

        self.history[key] = self.history.get(key, 0) + 1

    # ===========================================

    def penalty(self, path):

        key = tuple(path)

        self.history[key] = self.history.get(key, 0) - 1

    # ===========================================

    def score(self, path):

        return self.history.get(tuple(path), 0)

    # ===========================================

    def best_route(self):

        if not self.history:
            return None

        return max(
            self.history.items(),
            key=lambda x: x[1]
        )

    # ===========================================

    def print_history(self):

        print()
        print("========== Route Learning ==========")

        if not self.history:

            print("Empty")
            return

        for path, score in self.history.items():

            print(list(path), "Score =", score)