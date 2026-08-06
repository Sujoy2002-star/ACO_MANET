from network import Network
from energy_model import EnergyModel
from hybrid_routing import HybridRouting

network = Network()

EnergyModel(network)

routing = HybridRouting()

node = network.nodes[0]

neighbor, edge, score = routing.best_neighbor(node)

print()

print("========== Hybrid Routing ==========")

if neighbor:

    print(
        "Selected :",
        neighbor.node_id
    )

    print(
        "Score :",
        round(score, 4)
    )

else:

    print("No Neighbor")