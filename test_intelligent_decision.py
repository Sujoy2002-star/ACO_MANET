from network import Network
from intelligent_decision import IntelligentDecisionEngine

network = Network()

engine = IntelligentDecisionEngine(network)

node = network.nodes[0]

result = engine.decide(

    node,

    avg_energy=35,

    congestion=80

)

engine.print_result(result)