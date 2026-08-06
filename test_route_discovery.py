"""
test_route_discovery.py
"""

from network import Network
from route_discovery import RouteDiscovery

network = Network()

routing = RouteDiscovery(network)

source = 0

destination = len(network.nodes) - 1

rrep = routing.discover(
    source,
    destination
)

if rrep is not None:

    print()

    print("Backward Ant")

    print(rrep)