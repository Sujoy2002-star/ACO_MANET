"""
test_mobility.py
"""

from network import Network
from mobility import MobilityModel

network = Network()

mobility = MobilityModel(network)

mobility.simulate(5)