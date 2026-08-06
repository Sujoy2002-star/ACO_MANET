"""
test_auto_route_switch.py
"""
import route_cache

print(route_cache.__file__)

from auto_route_switch import AutoRouteSwitch
from route_cache import RouteCache

cache = RouteCache()

cache.add_route(
    19,
    [0, 5, 8, 19],
    95.4
)

cache.add_route(
    19,
    [0, 3, 7, 19],
    89.8
)

cache.add_route(
    19,
    [0, 2, 6, 19],
    82.1
)

switcher = AutoRouteSwitch(cache)

switcher.switch_route(
    destination=19,
    bandwidth=18,
    delay=120,
    stability=24,
    buffer=12
)

from route_cache import RouteCache

cache = RouteCache()

print(dir(cache))