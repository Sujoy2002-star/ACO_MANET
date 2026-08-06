"""
comparison.py

ARA MANET Routing Version 2.0

Original ARA vs Enhanced ARA
Comparison Module
"""

class Comparison:

    def __init__(self):

        self.original = {}

        self.enhanced = {}

    # ============================================

    def set_original(
        self,
        pdr,
        delay,
        throughput,
        energy
    ):

        self.original = {

            "PDR": pdr,
            "Delay": delay,
            "Throughput": throughput,
            "Energy": energy

        }

    # ============================================

    def set_enhanced(
        self,
        pdr,
        delay,
        throughput,
        energy
    ):

        self.enhanced = {

            "PDR": pdr,
            "Delay": delay,
            "Throughput": throughput,
            "Energy": energy

        }

    # ============================================

    def print_table(self):

        print()
        print("========== ARA Comparison ==========")
        print()

        print(
            "{:<15}{:<15}{:<15}".format(
                "Metric",
                "Original",
                "Enhanced"
            )
        )

        print("-" * 45)

        for key in self.original:

            print(

                "{:<15}{:<15}{:<15}".format(

                    key,

                    self.original[key],

                    self.enhanced[key]

                )

            )

    # ============================================

    def improvement(self):

        print()

        print("========== Improvement ==========")

        print()

        pdr = self.enhanced["PDR"] - self.original["PDR"]

        delay = self.original["Delay"] - self.enhanced["Delay"]

        throughput = (

            self.enhanced["Throughput"]

            - self.original["Throughput"]

        )

        energy = (

            self.original["Energy"]

            - self.enhanced["Energy"]

        )

        print(f"PDR Improvement        : {pdr:.2f}%")

        print(f"Delay Reduction        : {delay:.2f} ms")

        print(f"Throughput Increase    : {throughput:.2f} bps")

        print(f"Energy Saving          : {energy:.2f}")