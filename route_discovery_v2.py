"""
route_discovery_v2.py

ARA MANET Routing Version 2.0

Research Paper Version

Multiple Forward Ant Based
Reactive Route Discovery
"""
from route_cache import RouteCache
from probability import ProbabilityCalculator
from multiple_fant import MultipleForwardAnts
from rrep_ant import RREPAnt
import random


class RouteDiscoveryV2:
    """
    Research Version

    Multiple Forward Ant Route Discovery

    Version 2.0
    """

    # =====================================================

    def __init__(self, network):

        self.network = network

        self.route_cache = RouteCache()

        self.ant_manager = MultipleForwardAnts()

        self.forward_ants = []

        self.successful_ants = []

        self.failed_ants = []

    # =====================================================

    def reset(self):
        """
        Reset all temporary data.
        """

        self.forward_ants.clear()

        self.successful_ants.clear()

        self.failed_ants.clear()

    # =====================================================

    def get_node(self, node_id):

        return self.network.get_node(node_id)

    # =====================================================

        # =====================================================

    def choose_next_hop(self, node, ant):

        candidates = []

        total = 0.0

        for neighbor in node.neighbors:

            if ant.has_visited(neighbor.node_id):
                continue

            edge = node.get_edge(neighbor)

            if edge is None:
                continue

            probability = ProbabilityCalculator.routing_probability(
                edge,
                list(node.edges.values())
            )

            if probability <= 0:
                continue

            candidates.append(
                (
                    neighbor,
                    edge,
                    probability
                )
            )

            total += probability

        if len(candidates) == 0:
            return None, None

        r = random.uniform(0, total)

        cumulative = 0.0

        for neighbor, edge, probability in candidates:

            cumulative += probability

            if cumulative >= r:
                return neighbor, edge

        return candidates[-1][0], candidates[-1][1]

        # ------------------------------------
        # Build candidate list
        # ------------------------------------

        for neighbor in node.neighbors:

            if ant.has_visited(neighbor.node_id):
                continue

            edge = node.get_edge(neighbor)

            if edge is None:
                continue

            probability = ProbabilityCalculator.routing_probability(
            edge,
            list(node.edges.values())
            )

            if probability <= 0:
                continue

                candidates.append(
                    (
                        neighbor,
                        edge,
                        probability
                    )
                )

            total_probability += probability

        # No candidate

            if len(candidates) == 0:

                return None, None

        # ------------------------------------
        # Roulette Wheel Selection
        # ------------------------------------

        r = random.uniform(
            0,
            total_probability
        )

        cumulative = 0.0

        for neighbor, edge, probability in candidates:

            cumulative += probability

            if cumulative >= r:

                return neighbor, edge

            # Fallback

            neighbor, edge, _ = candidates[-1]

            return neighbor, edge

    # =====================================================

    def ant_statistics(self):

        print()

        print("====================================")

        print(" Multiple Forward Ant Statistics ")

        print("====================================")

        print("Generated :", len(self.forward_ants))

        print("Successful:", len(self.successful_ants))

        print("Failed    :", len(self.failed_ants))

        print("====================================")

    # =====================================================

    def print_successful_routes(self):

        print()

        print("========== Successful Routes ==========")

        if len(self.successful_ants) == 0:

            print("None")

            return

        for ant in self.successful_ants:

            print()

            print(ant)

            print("Path :", ant.path)

    # =====================================================
    # Segment-2
    # Multiple Forward Ant Traversal
    # =====================================================

    def discover_with_ant(self, ant):
        """
        Discover route using a single Forward Ant.

        Returns
        -------
        bool
            True  -> Destination reached
            False -> Route failed
        """

        source = self.get_node(ant.source)

        destination = self.get_node(ant.destination)

        if source is None or destination is None:
            return False

        current = source

        # ---------------------------------------------
        # Traverse until destination reached
        # ---------------------------------------------

        while current.node_id != destination.node_id:

            neighbor, edge = self.choose_next_hop(
                current,
                ant
            )

            # No neighbour available

            if neighbor is None:

                self.failed_ants.append(ant)

                return False

            # -----------------------------------------
            # Collect QoS
            # -----------------------------------------

            ant.visit_edge(
                neighbor.node_id,
                edge
            )

            current = neighbor

        # ---------------------------------------------
        # Destination reached
        # ---------------------------------------------

        ant.route_found()

        self.successful_ants.append(
            ant
        )

        return True

    # =====================================================

    def discover_all(self):
    

        self.successful_ants.clear()

        self.failed_ants.clear()

        for ant in self.forward_ants:

            self.discover_with_ant(ant)

        print()

    # =====================================================

    def generate_forward_ants(
        self,
        source,
        destination
    ):
        """
        Generate Multiple
        Forward Ants.
        """

        self.forward_ants = self.ant_manager.generate(
            source,
            destination
        )

        return self.forward_ants

    # =====================================================

    def successful_count(self):

        return len(
            self.successful_ants
        )

    # =====================================================

    def failed_count(self):

        return len(
            self.failed_ants
        )

    # =====================================================

    def print_failed_routes(self):

        print()

        print("========== Failed Ants ==========")

        if len(self.failed_ants) == 0:

            print("None")

            return

        for ant in self.failed_ants:

            print(ant)


    # =====================================================
    # Segment-3
    # QoS Evaluation and Best Ant Selection
    # =====================================================

    def calculate_qos_score(self, ant):
        """
        QoS Score

        Higher score = Better route
        """

        if ant.total_delay <= 0:
            return 0.0

        score = (

            ant.minimum_bandwidth

            *

            ant.minimum_stability

            *

            ant.minimum_buffer

        ) / ant.total_delay

        return score

    # =====================================================

    def select_best_ant(self):
    

            if not self.successful_ants:
                return None

                best_ant = None
                best_score = -1

            for ant in self.successful_ants:

                score = self.calculate_qos_score(ant)

            if score > best_score:

                best_score = score
                best_ant = ant

            return best_ant
    # =====================================================

    def create_rrep(self, ant):
        """
        Create Backward Ant
        from the selected
        Forward Ant.
        """

        if ant is None:

            return None

        return RREPAnt(ant)

    # =====================================================

    def discover(self, source_id, destination_id):
    

        self.reset()

        self.generate_forward_ants(
            source_id,
            destination_id
        )

        self.discover_all()

    # -----------------------------
    # Route Cache
    # -----------------------------

        self.route_cache.clear()

        for ant in self.successful_ants:

            score = self.calculate_qos_score(ant)

            self.route_cache.add_route(
            ant.destination,
            ant.path,
            score
        )

        print()

        self.route_cache.print_cache()

        self.ant_statistics()

        self.print_successful_routes()

        self.print_failed_routes()

        best_ant = self.select_best_ant()

        if best_ant is None:

            print()
            print("No Route Found")
            return None

        print()
        print("========== Best Route ==========")

        print(best_ant)

        print()

        print("Path :", best_ant.path)

        print()

        print(
            "QoS Score :",
            round(
            self.calculate_qos_score(best_ant),
            2
        )
    )

        return self.create_rrep(best_ant)

    # ------------------------------------
    # Store every successful route
    # ------------------------------------

        self.route_cache.clear()

        for ant in self.successful_ants:

            score = self.calculate_qos_score(ant)

        self.route_cache.add_route(
            ant.destination,
            ant.path,
            score
        )

        print()

        self.route_cache.print_cache()

        self.ant_statistics()

        self.print_successful_routes()

        self.print_failed_routes()

        best_ant = self.select_best_ant()

        if best_ant is None:

            print()

        print("No Route Found")

        return None

        print()

        print("========== Best Route ==========")

        print(best_ant)

        print()

        print("Path :", best_ant.path)

        print()

        print(
        "QoS Score :",
        round(
        self.calculate_qos_score(best_ant),2
        )
    )

        return self.create_rrep(best_ant)