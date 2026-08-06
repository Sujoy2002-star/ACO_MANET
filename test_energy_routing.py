from network import Network
from energy_routing import EnergyAwareRouting

network = Network()

routing = EnergyAwareRouting(network)

node = network.nodes[0]

routing.print_candidates(node)

best = routing.best_neighbor(node)

print()

if best:

    print("Best Neighbor")

    print(

        best.node_id,

        best.energy

    )

else:

    print("No Valid Neighbor")