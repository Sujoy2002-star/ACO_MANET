"""
rrep_ant.py

Backward Ant (RREP_ANT)

ARA MANET Routing
Research Paper Implementation
"""

from ant import Ant


class RREPAnt(Ant):
    """
    Backward Ant

    Returns from destination
    to source.

    Updates pheromone values.
    """

    def __init__(self, rreq_ant):

        super().__init__(
            rreq_ant.source,
            rreq_ant.destination
        )

        # -------------------------
        # Copy Route
        # -------------------------

        self.path = list(rreq_ant.path)

        self.visited = set(rreq_ant.visited)

        self.hops = rreq_ant.hops

        # -------------------------
        # Copy QoS
        # -------------------------

        self.minimum_bandwidth = rreq_ant.minimum_bandwidth

        self.total_delay = rreq_ant.total_delay

        self.minimum_stability = rreq_ant.minimum_stability

        self.minimum_buffer = rreq_ant.minimum_buffer

        # Reverse Traversal

        self.current_index = len(self.path) - 1

    # ===================================================

    def has_next(self):
        """
        Source reached?
        """

        return self.current_index > 0

    # ===================================================

    def current_node_id(self):

        return self.path[self.current_index]

    # ===================================================

    def previous_node_id(self):

        return self.path[self.current_index - 1]

    # ===================================================

    def move_backward(self):
        """
        Move one hop backward.
        """

        if self.has_next():

            self.current_index -= 1

    # ===================================================

    def pheromone_value(self):
        """
        Paper Equation (5)

        Δτ
        """

        if self.total_delay == 0:

            return 0.0

        return (

            self.minimum_bandwidth

            *

            self.minimum_stability

            *

            self.minimum_buffer

        ) / self.total_delay

    # ===================================================

    def __str__(self):

        return (

            f"RREPAnt("

            f"id={self.ant_id}, "

            f"current={self.current_node_id()}, "

            f"remaining={self.current_index}, "

            f"deposit={self.pheromone_value():.2f}"

            f")"

        )
    
# =====================================================

def reinforcement_score(self):
    """
    Adaptive learning score.
    """

    if self.total_delay <= 0:

        return 0.0

    return (

        self.minimum_bandwidth

        *

        self.minimum_stability

        *

        self.minimum_buffer

    ) / self.total_delay

# =====================================================

def learning_score(self):
    """
    Route learning score.
    """

    if self.total_delay <= 0:
        return 0.0

    return (

        self.minimum_bandwidth *

        self.minimum_stability *

        self.minimum_buffer

    ) / self.total_delay