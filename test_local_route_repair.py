from network import Network
from local_route_repair import LocalRouteRepair

network = Network()

repair = LocalRouteRepair(network)

node = network.nodes[0]

next_node = repair.repair(
    node,
    len(network.nodes) - 1
)

repair.print_result(next_node)