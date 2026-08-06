from dynamic_weight import DynamicWeight

weight = DynamicWeight()

print("Initial")

weight.print_weights()

weight.update(

    avg_energy=30,

    congestion=85

)

print()

print("After Update")

weight.print_weights()