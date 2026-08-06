"""
mobility.py

ARA MANET Version 2.0

Dynamic Mobility Model

Random Waypoint Mobility
"""

import random


class MobilityModel:

    def __init__(self, network):

        self.network = network

    # =====================================================

    def move_nodes(self):
        """
        Move every node one step.
        """

        for node in self.network.nodes:

            node.move()

    # =====================================================

    def rediscover_neighbors(self):
        """
        Update neighbour tables
        after movement.
        """

        for node in self.network.nodes:

            node.discover_neighbors(
                self.network.nodes
            )

        # Re-create edges
        self.network.create_edges()

    # =====================================================

    def simulation_step(self):
        """
        One mobility step.
        """

        self.move_nodes()

        self.rediscover_neighbors()

    # =====================================================

    def simulate(self, steps=5):

        print()

        print("========== Mobility ==========")

        for i in range(steps):

            print()

            print(f"Step {i+1}")

            self.simulation_step()

            print("Nodes moved.")