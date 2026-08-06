"""
pheromone.py

Research Paper Version

Pheromone Management
Equation (5)

An Efficient Ant Colony Based Routing Algorithm
for Better Quality of Services in MANET
"""

from config import (
    EVAPORATION_RATE,
    BETA_BANDWIDTH,
    BETA_DELAY,
    BETA_STABILITY,
    BETA_BUFFER,
)

from adaptive_pheromone import AdaptivePheromone


class PheromoneManager:
    """
    Pheromone Management
    """

    def __init__(self):
        self.adaptive = AdaptivePheromone()

    # =====================================================
    # Equation (5)
    # =====================================================

    @staticmethod
    def calculate_deposit(edge):
        """
        Research Equation (5)

                    B^β × T^β × BUF^β
        Δτ = -------------------------------
                     D^β
        """

        numerator = (
            (edge.bandwidth ** BETA_BANDWIDTH)
            * (edge.stability ** BETA_STABILITY)
            * (edge.buffer ** BETA_BUFFER)
        )

        denominator = edge.delay ** BETA_DELAY

        if denominator <= 0:
            denominator = 1

        return numerator / denominator

    # =====================================================
    # Deposit
    # =====================================================

    @staticmethod
    def deposit(edge):

        delta = PheromoneManager.calculate_deposit(edge)

        edge.pheromone += delta

        return delta

    # =====================================================
    # Evaporation
    # =====================================================

    @staticmethod
    def evaporate(edge):

        edge.pheromone *= (1 - EVAPORATION_RATE)

    # =====================================================
    # Standard Update
    # =====================================================

    @staticmethod
    def update(edge):

        PheromoneManager.evaporate(edge)

        return PheromoneManager.deposit(edge)

    # =====================================================
    # Reset
    # =====================================================

    @staticmethod
    def reset(edge, value=1.0):

        edge.pheromone = value

    # =====================================================
    # Adaptive Reinforcement
    # =====================================================

    def adaptive_update(self, network, rrep):
        """
        Adaptive QoS + Mobility Reinforcement
        """

        if rrep is None:
            return 0.0

        learning_score = self.adaptive.adaptive_learning(
            network,
            rrep
        )

        print()
        print("========== Adaptive Reinforcement ==========")

        self.adaptive.print_history()

        return learning_score