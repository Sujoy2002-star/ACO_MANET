"""
test_adaptive_pheromone.py

Adaptive Pheromone Test
"""

from network import Network
from route_discovery import RouteDiscovery
from route_maintenance import RouteMaintenance


def main():

    network = Network()

    discovery = RouteDiscovery(network)

    maintenance = RouteMaintenance(network)

    source = 0
    destination = len(network.nodes) - 1

    print("\n===== Adaptive Pheromone Test =====")

    rrep = discovery.discover(source, destination)

    if rrep is None:
        print("Route Discovery Failed")
        return

    maintenance.update_route(rrep)

    print()
    print("========== Final Route ==========")
    print("Path :", " -> ".join(map(str, rrep.path)))
    print("Hops :", rrep.hops)
    print("Deposit :", round(rrep.pheromone_value(), 2))

    # print("Learning :", round(rrep.learning_score(), 2))

    print()
    print("Adaptive Reinforcement Successful")


if __name__ == "__main__":
    main()