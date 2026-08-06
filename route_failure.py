"""
route_failure.py

ARA Route Failure

Research Paper
Route Recovery
"""

from local_route_repair import LocalRouteRepair
from route_discovery import RouteDiscovery


class RouteFailure:

    def __init__(self, network):

        self.network = network
        
        self.local_repair = LocalRouteRepair(
    network
)
        self.discovery = RouteDiscovery(network)

    # =====================================================

    def link_failed(self, node1_id, node2_id):

        """
        Simulate Link Failure.
        """

        node1 = self.network.get_node(node1_id)

        node2 = self.network.get_node(node2_id)

        if node1 is None or node2 is None:

            return False

        edge = node1.get_edge(node2)

        if edge is None:

            return False

        # Remove edge
        if node2.node_id in node1.edges:
            del node1.edges[node2.node_id]

        if node1.node_id in node2.edges:
            del node2.edges[node1.node_id]
            edge.failed = True

        print()

        print("=================================")
        print(" LINK FAILURE DETECTED")
        print("=================================")

        print(f"{node1_id} <--> {node2_id}")

        return True

    # =====================================================

    def recover(self, source_id, destination_id):

        """
        Start new route discovery.
        """

        print()

        print("Searching Alternate Route...")

        rrep = self.discovery.discover(

            source_id,

            destination_id

        )

        if rrep is None:

            print()

            print("No Alternate Route Found")

            return None

        print()

        print("Alternate Route Established")

        return rrep
    
    # =====================================================
    # Local Route Repair
    # =====================================================

    def local_recovery(
        self,
        repair_node,
        destination,
        blocked_edges=None
    ):
        """
        Start Local Route Repair.
        """

        print()

        print("========== Local Route Repair ==========")

        path = self.local_repair.repair(

            repair_node,

            destination,

            blocked_edges

        )

        if path is None:

            print()

            print("Local Repair Failed")

            return None

        print()

        print("Recovered Path")

        print(" -> ".join(map(str, path)))

        return path