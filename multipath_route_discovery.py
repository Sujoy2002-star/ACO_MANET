from probability import ProbabilityCalculator
from dataclasses import dataclass, field
from typing import List


# ==========================================================
# Multipath Route
# ==========================================================

@dataclass
class MultipathRoute:

    # ---------------------------------------------
    # Route Information
    # ---------------------------------------------

    path: List[int] = field(default_factory=list)

    # ---------------------------------------------
    # QoS Metrics
    # ---------------------------------------------

    qos_score: float = 0.0

    probability: float = 0.0

    pheromone: float = 0.0

    bandwidth: float = 0.0

    delay: float = 0.0

    stability: float = 0.0

    buffer: float = 0.0

    hop_count: int = 0

    # ---------------------------------------------
    # Route Status
    # ---------------------------------------------

    primary: bool = False

    backup: bool = False

    active: bool = False

    discovered: bool = False

    # ---------------------------------------------
    # Helper Functions
    # ---------------------------------------------

    def mark_primary(self):
        """
        Mark this route as Primary Route.
        """

        self.primary = True
        self.backup = False
        self.active = True

    # ------------------------------------------------

    def mark_backup(self):
        """
        Mark as Backup Route.
        """

        self.primary = False
        self.backup = True

    # ------------------------------------------------

    def activate(self):
        """
        Activate Route.
        """

        self.active = True

    # ------------------------------------------------

    def deactivate(self):
        """
        Deactivate Route.
        """

        self.active = False

    # ------------------------------------------------

    def discovered_successfully(self):
        """
        Discovery completed.
        """

        self.discovered = True

    # ------------------------------------------------

    def length(self):
        """
        Number of nodes.
        """

        return len(self.path)

    # ------------------------------------------------

    def is_empty(self):
        """
        Route available?
        """

        return len(self.path) == 0

    # ------------------------------------------------

    def copy(self):
        """
        Deep Copy.
        """

        return MultipathRoute(

            path=list(self.path),

            qos_score=self.qos_score,

            probability=self.probability,

            pheromone=self.pheromone,

            bandwidth=self.bandwidth,

            delay=self.delay,

            stability=self.stability,

            hop_count=self.hop_count,

            primary=self.primary,

            backup=self.backup,

            buffer=self.buffer,

            active=self.active,

            discovered=self.discovered

        )

    # ------------------------------------------------

    def __lt__(self, other):
        """
        Sort by QoS.
        """

        return self.qos_score < other.qos_score
    # ------------------------------------------------

    def __str__(self):

        route = " -> ".join(map(str, self.path))

        role = "PRIMARY"

        if self.backup:
            role = "BACKUP"

        return (

            f"\nMultipathRoute\n"

            f"-------------------------\n"

            f"Role        : {role}\n"

            f"Path        : {route}\n"

            f"Hop Count   : {self.hop_count}\n"

            f"QoS Score   : {self.qos_score:.4f}\n"

            f"Pheromone   : {self.pheromone:.4f}\n"

            f"Probability : {self.probability:.4f}\n"

            f"Bandwidth   : {self.bandwidth:.4f}\n"

            f"Delay       : {self.delay:.4f}\n"

            f"Stability   : {self.stability:.4f}\n"

            f"Active      : {self.active}\n"
            f"Buffer      : {self.buffer:.4f}\n"

        )
    
# ==========================================================
# Multipath Route Discovery
# ==========================================================

