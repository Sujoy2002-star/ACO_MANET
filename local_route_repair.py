"""
local_route_repair.py

Phase 32
Local Route Repair

Research Version

Features
--------
✓ Local Repair ANT
✓ Link Failure Detection
✓ Repair Request
✓ TTL Based Search
✓ Repair Radius
✓ QoS Aware Repair
"""

from probability import ProbabilityCalculator
from route_cache import RouteCache


# ==========================================================
# Local Repair ANT
# ==========================================================

class LocalRepairAnt:
    """
    Local Route Repair ANT

    Used when a link fails.

    Example

    Original

        0 → 10 → 12 → 18 → X → 19

    Local Repair

        18 → 6 → 19
    """

    def __init__(
        self,
        source,
        destination,
        ttl=5
    ):

        # Repair Start Node

        self.source = source

        # Final Destination

        self.destination = destination

        # Current Position

        self.current_node = source

        # Traversed Path

        self.path = [source]

        # Loop Prevention

        self.visited = {source}

        # Repair TTL

        self.ttl = ttl

        # Hop Count

        self.hops = 0

        # Repair Status

        self.repaired = False

    # ------------------------------------------------------

    def move(self, next_node):
        """
        Move Repair ANT.
        """

        self.current_node = next_node

        self.path.append(next_node)

        self.visited.add(next_node)

        self.hops += 1

        self.ttl -= 1

    # ------------------------------------------------------

    def has_visited(self, node_id):

        return node_id in self.visited

    # ------------------------------------------------------

    def expired(self):
        """
        TTL finished?
        """

        return self.ttl <= 0

    # ------------------------------------------------------

    def repair_complete(self):

        self.repaired = True

    # ------------------------------------------------------

    def __str__(self):

        return (

            f"LocalRepairAnt("

            f"src={self.source}, "

            f"dst={self.destination}, "

            f"hops={self.hops}, "

            f"ttl={self.ttl}"

            f")"

        )


# ==========================================================
# Local Route Repair
# ==========================================================

