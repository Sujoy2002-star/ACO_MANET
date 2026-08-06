import matplotlib.pyplot as plt


class NetworkVisualizer:

    def __init__(self, network):

        self.network = network

    def draw(self, route=None):

        plt.figure(figsize=(10, 8))

        visited = set()

        for edge in self.network.edges:

            x1 = edge.node1.x
            y1 = edge.node1.y

            x2 = edge.node2.x
            y2 = edge.node2.y

            pair = tuple(sorted((edge.node1.node_id,
                                 edge.node2.node_id)))

            if pair in visited:
                continue

            visited.add(pair)

            plt.plot(
                [x1, x2],
                [y1, y2],
                color="gray",
                linewidth=1
            )

        for node in self.network.nodes:

            plt.scatter(
                node.x,
                node.y,
                s=120,
                color="royalblue"
            )

            plt.text(
                node.x + 2,
                node.y + 2,
                str(node.node_id),
                fontsize=9
            )

        if route is not None:

            for i in range(len(route) - 1):

                n1 = self.network.get_node(route[i])
                n2 = self.network.get_node(route[i + 1])

                plt.plot(
                    [n1.x, n2.x],
                    [n1.y, n2.y],
                    color="red",
                    linewidth=3
                )

        plt.title("ARA MANET Network")

        plt.xlabel("X")

        plt.ylabel("Y")

        plt.grid(True)

        plt.show()