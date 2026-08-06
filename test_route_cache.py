from route_cache import RouteCache

cache = RouteCache()

cache.add_route(
    10,
    [0, 4, 7, 10],
    88.5
)

cache.add_route(
    10,
    [0, 5, 8, 10],
    92.4
)

cache.add_route(
    10,
    [0, 3, 6, 10],
    81.2
)

cache.print_cache()

print()

print("Best Route")

print(cache.get_best_route(10))

print()

print("Backup Routes")

print(cache.get_backup_routes(10))