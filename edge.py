"""
edge.py

Research Paper Version
Edge (Link) Class

An Efficient Ant Colony Based Routing Algorithm
for Better QoS in MANET
"""
from mobility_prediction import MobilityPrediction
import random
from adaptive_qos import AdaptiveQoS

from config import *

class Edge:

    def qos_score(self):

        return AdaptiveQoS.route_score(self)

    def __init__(self, node1, node2):

        self.node1 = node1
        self.node2 = node2
        self.failed = False

        def fail(self):
            self.failed = True

        def recover(self):
            self.failed = False

# ---------------------------------------
# QoS Parameters
# ---------------------------------------

        self.bandwidth = random.randint(
        MIN_BANDWIDTH,
        MAX_BANDWIDTH
    )

        self.delay = random.randint(
        MIN_DELAY,
        MAX_DELAY
    )

        self.stability = random.randint(
        MIN_STABILITY,
        MAX_STABILITY
    )

        self.buffer = random.randint(
        MIN_BUFFER,
        MAX_BUFFER
    )

# -------- Phase 29 --------

        self.energy = random.randint(
        40,
        100
    )

        self.link_stability = self.stability

        # ---------------------------------------
        # Pheromone
        # ---------------------------------------

        self.pheromone = INITIAL_PHEROMONE

        # ---------------------------------------
        # Visibility (Equation 6)
        # ---------------------------------------

        self.visibility = self.calculate_visibility()

# ---------------------------------------
# Mobility Prediction
# ---------------------------------------

        self.mobility_score = 1.0

        MobilityPrediction.update_edge(self)

    # ======================================================

    def calculate_visibility(self):

        """
        Equation (6)

                    B^αB × T^αT × BUF^αBUF
        η = -----------------------------------
                        D^αD
        """

        numerator = (

            (self.bandwidth ** ALPHA_BANDWIDTH)

            *

            (self.stability ** ALPHA_STABILITY)

            *

            (self.buffer ** ALPHA_BUFFER)

        )

        denominator = (

            self.delay ** ALPHA_DELAY

        )

        if denominator == 0:
            denominator = 1

        return numerator / denominator

    # ======================================================

    def pheromone_deposit(self):

        """
        Equation (5)

                    B^βB × T^βT × BUF^βBUF
        Δτ = -----------------------------------
                        D^βD
        """

        numerator = (

            (self.bandwidth ** BETA_BANDWIDTH)

            *

            (self.stability ** BETA_STABILITY)

            *

            (self.buffer ** BETA_BUFFER)

        )

        denominator = (

            self.delay ** BETA_DELAY

        )

        if denominator == 0:
            denominator = 1

        return numerator / denominator

    # ======================================================

    def add_pheromone(self, amount):

        self.pheromone += amount

    # ======================================================

    def evaporate(self, evaporation_rate):

        self.pheromone *= (1 - evaporation_rate)

    # ======================================================

    def reset_pheromone(self):

        self.pheromone = INITIAL_PHEROMONE

    # ======================================================

    def print_qos(self):

        print("Mobility  :", round(self.mobility_score, 4))

        print()

        print("Bandwidth :", self.bandwidth, "Mbps")

        print("Delay     :", self.delay, "ms")

        print("Stability :", self.stability, "sec")

        print("Buffer    :", self.buffer, "packets")

        print("Visibility:", round(self.visibility, 2))

        print("Deposit   :", round(self.pheromone_deposit(), 2))

        print("Pheromone :", round(self.pheromone, 2))

    # ======================================================

    def __str__(self):

        return (

            f"{self.node1.node_id}"

            f" <--> "

            f"{self.node2.node_id}"

        )
    
    # ======================================================

    def update_mobility(self):
        
        MobilityPrediction.update_edge(self)