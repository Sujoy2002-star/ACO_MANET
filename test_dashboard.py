from dashboard import Dashboard

dashboard = Dashboard()

dashboard.update(

    pdr=95,

    delay=11.8,

    throughput=52241,

    energy=0.36

)

dashboard.print_dashboard()

dashboard.health_status()