from config import ALPHA, BETA


class ProbabilityCalculator:

    @staticmethod
    def transition_value(edge):

        original = (

            (edge.pheromone ** ALPHA)

            *

            (edge.visibility ** BETA)

        )

        if hasattr(edge, "qos_score"):

            return original * edge.qos_score()

        return original

    @staticmethod
    def routing_probability(edge, neighbour_edges):
        numerator = ProbabilityCalculator.transition_value(edge)

        denominator = 0.0

        for neighbour_edge in neighbour_edges:

            denominator += ProbabilityCalculator.transition_value(
                neighbour_edge
            )

        if denominator <= 0:

            return 0.0

        return numerator / denominator