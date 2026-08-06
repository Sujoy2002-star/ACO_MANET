from comparison import Comparison

compare = Comparison()

compare.set_original(

    pdr=89,

    delay=18.4,

    throughput=45210,

    energy=0.52

)

compare.set_enhanced(

    pdr=95,

    delay=11.8,

    throughput=52241,

    energy=0.36

)

compare.print_table()

compare.improvement()