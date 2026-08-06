from mobility_prediction import MobilityPrediction
from pheromone import PheromoneManager


class RouteMaintenance:

    def __init__(self, network, route_cache):

        self.network = network
        self.route_cache = route_cache

        self.pheromone = PheromoneManager()

        self.mobility = MobilityPrediction()

        self.failure_recorded = False
        self.switch_recorded = False

        # --------------------------------------------
        # Route Maintenance Statistics
        # --------------------------------------------

        self.statistics = {

            "route_switches": 0,

            "link_failures": 0,

            "local_repairs": 0

        }
    # =====================================================
    # Mobility Prediction
    # =====================================================

    def mobility_check(self, route):
        """
        Predict whether the current route
        is likely to break.
        """

        if route is None:
            return False

        print()
        print("========== Mobility Prediction ==========")

        MobilityPrediction.print_route_prediction(
            route,
            self.network
        )

        if MobilityPrediction.predict_route_break(route, self.network):

            if not self.failure_recorded:
                self.statistics["link_failures"] += 1
                self.failure_recorded = True

            print()
            print("WARNING : Route may break soon!")

            return False

            print()
            print("Route is predicted SAFE.")

            return True
    
    
    
    def switch_to_backup_route(self, route):

        destination = route.path[-1]

        backups = self.route_cache.get_multipath_backups(
            destination
        )

        if len(backups) == 0:

            print()
            print("No Backup Route Available.")

            return None

        backup = backups[0]

        print()
        print("========================================")
        print(" Automatic Route Switching ")
        print("========================================")

        print()

        print("Primary Route Predicted to Fail.")

        print()

        print(
            "Switching to Backup Route..."
        )

        print()

        print(
            "Backup Route :",
            " -> ".join(
                map(str, backup.path)
            )
        )
        if not self.switch_recorded:
            self.statistics["route_switches"] += 1
            self.switch_recorded = True

        return backup

    # =====================================================
    # Route Maintenance
    # =====================================================

    def update_route(self, route):

        if route is None:
            return None

        # ----------------------------------------
        # Phase 39
        # Mobility Prediction
        # ----------------------------------------

        safe = self.mobility_check(route)

        if not safe:

            print()

            print("Searching Backup Route...")

            backup = self.switch_to_backup_route(route)

            if backup is not None:

                print()

                print("Backup Route Activated.")

                route = backup

            else:

                print()

                print("No Backup Route.")

                print("Route Rediscovery Required.")

                return None
        # ----------------------------------------
        # Continue Normal Maintenance
        # ----------------------------------------
        print()
        print("========== Route Maintenance ==========")

        learning = self.pheromone.adaptive_update(
            self.network,
            route
        )

        print()
        print(f"Adaptive Learning Score : {learning:.2f}")

        path = route.path

        for i in range(len(path) - 1):

            node1 = self.network.get_node(path[i])
            node2 = self.network.get_node(path[i + 1])

            if node1 is None or node2 is None:
                continue

            edge = node1.get_edge(node2)

            if edge is None:
                continue

            print(
                f"{node1.node_id} -> {node2.node_id}"
                f"  Pheromone={edge.pheromone:.4f}"
            )

        print()
        print("Updating Probability Tables...")

        for node in self.network.nodes:
            node.update_probability_table()

        print("Probability Tables Updated.")

        print()
        print("Route Maintenance Completed.")

        return learning
    
    def calculate_route_health(self, route):

        if route is None:
            return 0.0
        
        qos_score = min(route.qos_score / 25.0, 1.0)

        stability = min(route.stability / 50.0, 1.0)

        pheromone = min(route.pheromone / 2.0, 1.0)

        mobility = 1.0

        try:
            mobility = self.mobility.route_stability(
                route.path,
                self.network
            )
        except Exception:
            pass

        health = (
            0.35 * qos_score +
            0.25 * stability +
            0.20 * pheromone +
            0.20 * mobility
        )

        return round(health, 4)
    
    def get_statistics(self):

        return self.statistics
    
    def __str__(self):
        return "RouteMaintenance()"