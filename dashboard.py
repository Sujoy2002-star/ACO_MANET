"""
dashboard.py

ARA MANET Routing Version 2.0

Simulation Dashboard
"""

class Dashboard:

    def __init__(self):

        self.metrics = {}

    # ===========================================

    def update(
        self,
        pdr,
        delay,
        throughput,
        energy
    ):

        self.metrics = {

            "PDR": pdr,
            "Delay": delay,
            "Throughput": throughput,
            "Energy": energy

        }

    # ===========================================

    def print_dashboard(self):

        print()
        print("=" * 45)
        print("        ARA MANET DASHBOARD")
        print("=" * 45)

        print(f"PDR (%)          : {self.metrics['PDR']:.2f}")
        print(f"Delay (ms)       : {self.metrics['Delay']:.2f}")
        print(f"Throughput (bps) : {self.metrics['Throughput']:.2f}")
        print(f"Energy           : {self.metrics['Energy']:.2f}")

        print("=" * 45)

    # ===========================================

    def health_status(self):

        print()

        if self.metrics["PDR"] >= 95:

            print("Network Health : EXCELLENT")

        elif self.metrics["PDR"] >= 90:

            print("Network Health : GOOD")

        else:

            print("Network Health : POOR")

        if self.metrics["Delay"] <= 15:

            print("Delay Status   : NORMAL")

        else:

            print("Delay Status   : HIGH")

        if self.metrics["Energy"] <= 0.40:

            print("Energy Status  : OPTIMIZED")

        else:

            print("Energy Status  : HIGH USAGE")