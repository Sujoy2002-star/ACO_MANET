from network import Network
from energy_model import EnergyModel

network = Network()

energy = EnergyModel(network)

energy.print_status()

print()

node = network.nodes[0]

energy.consume(node, 15)

print("After Transmission")

energy.print_status()