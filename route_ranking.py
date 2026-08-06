"""
route_ranking.py

ARA MANET Routing Version 2.0

Research Paper Version

Multi-QoS Route Ranking
"""

from config import (
    ALPHA_BANDWIDTH,
    ALPHA_DELAY,
    ALPHA_STABILITY,
    ALPHA_BUFFER,
)


class RouteRanking:
    """
    Multi-QoS Route Ranking

    Higher score = Better route
    """

    def __init__(self):

        self.bandwidth_weight = ALPHA_BANDWIDTH
        self.delay_weight = ALPHA_DELAY
        self.stability_weight = ALPHA_STABILITY
        self.buffer_weight = ALPHA_BUFFER

    # =====================================================

    def score(self, ant):
        """
        Calculate Route Score.
        """

        if ant.total_delay <= 0:
            return 0.0

        numerator = (

            (ant.minimum_bandwidth ** self.bandwidth_weight)

            *

            (ant.minimum_stability ** self.stability_weight)

            *

            (ant.minimum_buffer ** self.buffer_weight)

        )

        denominator = (

            ant.total_delay ** self.delay_weight

        )

        if denominator <= 0:
            denominator = 1

        return numerator / denominator

    # =====================================================

    def sort_routes(self, ants):
        """
        Sort ants by QoS score.
        """

        return sorted(

            ants,

            key=self.score,

            reverse=True

        )

    # =====================================================

    def best_route(self, ants):
        """
        Return best route.
        """

        if len(ants) == 0:
            return None

        return self.sort_routes(ants)[0]

    # =====================================================

    def print_ranking(self, ants):

        print()

        print("========== Route Ranking ==========")

        ranked = self.sort_routes(ants)

        if len(ranked) == 0:

            print("No Routes")

            return

        for index, ant in enumerate(ranked, start=1):

            print(

                f"{index}. "

                f"Score={self.score(ant):.2f} "

                f"Path={ant.path}"

            )