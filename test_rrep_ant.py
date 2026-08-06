"""
test_rrep_ant.py
"""

from network import Network
from rreq_ant import RREQAnt
from rrep_ant import RREPAnt

network = Network()

source = network.nodes[0]

if len(source.neighbors) == 0:

    print("No neighbour")

    exit()

destination = network.nodes[-1]

rreq = RREQAnt(
    source.node_id,
    destination.node_id
)

neighbor = source.neighbors[0]

edge = source.get_edge(neighbor)

rreq.visit_edge(
    neighbor.node_id,
    edge
)

rreq.route_found()

print("Forward Ant")

print(rreq)

print()

rrep = RREPAnt(rreq)

print("Backward Ant")

print(rrep)

print()

while rrep.has_next():

    print(

        "Move",

        rrep.current_node_id(),

        "->",

        rrep.previous_node_id()

    )

    rrep.move_backward()

print()

print("Reached Source")

print(rrep)