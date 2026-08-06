import csv
import os
import matplotlib.pyplot as plt


class GraphGenerator:

    def __init__(self,
                 filename="simulation_results.csv",
                 output_dir="docs/images"):

        self.filename = filename
        self.output_dir = output_dir

        os.makedirs(self.output_dir, exist_ok=True)

    def load(self):

        runs = []
        pdr = []
        delay = []
        throughput = []
        energy = []

        with open(self.filename, "r", newline="") as file:

            reader = csv.DictReader(file)

            for row in reader:
                runs.append(int(row["Run"]))
                pdr.append(float(row["PDR"]))
                delay.append(float(row["Delay"]))
                throughput.append(float(row["Throughput"]))
                energy.append(float(row["Energy"]))

        return runs, pdr, delay, throughput, energy

    def plot_pdr(self):

        runs, pdr, _, _, _ = self.load()

        plt.figure(figsize=(7,5))
        plt.plot(runs, pdr, marker="o", linewidth=2)
        plt.title("Packet Delivery Ratio")
        plt.xlabel("Simulation Run")
        plt.ylabel("PDR (%)")
        plt.grid(True)
        plt.tight_layout()

        plt.savefig(
            os.path.join(self.output_dir, "pdr_graph.png"),
            dpi=300,
            bbox_inches="tight"
        )

        plt.close()

    def plot_delay(self):

        runs, _, delay, _, _ = self.load()

        plt.figure(figsize=(7,5))
        plt.plot(runs, delay, marker="o", linewidth=2)
        plt.title("Average Delay")
        plt.xlabel("Simulation Run")
        plt.ylabel("Delay (ms)")
        plt.grid(True)
        plt.tight_layout()

        plt.savefig(
            os.path.join(self.output_dir, "delay_graph.png"),
            dpi=300,
            bbox_inches="tight"
        )

        plt.close()

    def plot_throughput(self):

        runs, _, _, throughput, _ = self.load()

        plt.figure(figsize=(7,5))
        plt.plot(runs, throughput, marker="o", linewidth=2)
        plt.title("Throughput")
        plt.xlabel("Simulation Run")
        plt.ylabel("bps")
        plt.grid(True)
        plt.tight_layout()

        plt.savefig(
            os.path.join(self.output_dir, "throughput_graph.png"),
            dpi=300,
            bbox_inches="tight"
        )

        plt.close()

    def plot_energy(self):

        runs, _, _, _, energy = self.load()

        plt.figure(figsize=(7,5))
        plt.plot(runs, energy, marker="o", linewidth=2)
        plt.title("Average Energy")
        plt.xlabel("Simulation Run")
        plt.ylabel("Energy")
        plt.grid(True)
        plt.tight_layout()

        plt.savefig(
            os.path.join(self.output_dir, "energy_graph.png"),
            dpi=300,
            bbox_inches="tight"
        )

        plt.close()

    def plot_all(self):

        self.plot_pdr()
        self.plot_delay()
        self.plot_throughput()
        self.plot_energy()

        print("\nGraphs saved successfully.")
        print("Location :", self.output_dir)


if __name__ == "__main__":

    graph = GraphGenerator()
    graph.plot_all()