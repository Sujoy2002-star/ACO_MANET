from config import (
    INITIAL_PHEROMONE,
    EVAPORATION_RATE,
    BETA_BANDWIDTH,
    BETA_STABILITY,
    BETA_BUFFER,
    BETA_DELAY
)

class AdaptivePheromone:

    def __init__(self):

        self.base_evaporation = EVAPORATION_RATE

        self.history = []

    @staticmethod
    def qos_deposit(route):

        delay = max(route.delay, 1.0)

        bandwidth = max(route.bandwidth, 1.0)

        stability = max(route.stability, 1.0)

        buffer = max(getattr(route, "buffer", 100), 1.0)

        deposit = (

            (bandwidth ** BETA_BANDWIDTH)

            *

            (stability ** BETA_STABILITY)

            *

            (buffer ** BETA_BUFFER)

        ) / (

            delay ** BETA_DELAY

        )

        return deposit

    @staticmethod
    def mobility_factor(edge):

        mobility = getattr(edge, "mobility_score", 1.0)

        if mobility < 0:
            mobility = 0.0

        if mobility > 1:
            mobility = 1.0

        return mobility

    def adaptive_deposit(self, route, edge):

        qos = self.qos_deposit(route)

        mobility = self.mobility_factor(edge)

        return qos * mobility

    @staticmethod
    def initial_value():

        return INITIAL_PHEROMONE

    def reset_history(self):

        self.history = []

    def dynamic_evaporation(self, edge):

        mobility = self.mobility_factor(edge)

        evaporation = self.base_evaporation + (
            (1.0 - mobility) * 0.30
        )

        evaporation = max(0.05, evaporation)
        evaporation = min(0.90, evaporation)

        return evaporation

    def reinforce_edge(self, edge, route):

        deposit = self.adaptive_deposit(
            route,
            edge
        )

        evaporation = self.dynamic_evaporation(edge)

        edge.pheromone *= (1.0 - evaporation)

        edge.pheromone += deposit

        edge.pheromone = max(edge.pheromone, 0.01)

        self.history.append({

            "edge": str(edge),

            "deposit": round(deposit, 4),

            "evaporation": round(evaporation, 4),

            "pheromone": round(edge.pheromone, 4)

        })

        return edge.pheromone

    def reinforce_route(
        self,
        network,
        route
    ):

        path = route.path

        if len(path) < 2:
            return

        for i in range(len(path)-1):

            node1 = network.get_node(path[i])
            node2 = network.get_node(path[i+1])

            if node1 is None or node2 is None:
                continue

            edge = node1.get_edge(node2)

            if edge is None:
                continue

            self.reinforce_edge(
                edge,
                route
            )

    def learning_score(self, route):

        delay = max(route.delay, 1.0)

        bandwidth = max(route.bandwidth, 1.0)

        stability = max(route.stability, 1.0)

        buffer = max(getattr(route, "buffer", 100), 1.0)

        score = (
            bandwidth
            *
            stability
            *
            buffer
        ) / delay

        return score

    def adaptive_learning(
        self,
        network,
        route
    ):

        learning = self.learning_score(route)

        self.reinforce_route(
            network,
            route
        )

        return learning

    def print_history(self):

        print()

        print("========== Adaptive Reinforcement ==========")

        if len(self.history) == 0:

            print("No Reinforcement Yet")

            return

        for item in self.history:

            print(
                f"{item['edge']} "
                f"Deposit={item['deposit']} "
                f"Evap={item['evaporation']} "
                f"Pheromone={item['pheromone']}"
            )