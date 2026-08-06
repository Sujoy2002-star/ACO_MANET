from results_logger import ResultsLogger

logger = ResultsLogger()

logger.append(

    run=1,

    pdr=94,

    delay=12.5,

    throughput=51336.53,

    energy=0.38

)

logger.append(

    run=2,

    pdr=95,

    delay=11.8,

    throughput=52241.20,

    energy=0.36

)

logger.print_file()