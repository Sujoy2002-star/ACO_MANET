from ant import Ant


class RREQAnt(Ant):

    def __init__(self, source, destination):

        super().__init__(source, destination)

        self.minimum_bandwidth = float("inf")

        self.total_delay = 0.0

        self.minimum_stability = float("inf")

        self.minimum_buffer = float("inf")

    def update_qos(self, edge):

        self.minimum_bandwidth = min(
            self.minimum_bandwidth,
            edge.bandwidth
        )

        self.total_delay += edge.delay

        self.minimum_stability = min(
            self.minimum_stability,
            edge.stability
        )

        self.minimum_buffer = min(
            self.minimum_buffer,
            edge.buffer
        )

    def visit_edge(self, next_node, edge):

        self.update_qos(edge)

        self.visit(next_node)

    def route_found(self):
        """
        Destination reached.
        """

        self.mark_destination_reached()

    def __str__(self):

        return (

            f"RREQAnt("
            f"id={self.ant_id}, "

            f"src={self.source}, "

            f"dst={self.destination}, "

            f"hops={self.hops}, "

            f"BW={self.minimum_bandwidth}, "

            f"Delay={self.total_delay}, "

            f"Stability={self.minimum_stability}, "

            f"Buffer={self.minimum_buffer}"
            f")"

        )
    
    def copy(self):

        new_ant = RREQAnt(
        self.source,
        self.destination
    )

    # Routing State
        new_ant.current_node = self.current_node
        new_ant.previous_node = self.previous_node

        new_ant.path = list(self.path)
        new_ant.visited = set(self.visited)

        new_ant.hops = self.hops

    # Optional fields
        if hasattr(self, "ttl"):
            new_ant.ttl = self.ttl

        new_ant.created_time = self.created_time
        new_ant.arrival_time = self.arrival_time
        new_ant.reached_destination = self.reached_destination

    # QoS Metrics
        new_ant.minimum_bandwidth = self.minimum_bandwidth
        new_ant.total_delay = self.total_delay
        new_ant.minimum_stability = self.minimum_stability
        new_ant.minimum_buffer = self.minimum_buffer

        return new_ant