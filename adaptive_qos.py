from config import *

from mobility_prediction import MobilityPrediction

class AdaptiveQoS:

    # Weight Factors

    W_PHEROMONE = 0.35
    W_BANDWIDTH = 0.20
    W_ENERGY = 0.20
    W_STABILITY = 0.15
    W_DELAY = 0.10

    @classmethod
    class AdaptiveQoS:

        W_PHEROMONE = 0.35
        W_BANDWIDTH = 0.20
        W_ENERGY = 0.20
        W_STABILITY = 0.15
        W_DELAY = 0.10

    @classmethod
    def route_score(cls, edge):

        pheromone = edge.pheromone

        bandwidth = edge.bandwidth / 100.0

        delay = 1.0 - (edge.delay / 100.0)

        energy = edge.energy / 100.0

        stability = edge.stability / 100.0

        buffer = edge.buffer / 100.0

        mobility = edge.mobility_score

        score = (

    WEIGHT_BANDWIDTH * bandwidth

    +

    WEIGHT_DELAY * delay

    +

    WEIGHT_ENERGY * energy

    +

    WEIGHT_STABILITY * stability

    +

    WEIGHT_BUFFER * buffer

    +

    WEIGHT_MOBILITY * mobility

)
        return round(score, 4)