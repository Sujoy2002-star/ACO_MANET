"""
results_logger.py

ARA MANET Routing Version 2.0

Simulation Results Logger
"""

import csv
import os


class ResultsLogger:

    def __init__(self, filename="simulation_results.csv"):

        self.filename = filename

        if not os.path.exists(self.filename):

            with open(self.filename, "w", newline="") as file:

                writer = csv.writer(file)

                writer.writerow([
                    "Run",
                    "PDR",
                    "Delay",
                    "Throughput",
                    "Energy"
                ])

    # ====================================

    def append(
        self,
        run,
        pdr,
        delay,
        throughput,
        energy
    ):

        with open(self.filename, "a", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                run,
                round(pdr, 2),
                round(delay, 2),
                round(throughput, 2),
                round(energy, 2)
            ])

    # ====================================

    def print_file(self):

        print()

        print("========== Simulation Results ==========")

        with open(self.filename, "r") as file:

            print(file.read())