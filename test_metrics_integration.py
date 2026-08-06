from performance_metrics import PerformanceMetrics

metrics = PerformanceMetrics()

for i in range(100):
    metrics.packet_sent()

for i in range(96):
    metrics.packet_received(
        delay=10,
        energy=0.32
    )

metrics.print_report(15)

print()
print(metrics.summary(15))