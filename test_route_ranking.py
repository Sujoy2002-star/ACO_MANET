from network import Network
from route_discovery_v2 import RouteDiscoveryV2
from route_ranking import RouteRanking

network = Network()

routing = RouteDiscoveryV2(network)

ranking = RouteRanking()

source = 0
destination = len(network.nodes) - 1

routing.discover(source, destination)

ranking.print_ranking(
    routing.successful_ants
)

best = ranking.best_route(
    routing.successful_ants
)

print()

print("========== BEST ==========")

print(best)