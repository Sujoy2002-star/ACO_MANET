"""
test_load_balancer.py
"""

from route_cache import RouteCache
from load_balancer import LoadBalancer

cache = RouteCache()

cache.add_route(
    19,
    [0, 5, 8, 19],
    95.2
)

cache.add_route(
    19,
    [0, 3, 7, 19],
    91.4
)

cache.add_route(
    19,
    [0, 2, 6, 19],
    88.1
)

balancer = LoadBalancer(cache)

balancer.initialize()

balancer.increase_load([0, 5, 8, 19])
balancer.increase_load([0, 5, 8, 19])
balancer.increase_load([0, 3, 7, 19])

balancer.print_loads()

print()
print("Least Loaded Route")

print(
    balancer.least_loaded_route(19)
)