class LocalRouteRepair:
    """
    Research Version

    Performs local repair
    instead of complete
    route discovery.
    """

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

        # -------------------------
        # Repair Parameters
        # -------------------------

        self.repair_radius = 3

        self.default_ttl = 5

        self.last_repaired_path = None

        self.successful_repairs = 0

        self.failed_repairs = 0

     # ======================================================
    # Link Failure Detection
    # ======================================================

    def detect_failure(
        self,
        node1,
        node2
    ):
        """
        Check whether the link
        between two nodes exists.
        """

        if node1 is None or node2 is None:
            return True

        edge = node1.get_edge(node2)

        if edge is None:

            print()

            print(
                f"Link Failure Detected : "
                f"{node1.node_id} -> {node2.node_id}"
            )

            return True

        return False

    # ======================================================
    # Create Repair ANT
    # ======================================================

    def create_repair_ant(
        self,
        repair_node,
        destination
    ):
        """
        Create Local Repair ANT.
        """

        print()

        print(
            f"Creating Local Repair ANT"
            f" from Node {repair_node}"
        )

        return LocalRepairAnt(

            source=repair_node,

            destination=destination,

            ttl=self.default_ttl

        )

    # ======================================================
    # Repair Request
    # ======================================================

    def repair_request(
        self,
        repair_node,
        destination
    ):
        """
        Start Local Repair.
        """

        ant = self.create_repair_ant(

            repair_node,

            destination

        )

        print()

        print(
            f"Repair Request : "
            f"{repair_node} -> {destination}"
        )

        return ant

    # ======================================================
    # Candidate Selection
    # ======================================================

    def get_candidates(
        self,
        current_node,
        visited
    ):
        """
        Collect neighbour candidates
        for Local Repair.

        Higher QoS routes are
        preferred.
        """

        candidates = []

        neighbour_edges = list(
            current_node.edges.values()
        )

        for neighbour in current_node.neighbors:

            if neighbour.node_id in visited:
                continue

            edge = current_node.get_edge(neighbour)

            if edge is None:
                continue

            probability = (
                ProbabilityCalculator.routing_probability(
                    edge,
                    neighbour_edges
                )
            )

            qos = edge.qos_score()

            score = probability * qos

            candidates.append(

                (

                    score,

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

    # ======================================================
    # QoS-based Local Search
    # ======================================================

    def local_search(
        self,
        current_node,
        visited
    ):
        """
        Return ranked neighbours
        for Local Repair.
        """

        candidates = self.get_candidates(

            current_node,

            visited

        )

        print()

        print(
            "QoS Ranked Local Candidates"
        )

        for score, prob, neighbour, edge in candidates:

            print(

                f"Node {neighbour.node_id}"

                f"  Score={score:.4f}"

                f"  QoS={edge.qos_score():.4f}"

                f"  Prob={prob:.4f}"

            )

        return candidates
    
    # ======================================================
    # Repair Radius Check
    # ======================================================

    def within_radius(self, ant):
        """
        Check whether Repair ANT
        is still inside the
        local repair radius.
        """

        return ant.hops <= self.repair_radius

    # ======================================================
    # TTL Management
    # ======================================================

    def ttl_valid(self, ant):
        """
        Check whether TTL
        has expired.
        """

        return not ant.expired()

    # ======================================================
    # Print Current Status
    # ======================================================

    def print_status(self, ant):
        """
        Display Repair ANT status.
        """

        print()

        print("========== Local Repair Status ==========")

        print(f"Current Node : {ant.current_node}")

        print(f"TTL          : {ant.ttl}")

        print(f"Hop Count    : {ant.hops}")

        print(f"Path         : {' -> '.join(map(str, ant.path))}")

    # ======================================================
    # Save Successful Repair
    # ======================================================

    def save_repair(self, ant):
        """
        Store repaired path.
        """

        self.last_repaired_path = list(ant.path)

        self.successful_repairs += 1

        ant.repair_complete()

    # ======================================================
    # Save Failed Repair
    # ======================================================

    def repair_failed(self):
        """
        Count failed repairs.
        """

        self.failed_repairs += 1

    # ======================================================
    # Repair Statistics
    # ======================================================

    def repair_statistics(self):
        """
        Print repair statistics.
        """

        print()

        print("========== Local Repair Statistics ==========")

        print(
            f"Successful Repairs : {self.successful_repairs}"
        )

        print(
            f"Failed Repairs     : {self.failed_repairs}"
        )

        if self.last_repaired_path is None:

            print("Last Repaired Path : None")

        else:

            print(

                "Last Repaired Path : "

                + " -> ".join(

                    map(str, self.last_repaired_path)

                )

            )

    # ======================================================
    # Reset Statistics
    # ======================================================

    def reset(self):
        """
        Reset Local Repair state.
        """

        self.last_repaired_path = None

        self.successful_repairs = 0

        self.failed_repairs = 0

    # ======================================================
    # String Representation
    # ======================================================

    def __str__(self):

        return (

            f"LocalRouteRepair("

            f"radius={self.repair_radius}, "

            f"ttl={self.default_ttl}, "

            f"success={self.successful_repairs}, "

            f"failed={self.failed_repairs}"

            f")"

        )
    
    # ======================================================
    # Local Repair DFS (Clean Research Version)
    # ======================================================

    def repair_dfs(
        self,
        current,
        destination,
        ant,
        blocked_edges=None
    ):
        """
        Loop-Free Local DFS

        Returns
        -------
        True  -> Repair Successful
        False -> Repair Failed
        """
        # --------------------------------------------
        # Initialize Blocked Links
        # --------------------------------------------

        if blocked_edges is None:
            blocked_edges = set()

        # --------------------------------------------
        # TTL Check
        # --------------------------------------------

        if ant.expired():

            print()
            print("Repair ANT TTL Expired")

            self.repair_failed()

            return False

        # --------------------------------------------
        # Repair Radius Check
        # --------------------------------------------

        if ant.hops > self.repair_radius:

            print()
            print("Repair Radius Exceeded")

            self.repair_failed()

            return False

        # --------------------------------------------
        # Destination Reached
        # --------------------------------------------

        if current.node_id == destination.node_id:

            ant.repair_complete()

            self.save_repair(ant)

            print()
            print("========================================")
            print(" Local Route Successfully Repaired ")
            print("========================================")

            print()

            print(
                "Repair Path :",
                " -> ".join(map(str, ant.path))
            )

            return True

        # --------------------------------------------
        # Current Repair Status
        # --------------------------------------------

        self.print_status(ant)

        # --------------------------------------------
        # QoS Candidate Selection
        # --------------------------------------------

        candidates = self.get_candidates(

            current,

            ant.visited

        )

        # --------------------------------------------
        # Dead-End Check
        # --------------------------------------------

        if not candidates:

            print()

            print(

                f"Dead End at Node "

                f"{current.node_id}"

            )

            self.repair_failed()

            return False

        # --------------------------------------------
        # Candidate Information
        # --------------------------------------------

        print()

        print("QoS Ranked Repair Candidates")

        for score, probability, neighbour, edge in candidates:

            print(

                f"Node {neighbour.node_id}"

                f"  Score={score:.4f}"

                f"  QoS={edge.qos_score():.4f}"

                f"  Prob={probability:.4f}"

            )

        # --------------------------------------------
        # DFS Candidate Traversal
        # --------------------------------------------

        for score, probability, neighbour, edge in candidates:

            edge_key = tuple(

                sorted(

                    (

                        current.node_id,

                        neighbour.node_id

                    )

                )

            )

            # --------------------------------------------
            # Ignore Temporary Blocked Link
            # --------------------------------------------

            if edge_key in blocked_edges:

                print()

                print(
                    f"Blocked Link : "
                    f"{current.node_id}"
                    f" -> "
                    f"{neighbour.node_id}"
                )

                continue

            # --------------------------------------------
            # Edge Validation
            # --------------------------------------------

            if edge is None:

                print()

                print(
                    f"Invalid Edge : "
                    f"{current.node_id}"
                    f" -> "
                    f"{neighbour.node_id}"
                )

                continue

            # --------------------------------------------
            # Failed Link Detection
            # --------------------------------------------

            if getattr(edge, "failed", False):

                print()

                print(
                    f"Failed Link : "
                    f"{current.node_id}"
                    f" -> "
                    f"{neighbour.node_id}"
                )

                blocked_edges.add(edge_key)

                continue

            # --------------------------------------------
            # Loop Prevention
            # --------------------------------------------

            if ant.has_visited(neighbour.node_id):

                continue

            # --------------------------------------------
            # Save ANT State
            # --------------------------------------------

            old_path = list(ant.path)

            old_visited = set(ant.visited)

            old_current = ant.current_node

            old_hops = ant.hops

            old_ttl = ant.ttl

            # --------------------------------------------
            # Forward Repair ANT
            # --------------------------------------------

            ant.move(

                neighbour.node_id

            )

            print()

            print(

                f"Forward Repair ANT : "

                f"{current.node_id}"

                f" -> "

                f"{neighbour.node_id}"

            )

            # --------------------------------------------
            # Recursive DFS
            # --------------------------------------------

            success = self.repair_dfs(

                current=neighbour,

                destination=destination,

                ant=ant,

                blocked_edges=blocked_edges

            )

            # --------------------------------------------
            # Route Successfully Repaired
            # --------------------------------------------

            if success:

                return True
            
            # --------------------------------------------
            # Backtracking
            # --------------------------------------------

            print()

            print(

                f"Backtracking : "

                f"{neighbour.node_id}"

                f" -> "

                f"{current.node_id}"

            )

            # Restore ANT State

            ant.path = old_path

            ant.visited = old_visited

            ant.current_node = old_current

            ant.hops = old_hops

            ant.ttl = old_ttl

        # --------------------------------------------
        # Alternative Route Search
        # --------------------------------------------

        print()

        print(

            f"No Successful Route from Node "

            f"{current.node_id}"

        )

        print("Searching Alternative Candidate...")

        alternative_found = False

        for score, probability, neighbour, edge in candidates:

            edge_key = tuple(

                sorted(

                    (

                        current.node_id,

                        neighbour.node_id

                    )

                )

            )

            if edge_key in blocked_edges:
                continue

            if neighbour.node_id in ant.visited:
                continue

            print(

                f"Alternative : "

                f"{current.node_id}"

                f" -> "

                f"{neighbour.node_id}"

            )

            alternative_found = True

            break

        # --------------------------------------------
        # Smart Retry Decision
        # --------------------------------------------

        if alternative_found:

            print()

            print("Alternative Route Available")

        else:

            print()

            print("No Alternative Route Found")

            self.repair_failed()

        # --------------------------------------------
        # Final Backtracking Optimization
        # --------------------------------------------

        if len(ant.path) > 1:

            ant.path.pop()

            ant.current_node = ant.path[-1]

            ant.hops = max(0, ant.hops - 1)

            ant.ttl += 1

        # --------------------------------------------
        # Dead-End Recovery
        # --------------------------------------------

        print()

        print(

            f"Dead End at Node "

            f"{current.node_id}"

        )

        print("Returning to Previous Node")

        return False
    
        # ======================================================
    # Public API
    # Local Route Repair
    # ======================================================

    def repair(
        self,
        repair_node_id,
        destination_id,
        blocked_edges=None
    ):
        """
        Public Local Route Repair API

        Parameters
        ----------
        repair_node_id : int
            Node where repair starts.

        destination_id : int
            Final destination.

        blocked_edges : set
            Failed links.

        Returns
        -------
        list | None
            Repaired path if successful,
            otherwise None.
        """

        if blocked_edges is None:
            blocked_edges = set()

        # --------------------------------------------
        # Lookup Nodes
        # --------------------------------------------

        repair_node = self.network.get_node(
            repair_node_id
        )

        destination = self.network.get_node(
            destination_id
        )

        if repair_node is None:

            print()

            print("Invalid Repair Node")

            return None

        if destination is None:

            print()

            print("Invalid Destination")

            return None

        # --------------------------------------------
        # Start Local Repair
        # --------------------------------------------

        print()

        print("========================================")
        print(" Starting Local Route Repair ")
        print("========================================")

        ant = self.create_repair_ant(
            repair_node_id,
            destination_id
        )

        # --------------------------------------------
        # Run DFS
        # --------------------------------------------

        success = self.repair_dfs(

            current=repair_node,

            destination=destination,

            ant=ant,

            blocked_edges=blocked_edges

        )

        # --------------------------------------------
        # Repair Failed
        # --------------------------------------------

        if not success:

            print()

            print("Local Repair Failed")

            self.repair_statistics()

            return None

        # --------------------------------------------
        # Save Route Cache
        # --------------------------------------------

        self.route_cache.add_route(

            destination=destination_id,

            path=ant.path,

            qos_score=float(len(ant.path))

        )

        # --------------------------------------------
        # Print Result
        # --------------------------------------------

        print()

        print("========================================")
        print(" Local Repair Successful ")
        print("========================================")

        print()

        print(
            "Repaired Path :",
            " -> ".join(map(str, ant.path))
        )

        print()

        print(
            "Hop Count :",
            len(ant.path) - 1
        )

        self.repair_statistics()

        return ant.path

            