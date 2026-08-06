"""
network.py

MANET Network
ACO Based QoS Routing
"""

import random

from config import RANDOM_SEED, NUM_NODES
from node import Node
from edge import Edge


class Network:
    """
    MANET Network
    """

    def __init__(self):

        random.seed(RANDOM_SEED)

        self.nodes = []
        self.edges = []

        self.create_nodes()
        self.discover_neighbors()
        self.create_edges()

    # ==================================================
    # Node Creation
    # ==================================================

    def create_nodes(self):

        self.nodes.clear()

        for i in range(NUM_NODES):
            self.nodes.append(Node(i))

    # ==================================================
    # Discover Neighbours
    # ==================================================

    def discover_neighbors(self):

        for node in self.nodes:
            node.discover_neighbors(self.nodes)

    # ==================================================
    # Create Edges
    # ==================================================

    def create_edges(self):

        self.edges.clear()

        visited_pairs = set()

        for node in self.nodes:

            for neighbour in node.neighbors:

                pair = tuple(sorted((node.node_id, neighbour.node_id)))

                if pair in visited_pairs:
                    continue

                visited_pairs.add(pair)

                edge = Edge(node, neighbour)

                self.edges.append(edge)

                node.add_edge(neighbour, edge)
                neighbour.add_edge(node, edge)

        # Update routing probability table

        for node in self.nodes:
            node.update_probability_table()

    # ==================================================
    # Mobility
    # ==================================================

    def move_nodes(self):

        for node in self.nodes:
            node.move()

        self.discover_neighbors()
        self.create_edges()

        for edge in self.edges:
            edge.update_mobility()

    # ==================================================
    # Node Lookup
    # ==================================================

    def get_node(self, node_id):

        for node in self.nodes:

            if node.node_id == node_id:
                return node

        return None

    # ==================================================
    # DFS Connectivity Check
    # ==================================================

    def is_connected(self, source_id, destination_id):
        """
        Returns True if destination can be reached from source.
        """

        source = self.get_node(source_id)

        destination = self.get_node(destination_id)

        if source is None or destination is None:
            return False

        visited = set()

        stack = [source]

        while stack:

            current = stack.pop()

            if current.node_id == destination.node_id:
                return True

            if current.node_id in visited:
                continue

            visited.add(current.node_id)

            for neighbour in current.neighbors:

                if neighbour.node_id not in visited:
                    stack.append(neighbour)

        return False

    # ==================================================
    # Printing Helpers
    # ==================================================

    def print_nodes(self):

        print("\n========== Nodes ==========\n")

        for node in self.nodes:
            print(node)

    def print_neighbors(self):

        print("\n======= Neighbor Table =======\n")

        for node in self.nodes:
            node.print_neighbors()

    def print_edges(self):

        print("\n========== Links ==========\n")

        for edge in self.edges:
            print(edge)

    # ==================================================
    # Network Statistics
    # ==================================================

    def network_info(self):

        print("\n==============================")
        print("MANET INFORMATION")
        print("==============================")
        print("Total Nodes :", len(self.nodes))
        print("Total Links :", len(self.edges))
        print("==============================")

    # ==================================================

    def __str__(self):

        return (
            f"Network("
            f"nodes={len(self.nodes)}, "
            f"edges={len(self.edges)})"
        )