from network import Network
from ant import Ant

network = Network()

source = network.get_node(0)

destination = network.get_node(5)

ant = Ant(source, destination)

print(ant)

print("\nMoving Ant...")

if len(source.neighbors) > 0:

    next_node = source.neighbors[0]

    ant.visit(next_node)

print(ant)