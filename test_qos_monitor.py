"""
test_qos_monitor.py
"""

from network import Network
from qos_monitor import QoSMonitor

network = Network()

monitor = QoSMonitor(network)

monitor.monitor()