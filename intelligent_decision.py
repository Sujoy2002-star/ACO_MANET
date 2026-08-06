"""
intelligent_decision.py

ARA MANET Routing Version 2.0

Research Version

Intelligent Decision Engine
"""

from dynamic_weight import DynamicWeight
from hybrid_routing import HybridRouting


class IntelligentDecisionEngine:

    def __init__(self, network):

        self.network = network

        self.weight = DynamicWeight()

        self.hybrid = HybridRouting(network)

    # =====================================

    def decide(

        self,

        node,

        avg_energy,

        congestion

    ):

        self.weight.update(

            avg_energy,

            congestion

        )

        neighbor, edge, score = \
        self.hybrid.best_neighbor(node)

        return (

            neighbor,

            edge,

            score,

            self.weight.weights()

        )

    # =====================================

    def print_result(

        self,

        result

    ):

        neighbor, edge, score, weights = result

        print()

        print("========== Intelligent Decision ==========")

        if neighbor is None:

            print("No Neighbor Found")

            return

        print("Selected Neighbor :", neighbor.node_id)

        print("Hybrid Score      :", round(score, 4))

        print()

        print("Current Weights")

        for key, value in weights.items():

            print(

                f"{key:12}",

                ":",

                round(value, 2)

            )

