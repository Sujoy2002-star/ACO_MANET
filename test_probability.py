from network import Network
from probability import ProbabilityCalculator

network = Network()

node = network.nodes[0]

if len(node.edges) == 0:
    print("No neighbour found.")
    exit()

edge = next(iter(node.edges.values()))

print("========== Visibility ==========")
print(edge.visibility)

print()

print("========== Routing Probability ==========")

prob = ProbabilityCalculator.routing_probability(
    edge,
    list(node.edges.values())
)

print(prob)