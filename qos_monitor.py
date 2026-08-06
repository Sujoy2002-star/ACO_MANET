"""
qos_monitor.py

ARA MANET Version 2.0

QoS Monitoring
"""

import random


class QoSMonitor:

    def __init__(self, network):

        self.network = network

    # =====================================================

    def update_link(self, edge):
        """
        Simulate changing QoS.
        """

        edge.bandwidth = max(
            1,
            edge.bandwidth + random.randint(-5, 5)
        )

        edge.delay = max(
            1,
            edge.delay + random.randint(-3, 3)
        )

        edge.stability = max(
            1,
            min(
                100,
                edge.stability + random.randint(-5, 5)
            )
        )

        edge.buffer = max(
            1,
            min(
                100,
                edge.buffer + random.randint(-5, 5)
            )
        )

    # =====================================================

    def monitor(self):
        """
        Update every network link once,
        print current QoS values and
        return average network QoS.
        """

        print()
        print("========== QoS Monitor ==========")

        total_bw = 0
        total_delay = 0
        total_stability = 0
        total_buffer = 0

        total_links = 0

        visited = set()

        for node in self.network.nodes:

            for edge in node.edges.values():

                edge_id = tuple(
                    sorted(
                        (
                            edge.node1.node_id,
                            edge.node2.node_id
                        )
                    )
                )

                # Prevent counting same edge twice
                if edge_id in visited:
                    continue

                visited.add(edge_id)

                self.update_link(edge)

                print(
                    f"{edge.node1.node_id}"
                    f" <-> "
                    f"{edge.node2.node_id}"
                    f" | BW={edge.bandwidth}"
                    f" Delay={edge.delay}"
                    f" Stability={edge.stability}"
                    f" Buffer={edge.buffer}"
                )

                total_bw += edge.bandwidth
                total_delay += edge.delay
                total_stability += edge.stability
                total_buffer += edge.buffer

                total_links += 1

        if total_links == 0:

            return {
                "avg_bandwidth": 0,
                "avg_delay": 0,
                "avg_stability": 0,
                "avg_buffer": 0
            }

        return {

            "avg_bandwidth":
                total_bw / total_links,

            "avg_delay":
                total_delay / total_links,

            "avg_stability":
                total_stability / total_links,

            "avg_buffer":
                total_buffer / total_links

        }