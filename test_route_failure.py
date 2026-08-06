"""
test_route_failure.py
"""

from network import Network
from route_discovery import RouteDiscovery
from route_failure import RouteFailure

network = Network()

routing = RouteDiscovery(network)

failure = RouteFailure(network)

source = 0
destination = len(network.nodes) - 1

rrep = routing.discover(
    source,
    destination
)

if rrep is None:

    exit()

path = rrep.path

if len(path) >= 2:

    failure.link_failed(

        path[0],

        path[1]

    )

failure.recover(

    source,

    destination

)