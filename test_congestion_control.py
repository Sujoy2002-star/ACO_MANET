from network import Network
from congestion_control import CongestionController

network = Network()

controller = CongestionController()

edge = None

for node in network.nodes:

    if len(node.edges) > 0:

        edge = next(iter(node.edges.values()))
        break

if edge is None:

    print("No edge found.")

else:

    controller.print_status(edge)

    print()

    print(
        "Congested ?",
        controller.is_congested(edge)
    )