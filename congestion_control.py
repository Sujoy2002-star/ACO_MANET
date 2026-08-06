"""
congestion_control.py

ARA MANET Routing Version 2.0

Research Paper Extension

Congestion Controller
"""

class CongestionController:

    def __init__(self):

        self.queue_limit = 80

    # ======================================================

    def is_congested(self, edge):
        """
        Return True if edge buffer
        indicates congestion.
        """

        return edge.buffer >= self.queue_limit

    # ======================================================

    def congestion_level(self, edge):

        return round(
            (edge.buffer / 100.0) * 100,
            2
        )

    # ======================================================

    def print_status(self, edge):

        print()

        print("========== Congestion ==========")

        print(
            f"Buffer : {edge.buffer}"
        )

        print(
            f"Congestion : {self.congestion_level(edge)}%"
        )

        if self.is_congested(edge):

            print("Status : CONGESTED")

        else:

            print("Status : NORMAL")