"""
test_multipath_route_discovery.py

Phase 33 Test

Research Version

Tests
-----
✓ Network Creation
✓ Multipath Discovery
✓ Primary Route
✓ Backup Routes
✓ Route Ranking
✓ Route Cache
"""

from network import Network
from route_cache import RouteCache
from multipath_route_discovery import MultipathRouteDiscovery


def main():
    print("MAIN STARTED")
    print()
    print("========================================")
    print(" Phase 33 Multipath Routing Test ")
    print("========================================")

    # -----------------------------------------
    # Create Network
    # -----------------------------------------

    network = Network()

    cache = RouteCache()

    multipath = MultipathRouteDiscovery(

        network,

        cache

    )

    source = 0

    destination = len(network.nodes) - 1

    print()

    print(f"Source      : {source}")

    print(f"Destination : {destination}")

    # -----------------------------------------
    # Discover Routes
    # -----------------------------------------
    routes = multipath.discover_routes(
        source,
        destination
    )
    
    print()
    print("========================================")
    print(" Multipath Discovery Result ")
    print("========================================")

    if not routes:

        print()

        print("No Route Found")

        return

    print()

    print(f"Total Routes : {len(routes)}")

    # -----------------------------------------
    # Print Routes
    # -----------------------------------------

    for index, route in enumerate(

        routes,

        start=1

    ):

        print()

        print(f"Route {index}")

        print(

            "Path :",

            " -> ".join(

                map(str, route.path)

            )

        )

        print(

            f"QoS Score : "

            f"{route.qos_score:.4f}"

        )

    # -----------------------------------------
    # Primary Route
    # -----------------------------------------

    primary = routes[0]

    print()

    print("========================================")
    print(" Primary Route ")
    print("========================================")

    print(

        " -> ".join(

            map(

                str,

                primary.path

            )

        )

    )

    print(

        f"QoS Score : "

        f"{primary.qos_score:.4f}"

    )

    # -----------------------------------------
    # Backup Routes
    # -----------------------------------------

    if len(routes) > 1:

        print()

        print("========================================")
        print(" Backup Routes ")
        print("========================================")

        for index, route in enumerate(

            routes[1:],

            start=1

        ):

            print()

            print(f"Backup-{index}")

            print(

                " -> ".join(

                    map(str, route.path)

                )

            )

            print(

                f"QoS : {route.qos_score:.4f}"

            )

    # -----------------------------------------
    # Route Cache
    # -----------------------------------------

    print()

    print("========================================")
    print(" Route Cache ")
    print("========================================")

    cache.print_cache()

    # -----------------------------------------
    # Statistics
    # -----------------------------------------

    print()
    print("========================================")
    print(" Multipath Statistics ")
    print("========================================")

    print(multipath)

    print()
    print("========================================")
    print(" Failure Recovery Test ")
    print("========================================")

    multipath.handle_route_failure()
    
if __name__ == "__main__":
    main()
