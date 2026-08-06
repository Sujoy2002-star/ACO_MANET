from network import Network

network = Network()

print()

print("Adaptive QoS + Mobility")

print("------------------------")

for edge in network.edges:

    print(

        edge.node1.node_id,

        "->",

        edge.node2.node_id,

        "QoS =",

        edge.qos_score(),

        "Mobility =",

        round(edge.mobility_score,4)

    )