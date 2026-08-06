"""
test_mobility_prediction.py

Phase 34

Mobility Prediction Test
"""

from network import Network
from mobility_prediction import MobilityPrediction


def main():

    print()
    print("========================================")
    print(" Mobility Prediction Test ")
    print("========================================")

    # -------------------------------------
    # Create Network
    # -------------------------------------

    network = Network()

    network.create_nodes()

    network.discover_neighbors()

    network.create_edges()

    # -------------------------------------
    # Select Two Nodes
    # -------------------------------------

    node1 = network.nodes[0]
    node2 = network.nodes[1]

    # -------------------------------------
    # Position
    # -------------------------------------

    print()

    print("Node 1")

    print(
        f"Position : ({node1.x:.2f}, {node1.y:.2f})"
    )

    print(
        f"Velocity : ({getattr(node1,'vx',0):.2f}, "
        f"{getattr(node1,'vy',0):.2f})"
    )

    print()

    print("Node 2")

    print(
        f"Position : ({node2.x:.2f}, {node2.y:.2f})"
    )

    print(
        f"Velocity : ({getattr(node2,'vx',0):.2f}, "
        f"{getattr(node2,'vy',0):.2f})"
    )

    # -------------------------------------
    # Future Position
    # -------------------------------------

    future = MobilityPrediction.predict_next_position(node1)

    print()

    print(
        f"Future Position : ({future[0]:.2f}, {future[1]:.2f})"
    )

    # -------------------------------------
    # Distance
    # -------------------------------------

    distance = MobilityPrediction.distance(
        node1,
        node2
    )

    print()

    print(
        f"Distance : {distance:.2f}"
    )

    # -------------------------------------
    # Relative Speed
    # -------------------------------------

    relative = MobilityPrediction.relative_speed(
        node1,
        node2
    )

    print(
        f"Relative Speed : {relative:.2f}"
    )

    # -------------------------------------
    # Link Lifetime
    # -------------------------------------

    lifetime = MobilityPrediction.predicted_link_lifetime(
        node1,
        node2
    )

    print(
        f"Predicted LET : {lifetime:.2f}"
    )

    # -------------------------------------
    # Edge Mobility Score
    # -------------------------------------

    edge = node1.get_edge(node2)

    if edge is not None:

        MobilityPrediction.update_edge(edge)

        print(
            f"Mobility Score : {edge.mobility_score:.4f}"
        )

    else:

        print()

        print("Nodes are not directly connected.")

    print()

    print("========================================")
    print(" Test Completed Successfully ")
    print("========================================")


if __name__ == "__main__":

    main()