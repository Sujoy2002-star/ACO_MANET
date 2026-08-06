"""
auto_route_switch.py

ARA MANET Version 2.0

Automatic Route Switching
"""

class AutoRouteSwitch:

    def __init__(self, route_cache):

        self.route_cache = route_cache

    # ======================================================

    def should_switch(
        self,
        bandwidth,
        delay,
        stability,
        buffer
    ):
        """
        Check whether the current
        route quality is below threshold.
        """

        if bandwidth < 25:
            return True

        if delay > 80:
            return True

        if stability < 30:
            return True

        if buffer < 20:
            return True

        return False

    # ======================================================

    def select_backup_route(self, destination):
        """
        Return the next-best cached route.
        """

        routes = self.route_cache.get_routes(destination)

        if not routes:
            return None

        if len(routes) < 2:
            return None

        return routes[1]

    # ======================================================

    def switch_route(
        self,
        destination,
        bandwidth,
        delay,
        stability,
        buffer
    ):

        print()
        print("========== Route Switching ==========")

        if not self.should_switch(
            bandwidth,
            delay,
            stability,
            buffer
        ):

            print("Current Route is Healthy.")

            return None

        print("QoS Degraded.")
        print("Searching Backup Route...")

        backup = self.select_backup_route(
            destination
        )

        if backup is None:

            print("No Backup Route Available.")

            return None

        print("Backup Route Selected")
        print(backup)

        return backup