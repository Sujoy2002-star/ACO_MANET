"""
energy_model.py

ARA MANET Routing Version 2.0

Energy Aware Routing
"""

import random


class EnergyModel:

    def __init__(self, network):

        self.network = network

        for node in self.network.nodes:

            if not hasattr(node, "energy"):

                node.energy = random.randint(60, 100)

    # ===============================================

    def consume(self, node, amount=2):

        node.energy = max(0, node.energy - amount)

    # ===============================================

    def recharge(self, node, amount=1):

        node.energy = min(100, node.energy + amount)

    # ===============================================

    def low_energy(self, node):

        return node.energy < 20

    # ===============================================

    def print_status(self):

        print()
        print("========== Node Energy ==========")

        for node in self.network.nodes:

            print(

                f"Node {node.node_id:2d} : "

                f"{node.energy}%"

            )