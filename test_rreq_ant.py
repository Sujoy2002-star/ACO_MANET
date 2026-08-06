from network import Network
from rreq_ant import RREQAnt

network = Network()

source = network.nodes[0]

if len(source.neighbors) == 0:

    print("No neighbour found.")

    exit()

destination = network.nodes[-1]

ant = RREQAnt(
    source.node_id,
    destination.node_id
)

print("Before Movement")

print(ant)

print()

neighbor = source.neighbors[0]

edge = source.get_edge(neighbor)

ant.visit_edge(
    neighbor.node_id,
    edge
)

print("After One Hop")

print(ant)