from typing import Dict, List


class RouteCache:
    
    def __init__(self):

        # destination -> list of routes
        self.cache: Dict[int, List[dict]] = {}

# ==========================================
# Multipath Storage
# ==========================================

        self.primary_routes = {}

        self.backup_routes = {}

        self.maximum_backup_routes = 3

    # =====================================================

    def clear(self):

        self.cache.clear()

        self.clear_multipath()

    # =====================================================

    def update_from_rrep(self, rrep):
        """
        Update cache using a backward ANT.
        """

        if rrep is None:
            return

        if len(rrep.path) == 0:
            return

        self.add_route(
            destination=rrep.destination,
            path=rrep.path,
            qos_score=rrep.pheromone_value()
        )

    # =====================================================

    def add_route(
        self,
        destination,
        path,
        qos_score
    ):
        """
        Store a new route.
        """

        if destination not in self.cache:
            self.cache[destination] = []

        # ------------------------------
        # Duplicate Route Check
        # ------------------------------

        for route in self.cache[destination]:

            if route["path"] == path:

                if qos_score > route["score"]:
                    route["score"] = qos_score

                return

        # ------------------------------
        # Store New Route
        # ------------------------------

        self.cache[destination].append(
            {
                "path": list(path),
                "score": qos_score
            }
        )

        # Highest QoS First

        self.cache[destination].sort(
            key=lambda x: x["score"],
            reverse=True
        )

    # =====================================================

    def get_best_route(self, destination):

        routes = self.cache.get(destination)

        if not routes:
            return None

        return routes[0]

    # =====================================================

    def get_backup_routes(self, destination):

        routes = self.cache.get(destination)

        if routes is None:
            return []

        return routes[1:]

    # =====================================================

    def get_routes(self, destination):

        if destination not in self.cache:
            return []

        return self.cache[destination]

    # =====================================================

    def has_route(self, destination):

        return destination in self.cache

    # =====================================================

    def remove_destination(self, destination):

        if destination in self.cache:
            del self.cache[destination]

    # =====================================================

    def total_routes(self):

        return sum(len(routes) for routes in self.cache.values())

    # =====================================================

    def print_cache(self):

        print()
        print("========== Route Cache ==========")

        if len(self.cache) == 0:

            print("Empty")

            return

        for destination, routes in self.cache.items():

            print()
            print(f"Destination : {destination}")

            for index, route in enumerate(routes):

                print(
                    f"{index + 1}. "
                    f"Score={route['score']:.2f} "
                    f"Path={route['path']}"
                )

    # =====================================================
    # Add Multipath Route
    # =====================================================

    def add_multipath_route(
        self,
        destination,
        route
    ):

        if route.primary:

            self.primary_routes[
                destination
                ] = route
            return

        if destination not in self.backup_routes:

            self.backup_routes[
                destination
            ] = []

        routes = self.backup_routes[
            destination
        ]

        routes.append(route)

        routes.sort(

            key=lambda r: r.qos_score,

            reverse=True

        )

        if len(routes) > self.maximum_backup_routes:

            del routes[self.maximum_backup_routes:]

    # =====================================================
    # Get Primary Route
    # =====================================================

    def get_primary_route(
        self,
        destination
    ):

        return self.primary_routes.get(
            destination
        )

    # =====================================================
    # Get Backup Routes
    # =====================================================

    def get_multipath_backups(
        self,
        destination
    ):

        return self.backup_routes.get(

            destination,

            []

        )

    # =====================================================
    # Clear Multipath Cache
    # =====================================================

    def clear_multipath(self):

        self.primary_routes.clear()

        self.backup_routes.clear()

    # =====================================================
    # Print Multipath Cache
    # =====================================================

    def print_multipath(self):

        print()

        print("========== Multipath Cache ==========")

        for destination, route in self.primary_routes.items():

            print()

            print(

                f"Destination {destination}"

            )

            print(

                "Primary :",

                " -> ".join(

                    map(

                        str,

                        route.path

                    )

                )

            )

            backups = self.backup_routes.get(

                destination,

                []

            )

            for index, backup in enumerate(

                backups,

                start=1

            ):

                print(

                    f"Backup-{index} :",

                    " -> ".join(

                        map(

                            str,

                            backup.path

                        )

                    )

                )

                def __len__(self):

                    return self.total_routes()

    # =====================================================

    def __str__(self):

        return (
            f"RouteCache("
            f"destinations={len(self.cache)}, "
            f"routes={self.total_routes()})"
        )