class MultipathRouteDiscovery:

    def __init__(
        self,
        network,
        route_cache=None,
        max_routes=3,
        max_backup_routes=3
    ):

        # ---------------------------------------------
        # Network
        # ---------------------------------------------

        self.network = network

        # ---------------------------------------------
        # Route Cache
        # ---------------------------------------------

        self.route_cache = route_cache

        # ---------------------------------------------
        # Multipath Parameters
        # ---------------------------------------------

        self.max_routes = max_routes

        self.max_backup_routes = max_backup_routes

        # Maximum DFS depth

        self.max_depth = 10

        # Maximum Forward ANTs

        self.max_forward_ants = 5

        # QoS ranking enabled

        self.enable_qos = True

        # Diversity filtering

        self.enable_diversity = True

        # Automatic route switching

        self.auto_switch = True

        # ---------------------------------------------
        # Route Storage
        # ---------------------------------------------

        self.routes = []

        self.primary_route = None

        self.backup_routes = []

        # ---------------------------------------------
        # Discovery Statistics
        # ---------------------------------------------

        self.discovery_requests = 0

        self.successful_discoveries = 0

        self.failed_discoveries = 0

        self.total_routes_found = 0

        self.total_forward_ants = 0

        self.duplicate_routes = 0

        self.rejected_routes = 0

        # ---------------------------------------------
        # Current Discovery State
        # ---------------------------------------------

        self.current_source = None

        self.current_destination = None

        self.discovery_finished = False

        # ---------------------------------------------
        # Debug
        # ---------------------------------------------

        print()

        print("========================================")
        print(" Multipath Route Discovery Initialized ")
        print("========================================")

        print(f"Maximum Routes        : {self.max_routes}")
        print(f"Backup Routes         : {self.max_backup_routes}")
        print(f"Maximum Forward ANTs  : {self.max_forward_ants}")
        print(f"Maximum DFS Depth     : {self.max_depth}")

    # -------------------------------------------------

    def reset(self):
        """
        Reset discovery state.
        """

        self.routes.clear()

        self.primary_route = None

        self.backup_routes.clear()

        self.current_source = None

        self.current_destination = None

        self.discovery_finished = False

    # -------------------------------------------------

    def statistics(self):

        def print_cache(self):
            """
            Print Route Cache.
            """

        if self.route_cache is not None:
            self.route_cache.print_cache()

            print()

            print("========== Multipath Statistics ==========")

            print(f"Discovery Requests     : {self.discovery_requests}")

            print(f"Successful Discovery   : {self.successful_discoveries}")

            print(f"Failed Discovery       : {self.failed_discoveries}")

            print(f"Routes Found           : {self.total_routes_found}")

            print(f"Forward ANTs           : {self.total_forward_ants}")

            print(f"Duplicate Routes       : {self.duplicate_routes}")

            print(f"Rejected Routes        : {self.rejected_routes}")


    # ==========================================
    # Primary Route
    # ==========================================

    def get_primary_route(self):
        """
        Return primary route.
        """

        return self.primary_route
    
    # ==========================================
    # Backup Routes
    # ==========================================

    def get_backup_routes(self):
        """
        Return backup routes.
        """

        return self.backup_routes

    # -------------------------------------------------

    def __str__(self):

        return (

            f"MultipathRouteDiscovery("

            f"routes={len(self.routes)}, "

            f"primary={self.primary_route is not None}, "

            f"backups={len(self.backup_routes)}, "

            f"requests={self.discovery_requests}"

            f")"

        )
    
    # ==========================================================
    # Multiple Forward ANT Generator
    # ==========================================================

    def create_forward_ant(
        self,
        source_id,
        destination_id
    ):
        """
        Create a single Forward ANT.
        """

        from rreq_ant import RREQAnt

        ant = RREQAnt(
            source_id,
            destination_id
        )

        self.total_forward_ants += 1

        return ant

    # ----------------------------------------------------------

    def spawn_forward_ants(
        self,
        source_id,
        destination_id
    ):
        """
        Create multiple Forward ANTs.

        Returns
        -------
        list[RREQAnt]
        """

        print()

        print("========================================")
        print(" Creating Multiple Forward ANTs ")
        print("========================================")

        ant_queue = []

        for ant_number in range(self.max_forward_ants):

            ant = self.create_forward_ant(

                source_id,

                destination_id

            )

            ant_queue.append(ant)

            print(

                f"Forward ANT "

                f"{ant_number + 1}"

                f" Created"

            )

        print()

        print(

            f"Total Forward ANTs : "

            f"{len(ant_queue)}"

        )

        return ant_queue

    # ----------------------------------------------------------

    def initialize_discovery(
        self,
        source_id,
        destination_id
    ):
        """
        Initialize Multipath Discovery.
        """

        self.reset()

        self.discovery_requests += 1

        self.current_source = source_id

        self.current_destination = destination_id

        ant_queue = self.spawn_forward_ants(

            source_id,

            destination_id

        )

        print()

        print("Multipath Discovery Initialized")

        print(f"Source      : {source_id}")

        print(f"Destination : {destination_id}")

        return ant_queue

    # ----------------------------------------------------------

    def ant_statistics(self):
        """
        Print Forward ANT statistics.
        """

        print()

        print("========== Forward ANT Statistics ==========")

        print(

            f"Discovery Requests : "

            f"{self.discovery_requests}"

        )

        print(

            f"Forward ANTs       : "

            f"{self.total_forward_ants}"

        )

        print(

            f"Maximum Allowed    : "

            f"{self.max_forward_ants}"

        )

    # ==========================================================
    # Parallel Multipath DFS
    # Part 2A-1
    # ==========================================================

    def multipath_dfs(
        self,
        current,
        destination,
        ant,
        visited,
        current_path,
        depth=0
    ):
        """
        Parallel Multipath DFS

        Returns
        -------
        None

        Every successful path
        is stored inside self.routes.
        """

        # ---------------------------------------------
        # Maximum Route Check
        # ---------------------------------------------

        if len(self.routes) >= self.max_routes:

            return

        # ---------------------------------------------
        # Maximum Depth Check
        # ---------------------------------------------

        if depth >= self.max_depth:

            return

        # ---------------------------------------------
        # Loop Prevention
        # ---------------------------------------------

        if current.node_id in visited:

            return

        # ---------------------------------------------
        # Mark Current Node
        # ---------------------------------------------

        visited.add(current.node_id)

        current_path.append(current.node_id)

        # ---------------------------------------------
        # Destination Reached
        # ---------------------------------------------

        if current.node_id == destination.node_id:

            route = MultipathRoute()

            route.path = list(current_path)
            route.hop_count = len(route.path) - 1
            route.discovered_successfully()

            # ---------------------------------------------
            # Temporary Metric Initialization
            # ---------------------------------------------

            route.probability = 1.0

            # Average Pheromone
            total_pheromone = 0.0

            # Minimum Bandwidth
            minimum_bandwidth = float("inf")

            # Total Delay
            total_delay = 0.0

            # Minimum Stability
            minimum_stability = float("inf")

            edge_count = 0

            for i in range(len(route.path) - 1):

                node1 = self.network.get_node(route.path[i])
                node2 = self.network.get_node(route.path[i + 1])

                edge = node1.get_edge(node2)

                if edge is None:
                    continue

                total_pheromone += edge.pheromone
                minimum_bandwidth = min(minimum_bandwidth, edge.bandwidth)
                total_delay += edge.delay
                minimum_stability = min(minimum_stability, edge.stability)

                edge_count += 1

            if edge_count > 0:

                route.pheromone = total_pheromone / edge_count
                route.bandwidth = minimum_bandwidth
                route.delay = total_delay
                route.stability = minimum_stability
                route.qos_score = self.calculate_qos_score(route)


            self.routes.append(route)

            self.total_routes_found += 1

            print()

            print("========================================")

            print(" Multipath Route Found ")

            print("========================================")

            print()

            print(
                "Path :",
                " -> ".join(map(str, route.path))
            )

            print(
                "Hop Count :",
                route.hop_count
            )

            visited.remove(current.node_id)

            current_path.pop()

            return

        # ---------------------------------------------
        # Candidate Selection
        # ---------------------------------------------

        candidates = []

        neighbour_edges = list(
            current.edges.values()
        )

        for neighbour in current.neighbors:

            if neighbour.node_id in visited:
                continue

            edge = current.get_edge(neighbour)

            if edge is None:
                continue

            probability = ProbabilityCalculator.routing_probability(

                edge,

                neighbour_edges

            )

            score = probability * edge.qos_score()

            candidates.append(

                (

                    score,

                    probability,

                    neighbour,

                    edge

                )

            )

        # ---------------------------------------------
        # QoS Ranking
        # ---------------------------------------------

        candidates.sort(

            key=lambda x: x[0],

            reverse=True

        )

        # ---------------------------------------------
        # No Candidate
        # ---------------------------------------------

        if not candidates:

            visited.remove(current.node_id)

            current_path.pop()

            return

        # ---------------------------------------------
        # Candidate Information
        # ---------------------------------------------

        # print()

        # print(

            # f"Parallel DFS @ Node "

            # f"{current.node_id}"

        # )

        # for score, probability, neighbour, edge in candidates:

            # print(

                # f"Node {neighbour.node_id}"

                # f"  Score={score:.4f}"

                # f"  QoS={edge.qos_score():.4f}"

                # f"  Prob={probability:.4f}"

            # )

        # ---------------------------------------------
        # Parallel DFS Traversal
        # ---------------------------------------------

        for score, probability, neighbour, edge in candidates:

            # -----------------------------------------
            # Save Current DFS State
            # -----------------------------------------

            saved_path = list(current_path)

            saved_visited = set(visited)

            # -----------------------------------------
            # Clone Forward ANT
            # -----------------------------------------

            next_ant = ant.copy()

            next_ant.current_node = neighbour.node_id

            next_ant.path.append(neighbour.node_id)

            # -----------------------------------------
            # Forward ANT Information
            # -----------------------------------------

            # print()

            # print(
                # f"Forward ANT : "
                # f"{current.node_id}"
                # f" -> "
                # f"{neighbour.node_id}"
            # )

            # -----------------------------------------
            # Recursive Parallel DFS
            # -----------------------------------------

            self.multipath_dfs(

                current=neighbour,

                destination=destination,

                ant=next_ant,

                visited=set(saved_visited),

                current_path=list(saved_path),

                depth=depth + 1

            )

            # -----------------------------------------
            # Restore DFS State
            # -----------------------------------------

            # visited.clear()

            # visited.update(saved_visited)

            # current_path.clear()

            # current_path.extend(saved_path)

        # ---------------------------------------------
        # Discovery Finished?
        # ---------------------------------------------

        if len(self.routes) >= self.max_routes:

            self.discovery_finished = True

            return

        # ---------------------------------------------
        # Part 2A-3 starts here
        # ---------------------------------------------

        # ---------------------------------------------
        # Backtracking
        # ---------------------------------------------

        if current_path:

            current_path.pop()

        if current.node_id in visited:

            visited.remove(current.node_id)

        # ---------------------------------------------
        # Duplicate Route Filtering
        # ---------------------------------------------

        unique_routes = []

        seen_paths = set()

        for route in self.routes:

            path_tuple = tuple(route.path)

            if path_tuple in seen_paths:

                self.duplicate_routes += 1

                continue

            seen_paths.add(path_tuple)

            unique_routes.append(route)

        self.routes = unique_routes

        # ---------------------------------------------
        # Sort Routes by QoS
        # ---------------------------------------------

        self.routes.sort(

            key=lambda route: route.qos_score,

            reverse=True

        )

        # ---------------------------------------------
        # Update Discovery Status
        # ---------------------------------------------

        if len(self.routes) > 0:

            self.successful_discoveries += 1

        else:

            self.failed_discoveries += 1

        # ---------------------------------------------
        # Discovery Finished
        # ---------------------------------------------

        if len(self.routes) >= self.max_routes:

            self.discovery_finished = True

        # ---------------------------------------------
        # Return
        # ---------------------------------------------

        return
    
    def calculate_qos_score(self, route):

        if route.hop_count <= 0:
            return 0.0

    # --------------------------
    # Normalize Metrics
    # --------------------------

        bandwidth = route.bandwidth

        stability = route.stability

        pheromone = route.pheromone

        probability = route.probability

        hops = route.hop_count

    # --------------------------
    # Research Weights
    # --------------------------

        W_BANDWIDTH = 0.35

        W_STABILITY = 0.25

        W_PHEROMONE = 0.20

        W_PROBABILITY = 0.10

        W_HOPS = 0.10

        score = (

        W_BANDWIDTH * bandwidth +

        W_STABILITY * stability +

        W_PHEROMONE * pheromone +

        W_PROBABILITY * probability +

        W_HOPS * (1.0 / hops)

        )

        return round(score, 4)
    
    # ==========================================================
    # Route Ranking
    # ==========================================================

    def rank_routes(self):

        if not self.routes:
            return

        for route in self.routes:

            route.qos_score = self.calculate_qos_score(route)

            self.routes.sort(

            key=lambda r: r.qos_score,

            reverse=True

        )

    # ----------------------------------------------------------

    def select_primary_route(self):
        if not self.routes:
            return None

        # -----------------------------------------
        # Highest QoS First
        # -----------------------------------------

        self.rank_routes()

        # -----------------------------------------
        # Reset Previous Primary
        # -----------------------------------------

        for route in self.routes:

            route.primary = False
            route.active = False

        # -----------------------------------------
        # Best Route
        # -----------------------------------------

        primary = self.routes[0]

        primary.mark_primary()

        self.primary_route = primary

        print()
        print("========================================")
        print(" Research Primary Route Selected ")
        print("========================================")

        print(
            "Path :",
            " -> ".join(map(str, primary.path))
        )

        print(
            f"QoS Score : {primary.qos_score:.4f}"
        )

        print(
            f"Bandwidth : {primary.bandwidth:.2f}"
        )

        print(
            f"Delay : {primary.delay:.2f}"
        )

        print(
            f"Stability : {primary.stability:.2f}"
        )

        print(
            f"Pheromone : {primary.pheromone:.4f}"
        )

        return primary

    # ----------------------------------------------------------

    def select_backup_routes(self):

        def get_backup_routes(self):
            """
            Return backup routes.
            """
            return self.backup_routes
        
        self.backup_routes = []

        if len(self.routes) <= 1:
            return []

        # ---------------------------------------------
        # Sort by QoS
        # ---------------------------------------------

        self.rank_routes()

        # ---------------------------------------------
        # Skip Primary Route
        # ---------------------------------------------

        for route in self.routes[1:]:

            if len(self.backup_routes) >= self.max_backup_routes:
                break

            route.primary = False
            route.backup = True
            route.active = False

            self.backup_routes.append(route)

        # ---------------------------------------------
        # Print Backup Information
        # ---------------------------------------------

        print()
        print("========================================")
        print(" Research Backup Routes Selected ")
        print("========================================")

        for index, route in enumerate(self.backup_routes, start=1):

            print()

            print(f"Backup Route {index}")

            print(
                "Path :",
                " -> ".join(map(str, route.path))
            )

            print(
                f"QoS Score : {route.qos_score:.4f}"
            )

            print(
                f"Bandwidth : {route.bandwidth:.2f}"
            )

            print(
                f"Delay : {route.delay:.2f}"
            )

            print(
                f"Stability : {route.stability:.2f}"
            )

            print(
                f"Pheromone : {route.pheromone:.4f}"
            )

        return self.backup_routes

    # ----------------------------------------------------------

    def route_similarity(self, path1, path2):

        s1 = set(path1[1:-1])
        s2 = set(path2[1:-1])

        if not s1 and not s2:
            return 1.0

        intersection = len(s1 & s2)
        union = len(s1 | s2)

        if union == 0:
            return 0.0

        return intersection / union
    
    def remove_duplicate_routes(self):

        unique_routes = []
        seen = set()

        for route in self.routes:

            key = tuple(route.path)

            if key in seen:
                self.duplicate_routes += 1
                continue

            seen.add(key)
            unique_routes.append(route)

        self.routes = unique_routes


    def filter_diverse_routes(self, routes):

        print(">>> filter_diverse_routes() CALLED <<<")

        if not routes:
            return []

        # ---------------------------------------
        # Highest QoS first
        # ---------------------------------------

        routes.sort(key=lambda r: r.qos_score, reverse=True)

        selected = []

        # Maximum routes to keep
        MAX_ROUTES = 3

        # Similarity threshold
        SIMILARITY_THRESHOLD = 0.85

        for route in routes:

            if not selected:
                selected.append(route)
                continue

            keep = True

            for chosen in selected:

                similarity = self.route_similarity(
                    route.path,
                    chosen.path
                )

                # Reject only almost identical routes
                if similarity >= SIMILARITY_THRESHOLD:

                    print("\nRejected Similar Route:")
                    print(" -> ".join(map(str, route.path)))
                    print(f"Similarity : {similarity:.2f}")

                    keep = False
                    break

            if keep:

                selected.append(route)

                if len(selected) >= MAX_ROUTES:
                    break

        # ---------------------------------------
        # Mark Primary / Backup
        # ---------------------------------------

        for i, route in enumerate(selected):
            route.primary = (i == 0)

        print("\n========================================")
        print(" Research Diversity Ranking ")
        print("========================================")

        print(f"\nRemaining Routes : {len(selected)}")

        for i, route in enumerate(selected):

            if i == 0:
                print("\nPrimary Route")
            else:
                print(f"\nBackup Route {i}")

            print(" -> ".join(map(str, route.path)))
            print(f"QoS Score : {route.qos_score:.4f}")

        return selected
    # ==========================================================
    # Public API
    # Multipath Route Discovery
    # ==========================================================

    def discover_routes(
        self,
        source_id,
        destination_id
    ):
        """
        Discover multiple QoS routes.

        Returns
        -------
        list[MultipathRoute]
        """
        
        # def discover(
            # self,
            # source,
            # destination,
            # blocked_edges=None
        # ):

            # routes = self.discover_routes(
                # source,
                # destination
            # )

            # if not routes:
                # return None

            # return routes[0]
        

        # ---------------------------------------------
        # Initialize Discovery
        # ---------------------------------------------

        ant_queue = self.initialize_discovery(
            source_id,
            destination_id
        )

        source = self.network.get_node(source_id)
        destination = self.network.get_node(destination_id)

        if source is None or destination is None:

            print()
            print("Invalid Source/Destination")

            return []

        # ---------------------------------------------
        # Run Parallel DFS
        # ---------------------------------------------

        for ant in ant_queue:

            self.multipath_dfs(

                current=source,

                destination=destination,

                ant=ant,

                visited=set(),

                current_path=[],

                depth=0

            )

            if self.discovery_finished:
                break

        # ---------------------------------------------
        # No Route Found
        # ---------------------------------------------

        if not self.routes:

            print()
            print("No Multipath Route Found")

            self.failed_discoveries += 1

            return []
        
        self.remove_duplicate_routes()

        self.rank_routes()

        self.routes = self.filter_diverse_routes(self.routes)

        # ---------------------------------------------
        # Primary / Backup Routes
        # ---------------------------------------------

        primary = self.select_primary_route()

        backups = self.select_backup_routes()

        # ---------------------------------------------
        # Update Route Cache
        # ---------------------------------------------

        if self.route_cache is not None:

            # Save all routes in normal cache
            for route in self.routes:

                self.route_cache.add_route(
                    destination=destination_id,
                    path=route.path,
                    qos_score=route.qos_score
                )

            # Save Primary Route
            if primary is not None:

                self.route_cache.add_multipath_route(
                    destination_id,
                    primary
                )

            # Save Backup Routes
            for backup in backups:

                self.route_cache.add_multipath_route(
                    destination_id,
                    backup
                )

        # ---------------------------------------------
        # Print Summary
        # ---------------------------------------------

        print()

        print("========================================")
        print(" Multipath Discovery Complete ")
        print("========================================")

        print()

        print(f"Total Routes : {len(self.routes)}")

        if primary is not None:

            print()

            print("Primary Route")

            print(
                " -> ".join(
                    map(str, primary.path)
                )
            )

        if backups:

            print()

            print("Backup Routes")

            for index, route in enumerate(backups, start=1):

                print(
                    f"{index}. "
                    + " -> ".join(map(str, route.path))
                )

        self.statistics()

        return self.routes
    
    # ==========================================================
    # Phase 35
    # Local Route Repair
    # ==========================================================

    def local_route_repair(self):

        print()
        print("========================================")
        print(" Local Route Repair ")
        print("========================================")

        if self.primary_route is None:

            print()
            print("No Active Route")

            return False

        print()

        print(
            "Repairing Route :"
        )

        print(
            " -> ".join(
                map(str, self.primary_route.path)
            )
        )

        repaired = False

        for route in self.routes:

            if route is self.primary_route:
                continue

            if route.active:
                continue

            repaired = True

            print()

            print(
                "Alternative Segment Found"
            )

            print(
                " -> ".join(
                    map(str, route.path)
                )
            )

            break

        if repaired:

            print()

            print("Local Repair Successful")

            return True

        print()

        print("Local Repair Failed")

        return False
    # ==========================================================
    # Automatic Failure Handler
    # ==========================================================

    def handle_route_failure(self):

        if self.primary_route is None:
            return

        failed = self.detect_link_failure(
            self.primary_route.path
        )

        if not failed:
            return

        repaired = self.local_route_repair()

        if repaired:

            print()

            print("Route repaired locally.")

            return

        print()

        print("Switching to Backup Route...")

        new_route = self.switch_to_backup_route()

        if new_route is not None:
            return

        print()

        print("Trying Route Cache Recovery...")

        cached = self.recover_from_route_cache()

        if cached is not None:

            print()

            print("Communication Restored Using Cache")

            return

        print()

        print("Recovery Failed")
    
    # ==========================================================
    # Automatic Route Switching
    # ==========================================================

    def switch_to_backup_route(self):

        if self.primary_route is None:

            print()
            print("No Primary Route Available")
            return None

        print()
        print("========================================")
        print(" Primary Route Failure Detected ")
        print("========================================")

        print("Failed Route :")
        print(" -> ".join(map(str, self.primary_route.path)))

        self.primary_route.primary = False
        self.primary_route.active = False

        if not self.backup_routes:

            print()
            print("No Backup Route Available")
            self.primary_route = None
            return None

        new_primary = self.backup_routes.pop(0)

        new_primary.primary = True
        new_primary.backup = False
        new_primary.active = True

        self.primary_route = new_primary

        print()
        print("========================================")
        print(" Switched To Backup Route ")
        print("========================================")

        print("New Primary :")
        print(" -> ".join(map(str, new_primary.path)))

        print(f"QoS Score : {new_primary.qos_score:.4f}")

        return new_primary
    
    # ==========================================================
    # Phase 35
    # Route Cache Recovery
    # ==========================================================

    def recover_from_route_cache(self):

        print()
        print("========================================")
        print(" Route Cache Recovery ")
        print("========================================")

        if self.route_cache is None:

            print()
            print("Route Cache Not Available")

            return None

        destination = self.current_destination

        cached_routes = self.route_cache.get_routes(destination)

        if not cached_routes:

            print()
            print("No Cached Route Found")

            return None

        best_route = cached_routes[0]

        print()
        print("Recovered Cached Route")

        # ------------------------------
        # Route stored as dictionary
        # ------------------------------

        if isinstance(best_route, dict):

            path = best_route["path"]
            score = best_route["score"]

            print(
                "Path :",
                " -> ".join(map(str, path))
            )

            print(
                f"QoS Score : {score:.4f}"
            )

            route = MultipathRoute()

            route.path = list(path)
            route.qos_score = score
            route.hop_count = len(path) - 1

            return route

        # ------------------------------
        # Already MultipathRoute object
        # ------------------------------

        print(
            "Path :",
            " -> ".join(map(str, best_route.path))
        )

        print(
            f"QoS Score : {best_route.qos_score:.4f}"
        )

        return best_route
    
    # ==========================================================
    # Phase 35
    # Link Failure Detection
    # ==========================================================

    def detect_link_failure(self, failed_path):

        print()
        print("========================================")
        print(" Link Failure Detection ")
        print("========================================")

        print()

        print(
            "Failed Path :",
            " -> ".join(map(str, failed_path))
        )
        
        if self.primary_route is None:

            print()

            print("No Active Primary Route")

            return False

        if self.primary_route.path == failed_path:

            print()

            print("Primary Route Failure Confirmed")

            return True

        print()

        print("Failure does not affect Primary Route")

        return False