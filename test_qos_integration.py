from network import Network
from qos_monitor import QoSMonitor

network = Network()

monitor = QoSMonitor(network)

stats = monitor.monitor()

print()
print("Returned Statistics")
print(stats)