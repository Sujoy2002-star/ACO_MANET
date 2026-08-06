"""
route_discovery.py

ARA MANET Routing

Research Version
Clean Rewrite

Phase 29
"""
from multipath_route_discovery import MultipathRouteDiscovery
from mobility_prediction import MobilityPrediction
from probability import ProbabilityCalculator

from rreq_ant import RREQAnt
from rrep_ant import RREPAnt

from route_cache import RouteCache


class RouteDiscovery:
    """
    ARA Route Discovery

    Features
    --------
    ✓ DFS Route Discovery
    ✓ QoS Aware
    ✓ Loop Free
    ✓ Backtracking
    ✓ Route Cache
    """

    # =====================================================

    def __init__(
        self,
        network,
        route_cache=None
    ):

        self.network = network

        if route_cache is None:

            self.route_cache = RouteCache()

        else:

            self.route_cache = route_cache

# ---------------------------------------------
# Multipath Discovery
# ---------------------------------------------

            self.multipath = MultipathRouteDiscovery(

                network=self.network,

                route_cache=self.route_cache

            )


    # ======================================================
    # Mobility Aware Route Ranking
    # ======================================================

    def adaptive_route_score(
        self,
        edge,
        probability
    ):

        qos = edge.qos_score()

        mobility = edge.mobility_score

        return probability * qos * mobility

    # =====================================================
    # Adaptive QoS Candidate Ranking
    # =====================================================

    def sort_candidates_by_qos(
        self,
        current_node,
        candidates
    ):
        """
        Rank neighbours using Adaptive QoS.
        """

        ranked = []

        for neighbour in candidates:

            edge = current_node.get_edge(
                neighbour
            )

            if edge is None:
                continue

            ranked.append(

                (

                    edge.qos_score(),

                    neighbour,

                    edge

                )

            )

        ranked.sort(

            key=lambda x: x[0],

            reverse=True

        )

        return ranked

    # =====================================================
    # Greedy Next Hop
    # =====================================================

        def choose_next_hops(self, node, visited):

            candidates = []

            neighbour_edges = list(node.edges.values())

            for neighbour in node.neighbors:

                if neighbour.node_id in visited:
                    continue

                edge = node.get_edge(neighbour)

                if edge is None:
                    continue

                probability = ProbabilityCalculator.routing_probability(

                    edge,

                    neighbour_edges

                )

                adaptive_score = self.adaptive_route_score(

                    edge,

                    probability

                )

                candidates.append(

                    (

                        adaptive_score,

                        probability,

                        neighbour,

                        edge

                    )

                )

            candidates.sort(

                key=lambda x: x[0],

                reverse=True

            )

            return candidates

    # =====================================================
    # DFS Candidate Selection
    # =====================================================

    def choose_next_hops(
        self,
        node,
        visited
    ):

        candidates = []

        for neighbour in node.neighbors:

            if neighbour.node_id in visited:
                continue

            candidates.append(
                neighbour
            )

        return self.sort_candidates_by_qos(

            node,

            candidates

        )
    
    # =====================================================
    # Recursive DFS Search
    # =====================================================

    def _dfs_search(
        self,
        current,
        destination,
        rreq,
        visited,
        blocked_edges=None
    ):
        """
        Loop-Free DFS with Backtracking.

        Returns
        -------
        True  -> Route Found
        False -> Dead End
        """

        if blocked_edges is None:
            blocked_edges = set()

        # -------------------------------------------------
        # Destination Reached
        # -------------------------------------------------

        if current.node_id == destination.node_id:

            print()
            print(f"Destination {destination.node_id} Reached")

            return True

        # -------------------------------------------------
        # Mark Current Node
        # -------------------------------------------------

        visited.add(current.node_id)

        print()
        print(f"DFS Visiting Node {current.node_id}")

        # -------------------------------------------------
        # QoS Ranked Candidates
        # -------------------------------------------------

        candidates = self.choose_next_hops(
            current,
            visited
        )

        if len(candidates) == 0:

            print(
                f"Dead End at Node {current.node_id}"
            )

            visited.remove(current.node_id)

            return False

            print("QoS Ranked Neighbours")

            for adaptive_score, probability, neighbour, edge in candidates:

                print(
                    f"Node {neighbour.node_id}"
                    f"  QoS={score:.4f}"
                )

        # -------------------------------------------------
        # Explore Every Candidate
        # -------------------------------------------------

        for score, neighbour, edge in candidates:

            edge_key = tuple(
                sorted(
                    (
                        current.node_id,
                        neighbour.node_id
                    )
                )
            )

            # Ignore Blocked Link

            if edge_key in blocked_edges:
                continue

            # ---------------------------------------------
            # Save ANT State
            # ---------------------------------------------

            old_path = list(rreq.path)

            old_visited = set(rreq.visited)

            old_hops = rreq.hops

            old_current = rreq.current_node

            old_previous = rreq.previous_node

            old_bw = rreq.minimum_bandwidth

            old_delay = rreq.total_delay

            old_stability = rreq.minimum_stability

            old_buffer = rreq.minimum_buffer

            # ---------------------------------------------
            # Move Forward ANT
            # ---------------------------------------------

            rreq.visit_edge(
                neighbour.node_id,
                edge
            )

            print(
                f"Forward ANT : "
                f"{current.node_id}"
                f" -> "
                f"{neighbour.node_id}"
            )

            # ---------------------------------------------
            # Recursive DFS
            # ---------------------------------------------

            success = self._dfs_search(

                current=neighbour,

                destination=destination,

                rreq=rreq,

                visited=visited,

                blocked_edges=blocked_edges

            )

            # ---------------------------------------------
            # Route Found
            # ---------------------------------------------

            if success:

                return True

            # ---------------------------------------------
            # BACKTRACK
            # ---------------------------------------------

            print(
                f"Backtracking : "
                f"{neighbour.node_id}"
                f" -> "
                f"{current.node_id}"
            )

            rreq.path = old_path

            rreq.visited = old_visited

            rreq.hops = old_hops

            rreq.current_node = old_current

            rreq.previous_node = old_previous

            rreq.minimum_bandwidth = old_bw

            rreq.total_delay = old_delay

            rreq.minimum_stability = old_stability

            rreq.minimum_buffer = old_buffer

        # -------------------------------------------------
        # All Candidates Failed
        # -------------------------------------------------

        visited.remove(current.node_id)

        return False
    
    # =====================================================
    # Route Discovery
    # =====================================================

    def discover(
        self,
        source_id,
        destination_id,
        blocked_edges=None
    ):
        """
        Main Route Discovery Function
        """

        if blocked_edges is None:
            blocked_edges = set()

        # ---------------------------------------------
        # Source / Destination Lookup
        # ---------------------------------------------

        source = self.network.get_node(source_id)

        destination = self.network.get_node(destination_id)

        if source is None or destination is None:

            print("Invalid Source/Destination")

            return None

        print()
        print("========================================")
        print("Starting Route Discovery (DFS)")
        print("========================================")

        # ---------------------------------------------
        # Create Forward ANT
        # ---------------------------------------------

        rreq = RREQAnt(
            source_id,
            destination_id
        )

        visited = set()

        # ---------------------------------------------
        # DFS Search
        # ---------------------------------------------

        success = self._dfs_search(

            current=source,

            destination=destination,

            rreq=rreq,

            visited=visited,

            blocked_edges=blocked_edges

        )

        # ---------------------------------------------
        # Route Not Found
        # ---------------------------------------------

        if not success:

            print()
            print("Route Discovery Failed")

            return None

        # ---------------------------------------------
        # Route Found
        # ---------------------------------------------

        rreq.route_found()

        # ---------------------------------------------
        # Remove Duplicate Nodes
        # ---------------------------------------------

        rreq.path = self.sanitize_path(
            rreq.path
        )

        rreq.hops = len(rreq.path) - 1

        # ---------------------------------------------
        # QoS Score
        # ---------------------------------------------

        qos_score = self.calculate_qos_score(
            rreq
        )

        # ---------------------------------------------
        # Route Cache
        # ---------------------------------------------

        self.route_cache.add_route(

            destination=rreq.destination,

            path=rreq.path,

            qos_score=qos_score

        )

        # ---------------------------------------------
        # Print Summary
        # ---------------------------------------------

        print()
        print("========================================")
        print(" Forward Route Found ")
        print("========================================")

        print()

        print(
            "Selected Path"
        )

        print(
            " -> ".join(
                map(str, rreq.path)
            )
        )

        print()

        print(
            "Hop Count :",
            rreq.hops
        )

        print(
            "QoS Score :",
            round(qos_score, 2)
        )

        print()

        print(
            "Route Cache Updated"
        )

        # ---------------------------------------------
        # Create Backward ANT
        # ---------------------------------------------

        rrep = RREPAnt(rreq)

        print()

        print("Backward ANT")

        print(rrep)

        return rrep
    
    # =====================================================
    # QoS Score Calculation
    # =====================================================

    def calculate_qos_score(self, rreq):
        """
        Calculate QoS Score of discovered path.

        Higher Score = Better Route
        """

        if len(rreq.path) <= 1:
            return 0.0

        total_bandwidth = 0.0
        total_delay = 0.0
        total_stability = 0.0

        links = 0

        for i in range(len(rreq.path) - 1):

            node1 = self.network.get_node(
                rreq.path[i]
            )

            node2 = self.network.get_node(
                rreq.path[i + 1]
            )

            if node1 is None or node2 is None:
                continue

            edge = node1.get_edge(node2)

            if edge is None:
                continue

            total_bandwidth += edge.bandwidth
            total_delay += edge.delay
            total_stability += edge.stability

            links += 1

        if links == 0:
            return 0.0

        avg_bandwidth = total_bandwidth / links
        avg_delay = total_delay / links
        avg_stability = total_stability / links

        score = (

            0.40 * avg_bandwidth +

            0.40 * avg_stability +

            0.20 * (100 - avg_delay)

        )

        return round(score, 2)

    # =====================================================
    # Remove Duplicate Nodes
    # =====================================================

    def sanitize_path(self, path):
        """
        Remove duplicate nodes
        while preserving order.
        """

        cleaned = []

        visited = set()

        for node in path:

            if node not in visited:

                cleaned.append(node)

                visited.add(node)

        return cleaned

    # =====================================================
    # Build Backward ANT
    # =====================================================

    def build_rrep(self, rreq):
        """
        Build Backward ANT
        and update Route Cache.
        """

        score = self.calculate_qos_score(rreq)

        self.route_cache.add_route(

            destination=rreq.destination,

            path=rreq.path,

            qos_score=score

        )

        return RREPAnt(rreq)
    
