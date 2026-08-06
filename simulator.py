"""
simulator.py

ARA MANET Simulator

Complete Simulation Controller
"""

from network import Network
from route_discovery import RouteDiscovery
from route_maintenance import RouteMaintenance
from route_failure import RouteFailure


class Simulator:

    def __init__(self):

        self.network = Network()

        self.discovery = RouteDiscovery(self.network)

        self.maintenance = RouteMaintenance(self.network)

        self.failure = RouteFailure(self.network)

    # =====================================================

    def run(self):

        print()
        print("========================================")
        print(" ARA MANET SIMULATION ")
        print("========================================")

        source = 0
        destination = len(self.network.nodes) - 1

        print()
        print(f"Source      : {source}")
        print(f"Destination : {destination}")

        # ---------------------------------------
        # Route Discovery
        # ---------------------------------------

        rrep = self.discovery.discover(
            source,
            destination
        )

        if rrep is None:

            print()

            print("Simulation Failed")

            return

        # ---------------------------------------
        # Route Maintenance
        # ---------------------------------------

        self.maintenance.update_route(rrep)

        # ---------------------------------------
        # Link Failure Simulation
        # ---------------------------------------

        path = rrep.path

        if len(path) >= 2:

            self.failure.link_failed(

                path[0],

                path[1]

            )

        # ---------------------------------------
        # Route Recovery
        # ---------------------------------------

        self.failure.recover(
            source,
            destination
        )

        print()
        print("========================================")
        print(" Simulation Finished ")
        print("========================================")