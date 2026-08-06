from simulator import Simulator
from visualization import NetworkVisualizer


def main():

    print()
    print("========================================")
    print("      ARA MANET ROUTING PROJECT")
    print("========================================")

    simulator = Simulator()

    simulator.run()

    print()
    print("Opening Network Visualization...")

    visualizer = NetworkVisualizer(
        simulator.network
    )

    visualizer.draw()

    print()
    print("Simulation Completed Successfully.")


if __name__ == "__main__":

    main()


    