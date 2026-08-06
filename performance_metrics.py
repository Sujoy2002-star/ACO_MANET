class PerformanceMetrics:

    def __init__(self):

        self.sent = 0
        self.received = 0

        self.total_delay = 0.0

        self.total_energy = 0.0

        self.total_bits = 0

    # ===================================

    def packet_sent(self):

        self.sent += 1

    # ===================================

    def packet_received(

        self,

        delay,

        energy,

        packet_size=1024

    ):

        self.received += 1

        self.total_delay += delay

        self.total_energy += energy

        self.total_bits += packet_size * 8

    # ===================================

    def pdr(self):

        if self.sent == 0:

            return 0

        return (

            self.received /

            self.sent

        ) * 100

    # ===================================

    def packet_loss(self):

        return self.sent - self.received

    # ===================================

    def average_delay(self):

        if self.received == 0:

            return 0

        return (

            self.total_delay /

            self.received

        )

    # ===================================

    def throughput(

        self,

        simulation_time

    ):

        if simulation_time == 0:

            return 0

        return (

            self.total_bits /

            simulation_time

        )

    # ===================================

    def average_energy(self):

        if self.received == 0:

            return 0

        return (

            self.total_energy /

            self.received

        )

    # ===================================

    def print_report(

        self,

        simulation_time

    ):

        print()

        print("========== Performance ==========")

        print(

            "Packets Sent      :",

            self.sent

        )

        print(

            "Packets Received  :",

            self.received

        )

        print(

            "Packet Loss       :",

            self.packet_loss()

        )

        print(

            "PDR (%)           :",

            round(

                self.pdr(),

                2

            )

        )

        print(

            "Average Delay     :",

            round(

                self.average_delay(),

                2

            )

        )

        print(

            "Throughput(bps)   :",

            round(

                self.throughput(

                    simulation_time

                ),

                2

            )

        )

        print(

            "Average Energy    :",

            round(

                self.average_energy(),

                2

            )

        )

            # ===================================

    def summary(self, simulation_time):
        """
        Return all performance
        metrics as a dictionary.
        """

        return {

            "sent": self.sent,

            "received": self.received,

            "packet_loss": self.packet_loss(),

            "pdr": self.pdr(),

            "delay": self.average_delay(),

            "throughput": self.throughput(
                simulation_time
            ),

            "energy": self.average_energy()

        }