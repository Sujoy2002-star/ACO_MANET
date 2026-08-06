from node import Node
from edge import Edge
from config import EVAPORATION_RATE

node1 = Node(1)
node2 = Node(2)

edge = Edge(node1, node2)

print(edge)

edge.print_qos()

print()

print("Pheromone Deposit")

deposit = edge.pheromone_deposit()

print(round(deposit, 2))

print()

print("Adding Pheromone")

edge.add_pheromone(deposit)

print(round(edge.pheromone, 2))

print()

print("Evaporation")

edge.evaporate(EVAPORATION_RATE)

print(round(edge.pheromone, 2))