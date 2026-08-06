"""
hybrid_routing.py

ARA MANET Routing Version 2.0

Hybrid Decision Engine
"""

from probability import ProbabilityCalculator


class HybridRouting:

    def __init__(self, network):

        self.network = network

        self.w_pheromone = 0.35
        self.w_energy = 0.25
        self.w_buffer = 0.20
        self.w_stability = 0.20

    # =====================================================

    def edge_score(self, edge, energy):

        pheromone = edge.pheromone

        visibility = edge.visibility

        probability = (
            ProbabilityCalculator.transition_value(edge)
        )

        energy_score = energy / 100.0

        buffer_score = edge.buffer / 100.0

        stability_score = edge.stability / 100.0

        score = (

            self.w_pheromone * probability +

            self.w_energy * energy_score +

            self.w_buffer * buffer_score +

            self.w_stability * stability_score

        )

        return score

    # =====================================================

    def best_neighbor(self, node):

        best_node = None
        best_edge = None

        best_score = -1

        for neighbor in node.neighbors:

            edge = node.get_edge(neighbor)

            if edge is None:
                continue

            energy = getattr(neighbor, "energy", 100)

            score = self.edge_score(
                edge,
                energy
            )

            if score > best_score:

                best_score = score

                best_node = neighbor

                best_edge = edge

        return best_node, best_edge, best_score