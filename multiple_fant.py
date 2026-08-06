"""
multiple_fant.py

Multiple Forward Ant Manager

Version 2.0

Research Paper
"""

from config import N_RREQ_ANTS
from rreq_ant import RREQAnt


class MultipleForwardAnts:

    def __init__(self):

        self.forward_ants = []

    # =============================================

    def generate(self, source_id, destination_id):

        """
        Generate N Forward Ants.
        """

        self.forward_ants.clear()

        for _ in range(N_RREQ_ANTS):

            ant = RREQAnt(
                source_id,
                destination_id
            )

            self.forward_ants.append(ant)

        return self.forward_ants

    # =============================================

    def __len__(self):

        return len(self.forward_ants)

    # =============================================

    def __iter__(self):

        return iter(self.forward_ants)