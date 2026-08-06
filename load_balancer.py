"""
load_balancer.py

Research Version V4

Intelligent QoS-aware Load Balancer
for ARA MANET

Compatible With
---------------
✓ SimulatorV2
✓ MultipathRouteDiscovery
✓ RouteMaintenance
✓ RouteCache
"""

from typing import Dict


class LoadBalancer:
    """
    Intelligent Multipath Load Balancer

    Features
    --------
    ✓ QoS Aware Route Selection
    ✓ Primary / Backup Route Support
    ✓ Adaptive Load Balancing
    ✓ Automatic Route Switching
    ✓ Congestion Monitoring
    ✓ Route Usage Statistics
    """

    # =====================================================
    # Constructor
    # =====================================================

    def __init__(self, discovery):

        # --------------------------------------------
        # Multipath Discovery Module
        # --------------------------------------------

        self.discovery = discovery

        # --------------------------------------------
        # Current Active Route
        # --------------------------------------------

        self.active_route = None

        # --------------------------------------------
        # Route Load Table
        # key   : tuple(path)
        # value : current packets
        # --------------------------------------------

        self.route_load: Dict[tuple, int] = {}

        # --------------------------------------------
        # Route Usage Counter
        # --------------------------------------------

        self.route_usage: Dict[tuple, int] = {}

        # --------------------------------------------
        # Statistics
        # --------------------------------------------

        self.statistics = {

            "packets_distributed": 0,
            "primary_packets": 0,
            "backup_packets": 0,
            "route_switches": 0,
            "congestion_events": 0,
            "balance_operations": 0

        }

    # =====================================================
    # Reset
    # =====================================================

    def reset(self):

        self.route_load.clear()

        self.route_usage.clear()

        self.active_route = None

        for key in self.statistics:

            self.statistics[key] = 0

    # =====================================================
    # Initialize
    # =====================================================

    def initialize(self):
        """
        Initialize route load table
        from MultipathRouteDiscovery.
        """

        self.reset()

        routes = []

        if self.discovery.primary_route is not None:

            routes.append(
                self.discovery.primary_route
            )

        routes.extend(
            self.discovery.backup_routes
        )

        for route in routes:

            key = tuple(route.path)

            self.route_load[key] = 0

            self.route_usage[key] = 0

        self.active_route = self.discovery.primary_route

        print()

        print("========================================")
        print(" Intelligent Load Balancer ")
        print("========================================")
        print()

        print(f"Routes Loaded : {len(routes)}")

    # =====================================================
    # Total Routes
    # =====================================================

    def total_routes(self):

        return len(self.route_load)

    # =====================================================
    # String Representation
    # =====================================================

    def __str__(self):

        return (

            f"LoadBalancer("
            f"routes={self.total_routes()}, "
            f"active={self.active_route is not None}"
            f")"

        )
        # =====================================================
    # Increase Route Load
    # =====================================================

    def increase_load(self, route):
        """
        Increase load when a packet
        is assigned to a route.
        """

        if route is None:
            return

        key = tuple(route.path)

        if key not in self.route_load:

            self.route_load[key] = 0

            self.route_usage[key] = 0

        self.route_load[key] += 1

        self.route_usage[key] += 1

        self.statistics["packets_distributed"] += 1

        self.statistics["balance_operations"] += 1

        if getattr(route, "primary", False):

            self.statistics["primary_packets"] += 1

        else:

            self.statistics["backup_packets"] += 1

    # =====================================================
    # Decrease Route Load
    # =====================================================

    def decrease_load(self, route):
        """
        Release one packet from route.
        """

        if route is None:
            return

        key = tuple(route.path)

        if key not in self.route_load:
            return

        self.route_load[key] = max(

            0,

            self.route_load[key] - 1

        )

    # =====================================================
    # Current Load
    # =====================================================

    def current_load(self, route):

        if route is None:
            return 0

        return self.route_load.get(

            tuple(route.path),

            0

        )

    # =====================================================
    # Route Usage
    # =====================================================

    def route_usage_count(self, route):

        if route is None:
            return 0

        return self.route_usage.get(

            tuple(route.path),

            0

        )

    # =====================================================
    # Load Percentage
    # =====================================================

    def load_percentage(self):

        total = sum(

            self.route_usage.values()

        )

        if total == 0:

            return {}

        percentage = {}

        for key, value in self.route_usage.items():

            percentage[key] = (

                value / total

            ) * 100

        return percentage

    # =====================================================
    # Statistics
    # =====================================================

    def get_statistics(self):

        stats = dict(self.statistics)

        stats["routes"] = len(

            self.route_load

        )

        stats["current_load"] = sum(

            self.route_load.values()

        )

        stats["total_usage"] = sum(

            self.route_usage.values()

        )

        return stats

    # =====================================================
    # Print Load Table
    # =====================================================

    def print_load_table(self):

        print()

        print("========================================")

        print(" Route Load Table ")

        print("========================================")

        percentage = self.load_percentage()

        if not self.route_load:

            print("No Routes Loaded")

            return

        for key in self.route_load:

            print()

            print(

                f"Path : {list(key)}"

            )

            print(

                f"Current Load : "

                f"{self.route_load[key]}"

            )

            print(

                f"Usage Count  : "

                f"{self.route_usage[key]}"

            )

            print(

                f"Distribution : "

                f"{percentage.get(key,0):.2f}%"

            )
    # =====================================================
    # Get Available Routes
    # =====================================================

    def get_available_routes(self):
        """
        Return all available routes
        from Multipath Discovery.
        """

        routes = []

        if self.discovery.primary_route is not None:

            routes.append(
                self.discovery.primary_route
            )

        routes.extend(
            self.discovery.backup_routes
        )

        return routes

    # =====================================================
    # Best QoS Route
    # =====================================================

    def best_qos_route(self):
        """
        Return highest QoS route.
        """

        routes = self.get_available_routes()

        if not routes:
            return None

        return max(
            routes,
            key=lambda route: route.qos_score
        )

    # =====================================================
    # Least Loaded Route
    # =====================================================

    def least_loaded_route(self):
        """
        Return least loaded route.
        """

        routes = self.get_available_routes()

        if not routes:
            return None

        best_route = None

        lowest_load = float("inf")

        for route in routes:

            load = self.current_load(route)

            if load < lowest_load:

                lowest_load = load

                best_route = route

        return best_route

    # =====================================================
    # QoS Weighted Selection
    # =====================================================

    def weighted_route_selection(self):
        """
        Research Equation

        score = QoS / (1 + Load)

        Highest score wins.
        """

        routes = self.get_available_routes()

        if not routes:
            return None

        best_route = None

        best_score = -1

        for route in routes:

            load = self.current_load(route)

            metric = route.qos_score / (1 + load)

            if metric > best_score:

                best_score = metric

                best_route = route

        return best_route

    # =====================================================
    # Select Route
    # =====================================================

    def select_route(self):
        """
        Intelligent Route Selection
        """

        route = self.weighted_route_selection()

        if route is None:

            return None

        self.active_route = route

        return route

    # =====================================================
    # Active Route
    # =====================================================

    def get_active_route(self):

        return self.active_route
        # =====================================================
    # Distribute Packet
    # =====================================================

    def distribute_packet(self):
        """
        Select the best route and
        assign one packet to it.
        """

        route = self.select_route()

        if route is None:

            return None

        self.increase_load(route)

        return route

    # =====================================================
    # Release Packet
    # =====================================================

    def release_packet(self, route):

        if route is None:

            print("LoadBalancer : No Route To Release")

            return

        print()
        print("========================================")
        print(" Releasing Route Load ")
        print("========================================")

        print(
            "Route :",
            " -> ".join(map(str, route.path))
        )

        print(
            "Load Before :",
            self.current_load(route)
        )

        self.decrease_load(route)

        print(
            "Load After  :",
            self.current_load(route)
        )

    # =====================================================
    # Congestion Detection
    # =====================================================

    def is_congested(self, route, threshold=5):
        """
        Check whether a route
        is congested.
        """

        if route is None:

            return False

        load = self.current_load(route)

        if load >= threshold:

            self.statistics["congestion_events"] += 1

            return True

        return False

    # =====================================================
    # Automatic Route Switching
    # =====================================================

    def switch_route(self):
        """
        Switch to another available route.
        """

        routes = self.get_available_routes()

        if len(routes) <= 1:

            return self.active_route

        current = self.active_route

        best_route = None

        best_metric = -1

        for route in routes:

            if current is not None and route.path == current.path:
                continue

            load = self.current_load(route)

            metric = route.qos_score / (1 + load)

            if metric > best_metric:

                best_metric = metric

                best_route = route

        if best_route is not None:

            self.active_route = best_route

            self.statistics["route_switches"] += 1

        return self.active_route

    # =====================================================
    # Route Information
    # =====================================================

    def current_route_information(self):
        """
        Return information about
        the active route.
        """

        if self.active_route is None:

            return None

        return {

            "path": list(self.active_route.path),

            "qos_score": self.active_route.qos_score,

            "load": self.current_load(self.active_route),

            "primary": self.active_route.primary

        }

    # =====================================================
    # Print Summary
    # =====================================================

    def print_summary(self):

        stats = self.get_statistics()

        print()

        print("========================================")
        print(" Intelligent Load Balancer ")
        print("========================================")

        print(f"Routes Loaded         : {stats['routes']}")
        print(f"Packets Distributed   : {stats['packets_distributed']}")
        print(f"Primary Packets       : {stats['primary_packets']}")
        print(f"Backup Packets        : {stats['backup_packets']}")
        print(f"Route Switches        : {stats['route_switches']}")
        print(f"Congestion Events     : {stats['congestion_events']}")
        print(f"Balance Operations    : {stats['balance_operations']}")
        print(f"Current Route Load    : {stats['current_load']}")

        self.print_load_table()