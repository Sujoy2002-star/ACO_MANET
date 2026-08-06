"""
test_route_maintenance.py
"""

from network import Network
from route_discovery import RouteDiscovery
from route_maintenance import RouteMaintenance
from route_cache import RouteCache


# ----------------------------------------
# Create Network
# ----------------------------------------

network = Network()

# ----------------------------------------
# Create Route Cache
# ----------------------------------------

route_cache = RouteCache()

# ----------------------------------------
# Create Discovery & Maintenance
# ----------------------------------------

discovery = RouteDiscovery(network)

maintenance = RouteMaintenance(
    network,
    route_cache
)

# ----------------------------------------
# Source & Destination
# ----------------------------------------

source = 0
destination = len(network.nodes) - 1

# ----------------------------------------
# Route Discovery
# ----------------------------------------

route = discovery.discover(
    source,
    destination
)

# ----------------------------------------
# Store Route in Cache (if applicable)
# ----------------------------------------

# Only if the returned object has these attributes
if route is not None and hasattr(route, "primary"):

    route_cache.add_multipath_route(
        destination,
        route
    )

# ----------------------------------------
# Route Maintenance
# ----------------------------------------

if route is not None:

    maintenance.update_route(route)