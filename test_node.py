from node import Node

nodes = []

for i in range(5):
    nodes.append(Node(i))

for node in nodes:
    node.discover_neighbors(nodes)

for node in nodes:
    print(node)
    node.print_neighbors()