# =====================================================
# Multipath Route Discovery
# =====================================================

def discover_multipath(
    self,
    source_id,
    destination_id
):
    """
    Discover multiple routes.
    """

    print()

    print("========================================")

    print(" Multipath Route Discovery ")

    print("========================================")

    routes = self.multipath.discover_routes(

        source_id,

        destination_id

    )

    if not routes:

        print()

        print("No Multipath Route Found")

        return []

    print()

    print(

        f"Discovered "

        f"{len(routes)} Routes"

    )

    return routes

# =====================================================
# Primary Route
# =====================================================

def get_primary_route(self):

    return self.multipath.primary_route

# =====================================================
# Backup Routes
# =====================================================

def get_backup_routes(self):

    return self.multipath.backup_routes

# =====================================================
# Multipath Statistics
# =====================================================

def print_multipath_statistics(self):

    self.multipath.statistics()

    # =====================================================
    # Print Route Cache
    # =====================================================

    def print_cache(self):

        self.route_cache.print_cache()

    # =====================================================
    # Route Statistics
    # =====================================================

    def route_statistics(self, rreq):

        print()

        print("========== Route Statistics ==========")

        print("Source       :", rreq.source)

        print("Destination  :", rreq.destination)

        print("Hop Count    :", rreq.hops)

        print("Bandwidth    :", round(rreq.minimum_bandwidth, 2))

        print("Delay        :", round(rreq.total_delay, 2))

        print("Stability    :", round(rreq.minimum_stability, 2))

        print("Buffer       :", round(rreq.minimum_buffer, 2))

        print("QoS Score    :", self.calculate_qos_score(rreq))

# =====================================================
# Reset
# =====================================================

def reset(self):
    """
    Reset Route Discovery state.
    """
    self.route_cache.clear()


# =====================================================
# String
# =====================================================

def __str__(self):

    return (
        f"RouteDiscovery("
        f"Routes={len(self.route_cache)}"
        f")"
    )