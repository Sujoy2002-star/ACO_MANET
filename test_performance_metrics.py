from performance_metrics import PerformanceMetrics

metrics = PerformanceMetrics()

for i in range(100):

    metrics.packet_sent()

for i in range(94):

    metrics.packet_received(

        delay=12.5,

        energy=0.38

    )

metrics.print_report(

    simulation_time=15
)