from network import Network
from route_discovery import RouteDiscovery
from visualization import NetworkVisualizer

network = Network()

routing = RouteDiscovery(network)

visualizer = NetworkVisualizer(network)

source = 0

destination = len(network.nodes) - 1

rrep = routing.discover(
    source,
    destination
)

if rrep is not None:

    visualizer.draw(rrep.path)

else:

    visualizer.draw()