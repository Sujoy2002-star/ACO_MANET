"""
ant.py

Base Ant Class
ARA MANET Routing

Research Paper:
ARA - Ant Colony Routing
Base Class for Forward and Backward Ants
"""

from __future__ import annotations

import uuid
import time

from typing import List, Optional


class Ant:
    """
    Base Ant

    Parent class of
    RREQAnt
    RREPAnt
    """

    def __init__(self, source: int, destination: int):

        # Unique Ant ID
        self.ant_id: str = str(uuid.uuid4())[:8]

        # Source Node
        self.source: int = source

        # Destination Node
        self.destination: int = destination

        # Current Position
        self.current_node: int = source

        # Previous Node
        self.previous_node: Optional[int] = None

        # Complete Path
        self.path: List[int] = [source]

        # Visited Nodes
        self.visited: set[int] = {source}

        # Hop Count
        self.hops: int = 0

        # Creation Time
        self.created_time: float = time.time()

        # Arrival Time
        self.arrival_time: Optional[float] = None

        # Whether destination reached
        self.reached_destination: bool = False

    # -------------------------------------------------

    def visit(self, node_id: int):
        """
        Move Ant to next node.
        """

        self.previous_node = self.current_node
        self.current_node = node_id

        self.path.append(node_id)
        self.visited.add(node_id)

        self.hops += 1

    # -------------------------------------------------

    def has_visited(self, node_id: int) -> bool:
        """
        Check if node already visited.
        """

        return node_id in self.visited

    # -------------------------------------------------

    def mark_destination_reached(self):
        """
        Destination reached.
        """

        self.reached_destination = True
        self.arrival_time = time.time()

    # -------------------------------------------------

    def travel_time(self) -> float:
        """
        Total travel time.
        """

        if self.arrival_time is None:
            return 0.0

        return self.arrival_time - self.created_time

    # -------------------------------------------------

    def path_length(self) -> int:
        """
        Number of nodes in path.
        """

        return len(self.path)

    # -------------------------------------------------

    def copy_path(self) -> List[int]:
        """
        Return a copy of traversed path.
        """

        return list(self.path)

    # -------------------------------------------------

    def __str__(self):

        return (
            f"Ant("
            f"id={self.ant_id}, "
            f"src={self.source}, "
            f"dst={self.destination}, "
            f"hops={self.hops})"
        )