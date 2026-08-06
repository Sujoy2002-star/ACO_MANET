"""
dynamic_weight.py

ARA MANET Routing Version 2.0

Dynamic Weight Adaptation
"""


class DynamicWeight:

    def __init__(self):

        self.energy_weight = 0.25
        self.bandwidth_weight = 0.25
        self.delay_weight = 0.25
        self.stability_weight = 0.25

    # ====================================

    def update(
        self,
        avg_energy,
        congestion
    ):

        # -------------------------
        # Energy Priority
        # -------------------------

        if avg_energy < 40:

            self.energy_weight = 0.50

        else:

            self.energy_weight = 0.25

        # -------------------------
        # Congestion Priority
        # -------------------------

        if congestion > 70:

            self.delay_weight = 0.40

        else:

            self.delay_weight = 0.25

        # -------------------------

        remain = 1.0 - (

            self.energy_weight +

            self.delay_weight

        )

        self.bandwidth_weight = remain / 2

        self.stability_weight = remain / 2

    # ====================================

    def weights(self):

        return {

            "energy": self.energy_weight,

            "bandwidth": self.bandwidth_weight,

            "delay": self.delay_weight,

            "stability": self.stability_weight

        }

    # ====================================

    def print_weights(self):

        print()

        print("========== Dynamic Weights ==========")

        print(

            "Energy      :", round(self.energy_weight, 2)

        )

        print(

            "Bandwidth   :", round(self.bandwidth_weight, 2)

        )

        print(

            "Delay       :", round(self.delay_weight, 2)

        )

        print(

            "Stability   :", round(self.stability_weight, 2)

        )

        