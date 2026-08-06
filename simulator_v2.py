from mobility_prediction import MobilityPrediction
import random

from network import Network

from multipath_route_discovery import MultipathRouteDiscovery
from route_maintenance import RouteMaintenance
from route_failure import RouteFailure

from route_cache import RouteCache
from qos_monitor import QoSMonitor
from performance_metrics import PerformanceMetrics

from results_logger import ResultsLogger
from dashboard import Dashboard
from graph_generator import GraphGenerator
from load_balancer import LoadBalancer


class SimulatorV2:

    def __init__(self):

        self.mobility = MobilityPrediction()

        self.network = Network()

        self.route_cache = RouteCache()

        self.discovery = MultipathRouteDiscovery(

        network=self.network,

        route_cache=self.route_cache

    )

        self.multipath = self.discovery

        self.maintenance = RouteMaintenance(
            self.network,
            self.route_cache
        )

        self.failure = RouteFailure(

            self.network

        )

        self.qos = QoSMonitor(

            self.network

        )
        self.metrics = PerformanceMetrics()

        self.logger = ResultsLogger()

        self.dashboard = Dashboard()

        self.graph = GraphGenerator()

        self.load_balancer = LoadBalancer(
            self.discovery
        )

        self.simulation_time = 20

        self.enable_multipath = True

        self.enable_local_repair = True

        self.enable_adaptive_qos = True

        self.enable_adaptive_pheromone = True

        self.enable_load_balancing = True

        self.primary_route = None

        self.backup_routes = []

        self.active_route = None

        self.route_index = 0

        self.total_route_switches = 0

        self.total_local_repairs = 0

        self.total_link_failures = 0

        self.total_packets = 0

        self.total_delivered = 0

        self.load_balance_counter = {}

        self.multipath_statistics = {

            "primary_used": 0,

            "backup_used": 0,

            "switches": 0,

            "load_balanced_packets": 0

        }

        print()

        print("========================================")

        print(" Research Simulator V3 Initialized ")

        print("========================================")

        print()

        print("Adaptive QoS              : ON")

        print("Adaptive Pheromone        : ON")

        print("Mobility Prediction       : ON")

        print("Local Route Repair        : ON")

        print("Multipath Routing         : ON")

        print("Automatic Route Switching : ON")

        print("Load Balancing            : ON")

        print(type(self.discovery))
        print(self.discovery)
        print(hasattr(self.discovery, "get_primary_route"))

    def transmit_packet(self, rrep):

        print()
        print("========================================")
        print("      Packet Transmission")
        print("========================================")

        if self.active_route is not None:

            active_path = list(self.active_route.path)

            print("Using Active Route")

        elif rrep is not None:

            active_path = list(rrep.path)

            print("Using Route Discovery Path")

        else:

            print("No Valid Route Available")

            return None

        if len(active_path) < 2:

            print("Invalid Route")

            return None

        self.total_packets += 1

        self.multipath_statistics["primary_used"] += 1

        route_key = tuple(active_path)

        if route_key not in self.load_balance_counter:

            self.load_balance_counter[route_key] = 0

        self.load_balance_counter[route_key] += 1

        self.multipath_statistics["load_balanced_packets"] += 1

        total_delay = 0.0

        total_energy = 0.0

        hop_count = len(active_path) - 1

        failed_link = None

        print()

        print(
            "Transmission Path :",
            " -> ".join(map(str, active_path))
        )

        print(
            f"Hop Count : {hop_count}"
        )

        print(
            f"Transmission No. : {self.total_packets}"
        )

        for hop in range(hop_count):

            src = active_path[hop]

            dst = active_path[hop + 1]

            src_node = self.network.get_node(src)

            dst_node = self.network.get_node(dst)

            if src_node is None or dst_node is None:

                print()

                print(
                    f"Invalid Node : {src} -> {dst}"
                )

                failed_link = (src, dst)

                break

            edge = src_node.get_edge(dst_node)

            if edge is None or getattr(edge, "failed", False):

                print()

                print(
                    f"Link Failure : {src} -> {dst}"
                )

                failed_link = (src, dst)

                self.total_link_failures += 1

                break
            delay = src_node.processing_delay()

            energy = src_node.consume_energy()

            total_delay += delay

            total_energy += energy

            self.metrics.packet_sent()

            self.metrics.packet_received(

                delay=delay,

                energy=energy

            )

            print()

            print(
                f"{src} ---> {dst}"
            )

            print(
                f"Delay  : {delay:.2f} ms"
            )

            print(
                f"Energy : {energy:.2f}"
            )
        if failed_link is None:

            self.total_delivered += 1

            print()

            print("Destination Successfully Reached")
        if failed_link is not None:

            print()

            print("Searching Backup Route...")

            if self.backup_routes:

                backup = self.backup_routes.pop(0)

                self.active_route = backup

                self.primary_route = backup

                self.total_route_switches += 1

                self.multipath_statistics["backup_used"] += 1

                self.multipath_statistics["switches"] += 1

                route_key = tuple(backup.path)

                self.load_balance_counter.setdefault(

                    route_key,

                    0

                )

                self.load_balance_counter[route_key] += 1

                print()

                print("========================================")

                print(" Backup Route Activated ")

                print("========================================")

                print()

                print(

                    "New Route :",

                    " -> ".join(

                        map(str, backup.path)

                    )

                )

                print(

                    f"QoS Score : "

                    f"{backup.qos_score:.2f}"

                )

            else:

                print()

                print("No Backup Route Available")

                if self.enable_local_repair:

                    print()

                    print("Trying Local Route Repair...")

                    blocked_edges = {

                        tuple(

                            sorted(failed_link)

                        )

                    }

                    repaired_path = self.failure.local_recovery(

                        repair_node=failed_link[0],

                        destination=active_path[-1],

                        blocked_edges=blocked_edges

                    )

                    if repaired_path is not None:

                        print()

                        print("Local Repair Successful")

                        print(

                            " -> ".join(

                                map(str, repaired_path)

                            )

                        )

                        active_path = repaired_path

                    else:

                        print()

                        print("Local Repair Failed")

                        return None

                else:

                    return None
        print()

        print("========== Multipath Statistics ==========")

        print(

            f"Packets Sent      : {self.total_packets}"

        )

        print(

            f"Packets Delivered : {self.total_delivered}"

        )

        print(

            f"Route Switches    : {self.total_route_switches}"

        )

        print(

            f"Link Failures     : {self.total_link_failures}"

        )
        return {

            "path": active_path,

            "delay": total_delay,

            "energy": total_energy,

            "hops": hop_count

        }

    def run(self):

        print()

        print("========================================")

        print("     ARA MANET Simulator V3")

        print("========================================")

        source = 0

        destination = len(self.network.nodes) - 1

        attempts = 0

        while not self.network.is_connected(

            source,

            destination

        ):

            attempts += 1

            print()

            print(

                f"Generating Connected MANET "

                f"(Attempt {attempts})"

            )

            self.network = Network()

            self.discovery.network = self.network

            self.maintenance.network = self.network

            self.failure.network = self.network

            self.qos.network = self.network

            if attempts >= 20:

                print()

                print("Unable to Create Connected MANET")

                return

        print()

        print("Connected MANET Ready")

        print()

        print(f"Source      : {source}")

        print(f"Destination : {destination}")
        print()

        print("========================================")

        print(" Multipath Route Discovery ")

        print("========================================")

        routes = self.discovery.discover_routes(
            source,
            destination
        )

        if not routes:

            print()

            print("No Route Found")

            return
        print(type(self.discovery))
        print(dir(self.discovery))
        self.primary_route = self.discovery.get_primary_route()

        if self.primary_route is None:

            print()

            print("Primary Route Not Available")

            return

        self.active_route = self.primary_route

        health = self.maintenance.calculate_route_health(
            self.primary_route
        )

        print()

        print("========================================")
        print(" Route Health ")
        print("========================================")
        print(f"Health Score : {health:.4f}")

        print()

        print("Primary Route Selected")

        print(

            " -> ".join(

                map(

                    str,

                    self.primary_route.path

                )

            )

        )

        print(

            f"QoS Score : "

            f"{self.primary_route.qos_score:.2f}"

        )

        self.backup_routes = self.discovery.get_backup_routes()

        print()

        print(

            f"Backup Routes : "

            f"{len(self.backup_routes)}"

        )
        self.load_balancer.initialize()

        print()

        print(self.load_balancer)
        print()

        print("Synchronizing Multipath Route Cache...")

        for route in routes:

            self.route_cache.add_multipath_route(

                destination,

                route

            )

        print(

            f"{len(routes)} Routes Cached"

        )
        print()

        print("Adaptive QoS Enabled")

        qos_result = self.qos.monitor()

        if qos_result:

            print()

            print("Current QoS Status")

            for key, value in qos_result.items():

                print(

                    f"{key:20}: "

                    f"{round(value,2)}"

                )

        print()
        print("Updating Route Maintenance...")

        primary_route = self.discovery.get_primary_route()

        if primary_route is not None:

            self.maintenance.update_route(primary_route)

        else:

            print()
            print("No Primary Route Available")

        print()

        print("Starting Packet Transmission...")

        selected_route = self.load_balancer.distribute_packet()

        if selected_route is None:

            print()

            print("No Route Selected")

            return

        self.active_route = selected_route

        transmission = self.transmit_packet(

            selected_route

        )

        if transmission is not None:

            self.load_balancer.release_packet(

                selected_route

            )

        if self.load_balancer.is_congested(

            selected_route

        ):

            print()

            print("Route Congested")

            print("Switching Route...")

            new_route = self.load_balancer.switch_route()

            if new_route is not None:

                self.active_route = new_route
        print()

        print("Simulating Random Link Failure...")

        if transmission is None:
            print()
            print("Packet Transmission Failed")
            return
        path = transmission["path"]

        blocked_edges = set()

        if len(path) >= 2:

            failed_link = (

                path[0],

                path[1]

            )

            blocked_edges.add(

                tuple(

                    sorted(

                        failed_link

                    )

                )

            )

            self.failure.link_failed(

                failed_link[0],

                failed_link[1]

            )

            print(

                f"Broken Link : "

                f"{failed_link[0]}"

                f" -> "

                f"{failed_link[1]}"

            )

        if self.enable_local_repair:

            print()

            print(

                "Attempting Local Route Repair..."

            )

            repaired_path = self.failure.local_recovery(

                repair_node=failed_link[0],

                destination=destination,

                blocked_edges=blocked_edges

            )

            if repaired_path is not None:

                print()

                print("Local Repair Successful")

                print(

                    " -> ".join(

                        map(str, repaired_path)

                    )

                )

                self.total_local_repairs += 1

                self.route_cache.add_multipath_route(

                    destination,

                    self.primary_route

                )

            else:

                print()

                print(

                    "Local Repair Failed"

                )
                if repaired_path is None:
                    print()
                    print("Starting Full Route Rediscovery...")

            routes = self.discovery.discover_routes(

                source,

                destination

        )

        if routes:

            self.primary_route = self.discovery.get_primary_route()

            self.active_route = self.primary_route

            print()

            print("New Route Successfully Discovered")

            self.maintenance.update_route(

                self.primary_route

            )

        else:

            print()

            print("Route Rediscovery Failed")

            if self.backup_routes:

                backup = self.backup_routes.pop(0)

                self.active_route = backup

                self.primary_route = backup

                self.total_route_switches += 1

                self.multipath_statistics["backup_used"] += 1

                print()

                print("Backup Route Activated")

                print(

                    " -> ".join(

                        map(str, backup.path)

                    )

                )

            else:

                print()

                print("No Backup Route Available")

        print()

        print("========== Performance Metrics ==========")

        self.metrics.print_report(

            self.simulation_time

        )

        summary = self.metrics.summary(

            self.simulation_time

        )
        self.dashboard.update(

            pdr=summary["pdr"],

            delay=summary["delay"],

            throughput=summary["throughput"],

            energy=summary["energy"]

        )

        print()

        self.dashboard.print_dashboard()

        print()

        self.dashboard.health_status()
        self.logger.append(

            run=1,

            pdr=summary["pdr"],

            delay=summary["delay"],

            throughput=summary["throughput"],

            energy=summary["energy"]

        )

        print()

        print("Simulation Results Saved")

        perf = self.metrics.summary(self.simulation_time)
        stats = self.maintenance.get_statistics()

        print()
        print("========== Multipath Statistics ==========")

        print(f"Packets Sent           : {perf['sent']}")
        print(f"Packets Delivered      : {perf['received']}")
        print(f"Local Repairs          : {stats['local_repairs']}")
        print(f"Route Switches         : {stats['route_switches']}")
        print(f"Link Failures          : {stats['link_failures']}")
        print()

        print("========== Route Cache ==========")

        print(self.route_cache)

        print()

        print("========== Discovery Summary ==========")

        print(self.discovery)

        print()

        print("Generating Performance Graphs...")

        self.load_balancer.print_summary()

        print()

        print("========================================")

        print("      SIMULATION FINISHED")

        print("========================================")