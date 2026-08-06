import math
import random

from probability import ProbabilityCalculator

from config import (
    NETWORK_WIDTH,
    NETWORK_HEIGHT,
    MAX_SPEED,
    TRANSMISSION_RANGE,
    INITIAL_PHEROMONE,
)


class Node:

    def __init__(self, node_id):

        self.node_id = node_id

        # Position
        self.x = random.uniform(0, NETWORK_WIDTH)
        self.y = random.uniform(0, NETWORK_HEIGHT)

        # Velocity
        self.vx = random.uniform(-MAX_SPEED, MAX_SPEED)
        self.vy = random.uniform(-MAX_SPEED, MAX_SPEED)

        # Neighbor Information
        self.neighbors = []

        # key = neighbor_id
        # value = Edge
        self.edges = {}

        # Routing Tables
        self.phero_table = {}
        self.prob_table = {}

    def distance(self, other):

        return math.sqrt(
            (self.x - other.x) ** 2 +
            (self.y - other.y) ** 2
        )

    def discover_neighbors(self, nodes):

        self.neighbors.clear()
        self.edges.clear()
        self.phero_table.clear()
        self.prob_table.clear()

        for node in nodes:

            if node.node_id == self.node_id:
                continue

            if self.distance(node) <= TRANSMISSION_RANGE:

                self.neighbors.append(node)

                self.phero_table[node.node_id] = INITIAL_PHEROMONE
                self.prob_table[node.node_id] = 0.0

    def add_edge(self, neighbor, edge):

        self.edges[neighbor.node_id] = edge

    def get_edge(self, neighbor):

        return self.edges.get(neighbor.node_id)

    def update_probability_table(self):

        if len(self.neighbors) == 0:
            return

        neighbour_edges = list(self.edges.values())

        for node in self.neighbors:

            edge = self.get_edge(node)

            if edge is None:
                continue

            self.prob_table[node.node_id] = (
                ProbabilityCalculator.routing_probability(
                    edge,
                    neighbour_edges
                )
            )

    def move(self):

        self.x += self.vx
        self.y += self.vy

        if self.x < 0 or self.x > NETWORK_WIDTH:
            self.vx *= -1

        if self.y < 0 or self.y > NETWORK_HEIGHT:
            self.vy *= -1

        self.x = max(0, min(self.x, NETWORK_WIDTH))
        self.y = max(0, min(self.y, NETWORK_HEIGHT))

    def hello(self):

        print(f"Node {self.node_id} says HELLO")

    def print_neighbors(self):

        print(f"\nNode {self.node_id}")

        if len(self.neighbors) == 0:
            print("No Neighbors")
            return

        print("Neighbors")

        for node in self.neighbors:

            edge = self.get_edge(node)

            if edge is None:

                print(f"Node {node.node_id}")

            else:

                print(
                    f"Node {node.node_id}"
                    f"  P={edge.pheromone:.2f}"
                    f"  V={edge.visibility:.2f}"
                    f"  Prob={self.prob_table[node.node_id]:.4f}"
                )

    def processing_delay(self):
        """
        Processing delay in milliseconds.
        """
        return random.uniform(1.0, 5.0)

    def consume_energy(self):
        """
        Energy consumed for one packet.
        """
        return random.uniform(0.5, 2.0)

    def __str__(self):

        return (
            f"Node({self.node_id}) "
            f"Position=({self.x:.1f}, {self.y:.1f})"
        )