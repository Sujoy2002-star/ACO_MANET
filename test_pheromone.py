from node import Node
from edge import Edge
from pheromone import PheromoneManager

node1 = Node(1)
node2 = Node(2)

edge = Edge(node1, node2)

print("Before")

print("Pheromone :", edge.pheromone)

print()

delta = PheromoneManager.deposit(edge)

print("Deposit :", round(delta,2))

print("After Deposit")

print(edge.pheromone)

print()

PheromoneManager.evaporate(edge)

print("After Evaporation")

print(round(edge.pheromone,2))

print()

PheromoneManager.update(edge)

print("After Update")

print(round(edge.pheromone,2))