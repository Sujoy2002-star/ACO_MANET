"""
mobility_prediction.py

Phase 30.1

Mobility Prediction Module

Research Grade ARA MANET

Predicts future link stability based on
node movement.

Compatible with:
    network.py
    node.py
    edge.py
    adaptive_qos.py
"""

import math


class MobilityPrediction:
    """
    Mobility Prediction Engine

    Computes:

    • Node Speed
    • Relative Velocity
    • Link Lifetime
    • Mobility Score
    """

    # -----------------------------------------
    # Configuration
    # -----------------------------------------

    MAX_SPEED = 20.0

    MAX_DISTANCE = 250.0

    # =========================================

    @staticmethod
    def distance(node1, node2):
        """
        Euclidean distance.
        """

        dx = node1.x - node2.x
        dy = node1.y - node2.y

        return math.sqrt(dx * dx + dy * dy)

    # =========================================

    @staticmethod
    def speed(node):
        """
        Node speed.

        If node has no velocity information,
        assume stationary.
        """

        vx = getattr(node, "vx", 0.0)
        vy = getattr(node, "vy", 0.0)

        return math.sqrt(vx * vx + vy * vy)

    # =========================================

    @staticmethod
    def relative_speed(node1, node2):
        """
        Relative velocity magnitude.
        """

        vx1 = getattr(node1, "vx", 0.0)
        vy1 = getattr(node1, "vy", 0.0)

        vx2 = getattr(node2, "vx", 0.0)
        vy2 = getattr(node2, "vy", 0.0)

        dvx = vx1 - vx2
        dvy = vy1 - vy2

        return math.sqrt(dvx * dvx + dvy * dvy)
    
    # =========================================

    @staticmethod
    def predict_next_position(
        node,
        delta_time=1.0
    ):
        """
        Predict future node position.

        x' = x + vx*t
        y' = y + vy*t
        """

        vx = getattr(node, "vx", 0.0)
        vy = getattr(node, "vy", 0.0)

        future_x = node.x + vx * delta_time
        future_y = node.y + vy * delta_time

        return future_x, future_y

    # =========================================

    @staticmethod
    def predicted_link_lifetime(node1, node2):
        """
        Simple Link Lifetime Prediction.

        Lifetime =
            Remaining Distance
            -------------------
            Relative Speed
        """

        distance = MobilityPrediction.distance(node1, node2)

        remaining = max(
            0.0,
            MobilityPrediction.MAX_DISTANCE - distance
        )

        relative = MobilityPrediction.relative_speed(
            node1,
            node2
        )

        if relative <= 0.0001:

            return 999999.0

        return remaining / relative

    # =========================================

    @staticmethod
    def mobility_score(edge):
        """
        Returns score between 0 and 1.

        Higher score =
        More stable link.
        """

        node1 = edge.node1
        node2 = edge.node2

        lifetime = MobilityPrediction.predicted_link_lifetime(
            node1,
            node2
        )

        score = lifetime / 100.0

        if score > 1.0:
            score = 1.0

        if score < 0.0:
            score = 0.0

        return score
    
    # =========================================

    @staticmethod
    def route_stability(route, network):
        """
        Average mobility score of a route.
        """

        if len(route.path) < 2:
            return 0.0

        total = 0.0
        links = 0

        for i in range(len(route.path) - 1):

            node1 = network.get_node(route.path[i])
            node2 = network.get_node(route.path[i + 1])

            edge = node1.get_edge(node2)

            if edge is None:
                continue

            total += MobilityPrediction.mobility_score(edge)

            links += 1

        if links == 0:
            return 0.0

        return total / links
    
    # =========================================

    @staticmethod
    def predict_route_break(
        route,
        network,
        threshold=0.35
    ):
        """
        Predict future route failure.
        """

        stability = MobilityPrediction.route_stability(
            route,
            network
        )

        return stability < threshold

    # =========================================

    @staticmethod
    def update_edge(edge):
        """
        Update edge mobility score.
        """

        edge.mobility_score = MobilityPrediction.mobility_score(edge)

    # =========================================

    @staticmethod
    def update_network(network):
        """
        Update every edge.
        """

        for edge in network.edges:

            MobilityPrediction.update_edge(edge)

    # =========================================

    @staticmethod
    def print_edge(edge):
        """
        Debug helper.
        """

        print()

        print("--------------------------------")

        print(
            f"{edge.node1.node_id}"
            f" <-> "
            f"{edge.node2.node_id}"
        )

        print(
            "Distance :",
            round(
                MobilityPrediction.distance(
                    edge.node1,
                    edge.node2
                ),
                2
            )
        )

        print(
            "Relative Speed :",
            round(
                MobilityPrediction.relative_speed(
                    edge.node1,
                    edge.node2
                ),
                2
            )
        )

        print(
            "Lifetime :",
            round(
                MobilityPrediction.predicted_link_lifetime(
                    edge.node1,
                    edge.node2
                ),
                2
            )
        )

        print(
            "Mobility Score :",
            round(edge.mobility_score, 4)
        )

        print("--------------------------------")

            # =========================================

    @staticmethod
    def print_route_prediction(
        route,
        network
    ):
        """
        Print mobility prediction.
        """

        stability = MobilityPrediction.route_stability(
            route,
            network
        )

        broken = MobilityPrediction.predict_route_break(
            route,
            network
        )

        print()

        print("========================================")
        print(" Mobility Prediction ")
        print("========================================")

        print(
            "Route :",
            " -> ".join(map(str, route.path))
        )

        print(
            f"Stability : {stability:.4f}"
        )

        print(
            "Prediction :",
            "BROKEN" if broken else "SAFE"
        )