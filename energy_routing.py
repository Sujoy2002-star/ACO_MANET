"""
energy_routing.py

ARA MANET Routing Version 2.0

Energy Aware Route Selection
"""

from energy_model import EnergyModel


class EnergyAwareRouting:

    """
    Select neighbour considering
    remaining node energy.
    """

    LOW_ENERGY = 20

    def __init__(self, network):

        self.network = network
        self.energy = EnergyModel(network)

    # =====================================================

    def valid_neighbors(self, node):

        neighbors = []

        for neighbor in node.neighbors:

            if getattr(neighbor, "energy", 100) >= self.LOW_ENERGY:

                neighbors.append(neighbor)

        return neighbors

    # =====================================================

    def best_neighbor(self, node):

        candidates = self.valid_neighbors(node)

        if len(candidates) == 0:

            return None

        best = candidates[0]

        for n in candidates:

            if n.energy > best.energy:

                best = n

        return best

    # =====================================================

    def print_candidates(self, node):

        print()
        print("========== Energy Aware Routing ==========")

        for n in self.valid_neighbors(node):

            print(

                f"{node.node_id} -> {n.node_id}"

                f"  Energy={n.energy}%"

            )