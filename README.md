# ARA-MANET
## Ant Colony Optimization Based Routing Protocol for Mobile Ad Hoc Networks (MANET)

---

# Project Overview

This project is a research-oriented implementation of the **Ant Routing Algorithm (ARA)** for **Mobile Ad Hoc Networks (MANET)** using Python.

The implementation follows the original ARA research paper while maintaining a modular software architecture that can later be extended with advanced routing mechanisms.

Current Version:
> Version 1.0 (Working Implementation)

Future versions will include QoS-aware routing, adaptive pheromone control, mobility prediction, energy-aware routing, and other advanced features.

---

# Research Paper

**Ant Routing Algorithm (ARA) for Mobile Ad Hoc Networks**

Original Research:

Mesut Gunes,
Udo Sorges,
Imed Bouazizi

"ARA – The Ant-Colony Based Routing Algorithm for MANET"

Proceedings of the International Workshop on Ad Hoc Networking (IWAHN)

---

# Objectives

The objectives of this project are:

- Implement Ant Colony Optimization based routing
- Simulate Forward Ant (FANT)
- Simulate Backward Ant (BANT)
- Dynamic Route Discovery
- Route Maintenance
- Route Failure Handling
- Pheromone Update
- Pheromone Evaporation
- Modular Python Architecture
- Research-Oriented Implementation

---

# Features

✔ Modular Design

✔ Ant Colony Optimization

✔ Dynamic Route Discovery

✔ Route Maintenance

✔ Route Failure Recovery

✔ Pheromone Table Management

✔ Network Visualization

✔ Simulation Environment

✔ Research Based Architecture

---

# Project Structure

```
ARA_MANET/
│
├── config.py
├── node.py
├── edge.py
├── pheromone.py
├── ant.py
├── fant.py
├── bant.py
├── route_discovery.py
├── route_maintenance.py
├── route_failure.py
├── simulation.py
├── visualization.py
├── main.py
└── README.md
```

---

# Module Description

## config.py

Stores all configurable parameters.

Examples:

- Initial pheromone
- Evaporation rate
- Simulation settings

---

## node.py

Represents each MANET node.

Responsibilities:

- Node ID
- Neighbor Management
- Routing Table

---

## edge.py

Represents wireless communication links.

Contains:

- Distance
- Link Status
- Cost

---

## pheromone.py

Handles:

- Pheromone Initialization
- Pheromone Increase
- Evaporation

---

## ant.py

Base Ant Class

Contains:

- Ant ID
- Source
- Destination
- Path
- Hop Count

---

## fant.py

Forward Ant implementation.

Responsibilities:

- Route Discovery
- Neighbor Selection

---

## bant.py

Backward Ant implementation.

Responsibilities:

- Route Reinforcement
- Pheromone Deposit

---

## route_discovery.py

Discovers routes using FANT packets.

---

## route_maintenance.py

Maintains active routes.

---

## route_failure.py

Handles broken routes.

---

## visualization.py

Displays network topology and routing process.

---

## simulation.py

Controls simulation execution.

---

## main.py

Project entry point.

Runs the complete simulation.

---

# Algorithm Flow

```
Source Node
      │
      ▼
Generate FANT
      │
      ▼
Broadcast
      │
      ▼
Destination Reached
      │
      ▼
Generate BANT
      │
      ▼
Update Pheromone
      │
      ▼
Best Route Selected
      │
      ▼
Data Transmission
      │
      ▼
Route Maintenance
      │
      ▼
Route Failure Recovery
```

---

# QoS Parameters

Current Version supports:

- Hop Count
- Route Discovery
- Pheromone Value

Future Version will support:

- Delay
- Throughput
- Packet Delivery Ratio
- End-to-End Delay
- Jitter
- Energy Consumption
- Link Stability
- Mobility Prediction

---

# Installation

Clone the repository

```
git clone https://github.com/yourusername/ARA_MANET.git
```

Go to project folder

```
cd ARA_MANET
```

---

# Python Version

Python 3.10+

Recommended:

Python 3.11

---

# Required Libraries

Install dependencies

```
pip install matplotlib
pip install networkx
```

---

# Running the Project

Execute

```
python main.py
```

---

# Simulation Workflow

1. Initialize Network

2. Create Nodes

3. Initialize Pheromone

4. Generate FANT

5. Discover Route

6. Generate BANT

7. Update Pheromone

8. Select Best Route

9. Transfer Data

10. Maintain Route

11. Handle Route Failure

---

# Screenshots

Add screenshots here.

Example:

```
images/

network.png

simulation.png

routing.png
```

---

# Future Scope

The following research features will be added in Version 2.0:

- Adaptive Pheromone Control
- Energy Aware Routing
- Mobility Prediction
- QoS Based Route Selection
- Multi Path Routing
- Congestion Awareness
- Hybrid ACO Routing
- Load Balancing
- Link Stability Estimation
- Research Paper Level Performance Evaluation

---

# References

1.

Mesut Gunes,
Udo Sorges,
Imed Bouazizi

ARA: The Ant Colony Based Routing Algorithm for MANET

2.

Marco Dorigo

Ant Colony Optimization

MIT Press

3.

RFC 2501

Mobile Ad Hoc Networking (MANET)

4.

Python Documentation

https://docs.python.org

---

# Author

Sujoy Pal

B.Tech in Computer Science & Engineering

Ramkrishna Mahato Government Engineering College

MAKAUT, West Bengal

---

# License

This project is developed for educational and research purposes.
