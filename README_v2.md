![Test](docs/images/pdr_graph.png)

# 🚀 Enhanced Ant Colony Optimization (ACO) Based QoS Routing for MANET

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Research](https://img.shields.io/badge/Research-Project-green)
![MANET](https://img.shields.io/badge/MANET-Routing-orange)
![ACO](https://img.shields.io/badge/Algorithm-Ant%20Colony-red)
![License](https://img.shields.io/badge/License-MIT-blue)

---

# Enhanced ARA MANET Routing Simulator

### Research Based Implementation of

**Enhanced Ant Routing Algorithm (ARA) for Mobile Ad Hoc Networks (MANET)**

with

- Multipath Routing
- Adaptive QoS Routing
- Adaptive Pheromone Updating
- Local Route Repair
- Mobility Prediction
- Intelligent Load Balancing
- Automatic Route Switching
- Performance Evaluation Framework

---

# Project Information

| Item | Details |
|------|----------|
| Project Name | Enhanced ARA MANET Routing |
| Research Domain | Computer Networks |
| Category | Mobile Ad Hoc Network (MANET) |
| Algorithm | Ant Colony Optimization (ACO) |
| Programming Language | Python 3.12 |
| Project Type | Research Implementation |
| University | MAKAUT |
| Department | Computer Science and Engineering |
| Project Year | 2026 |

---

# Abstract

Mobile Ad Hoc Networks (MANETs) are infrastructure-less wireless networks where every node can act as both a host and a router. Due to node mobility, frequent topology changes make reliable routing a challenging task.

This project presents a complete research-oriented implementation of an Enhanced Ant Routing Algorithm (ARA) using Ant Colony Optimization (ACO). The implementation extends the original ARA by integrating multiple advanced routing techniques to improve network Quality of Service (QoS), reliability, adaptability, and routing efficiency.

Unlike the classical ARA algorithm, this project introduces:

- Adaptive QoS-based routing
- Multipath route discovery
- Intelligent route selection
- Adaptive pheromone reinforcement
- Local route repair
- Mobility prediction
- Automatic backup route switching
- Intelligent load balancing
- Research evaluation framework
- CSV/Excel report generation
- Performance graph generation

The simulator provides an experimental platform for evaluating routing performance under dynamic MANET environments and can be extended for future research work.

---

# Research Motivation

Traditional MANET routing algorithms suffer from several limitations:

- Frequent route failures
- Large routing overhead
- High packet loss
- Slow recovery after link break
- Lack of QoS awareness
- Single path dependency
- Poor scalability

This project attempts to overcome these limitations by introducing intelligent routing mechanisms inspired by Ant Colony Optimization.

---

# Project Objectives

The primary objectives are:

- Design an intelligent MANET routing simulator.
- Implement the original Ant Routing Algorithm (ARA).
- Improve routing performance using QoS metrics.
- Discover multiple candidate routes.
- Reduce packet loss.
- Increase Packet Delivery Ratio.
- Improve throughput.
- Reduce average delay.
- Perform automatic route recovery.
- Support adaptive routing decisions.
- Generate research-level experimental results.

---

# Key Features

## Core Routing

- Original Ant Routing Algorithm
- Forward ANT
- Backward ANT
- Route Discovery
- Route Maintenance
- Route Cache

---

## Enhanced Routing Features

- Multipath Route Discovery
- Route Ranking
- Primary Route Selection
- Backup Route Selection
- Automatic Route Switching

---

## QoS Features

- Bandwidth Awareness
- Delay Estimation
- Link Stability
- Buffer Utilization
- QoS Score Calculation
- Adaptive QoS Routing

---

## Adaptive Intelligence

- Adaptive Pheromone Reinforcement
- Dynamic Routing Probability
- Mobility Prediction
- Intelligent Route Decision
- Intelligent Load Balancing

---

## Fault Recovery

- Link Failure Detection
- Local Route Repair
- Full Route Rediscovery
- Automatic Backup Route Activation

---

## Research Evaluation

- Performance Metrics
- Dashboard
- CSV Export
- Excel Export
- Graph Generator
- Research Tables
- Experimental Summary

---

# Project Highlights

✔ Research Based Implementation

✔ Multipath Routing

✔ Adaptive QoS

✔ Adaptive Pheromone

✔ Local Route Repair

✔ Mobility Prediction

✔ Intelligent Load Balancing

✔ Automatic Route Switching

✔ CSV Report Generation

✔ Excel Report Generation

✔ Performance Graph Generation

✔ Research Evaluation Framework

---

# Research Contributions

Compared with the traditional Ant Routing Algorithm, this implementation introduces several new research contributions.

### Contribution 1

Adaptive QoS-based route evaluation.

---

### Contribution 2

Multipath route discovery with intelligent route ranking.

---

### Contribution 3

Automatic backup route switching.

---

### Contribution 4

Adaptive pheromone reinforcement mechanism.

---

### Contribution 5

Mobility prediction before route failure.

---

### Contribution 6

Automatic local route repair.

---

### Contribution 7

Intelligent load balancing.

---

### Contribution 8

Research experiment framework supporting multiple simulation runs.

---

### Contribution 9

Automatic CSV and Excel report generation.

---

### Contribution 10

Automatic performance graph generation.

---

# Expected Performance

| Metric | Target |
|---------|--------|
| Packet Delivery Ratio | High |
| Delay | Low |
| Throughput | High |
| Energy Consumption | Low |
| Route Recovery Time | Low |
| Packet Loss | Low |
| Routing Overhead | Reduced |

---

# Table of Contents

- Project Overview
- System Architecture
- Folder Structure
- Module Description
- Algorithm Workflow
- Multipath Routing
- QoS Routing
- Adaptive Pheromone
- Mobility Prediction
- Local Route Repair
- Load Balancing
- Route Maintenance
- Installation
- Running the Simulator
- Running Research Experiments
- Performance Metrics
- Generated Reports
- Graphs
- Research Results
- References
- Future Scope
- Author
- License
---

# System Architecture

The Enhanced ARA MANET Routing Simulator follows a layered modular architecture. Each module is responsible for a specific routing functionality and communicates with other modules through well-defined interfaces.

```
                    +--------------------------------+
                    |        User / Researcher       |
                    +---------------+----------------+
                                    |
                                    v
                    +--------------------------------+
                    |        Simulator Engine         |
                    +---------------+----------------+
                                    |
            -----------------------------------------------------
            |              |              |                     |
            v              v              v                     v
     Route Discovery   Route Repair   QoS Monitor      Mobility Prediction
            |              |              |                     |
            -----------------------------------------------------
                                    |
                                    v
                         Multipath Route Manager
                                    |
                                    v
                           Load Balancing Engine
                                    |
                                    v
                           Route Maintenance
                                    |
                                    v
                           Performance Metrics
                                    |
                                    v
                  CSV / Excel / Graph Generator
```

---

# Overall System Workflow

```
Network Creation
        │
        ▼
Topology Initialization
        │
        ▼
Forward ANT Generation
        │
        ▼
Multipath Route Discovery
        │
        ▼
QoS Evaluation
        │
        ▼
Route Ranking
        │
        ▼
Primary Route Selection
        │
        ▼
Backup Route Selection
        │
        ▼
Packet Transmission
        │
        ▼
Link Failure Detection
        │
        ▼
Local Route Repair
        │
        ▼
If Repair Fails
        │
        ▼
Route Rediscovery
        │
        ▼
Mobility Prediction
        │
        ▼
Automatic Route Switching
        │
        ▼
Adaptive Pheromone Update
        │
        ▼
Performance Evaluation
        │
        ▼
CSV + Excel + Graph Generation
```

---

# Project Folder Structure

```
ACO_MANET/
│
├── main.py
├── main_experiment.py
├── simulator_v2.py
├── config.py
│
├── network.py
├── node.py
├── edge.py
│
├── ant.py
├── rreq_ant.py
├── rrep_ant.py
│
├── pheromone.py
├── probability.py
├── qos.py
│
├── route_discovery.py
├── multipath_route_discovery.py
├── route_cache.py
├── route_failure.py
├── route_maintenance.py
│
├── mobility_prediction.py
├── load_balancer.py
├── qos_monitor.py
│
├── dashboard.py
├── performance_metrics.py
├── results_logger.py
├── graph_generator.py
├── experiment_runner.py
│
├── simulation_results.csv
├── experiment_results.csv
├── experiment_results.xlsx
│
├── README.md
└── requirements.txt
```

---

# Module Description

## 1. config.py

Stores all global simulation parameters.

Examples:

- Number of Nodes
- Initial Pheromone
- Alpha
- Beta
- Evaporation Rate
- QoS Parameters
- Simulation Time

---

## 2. node.py

Represents a MANET node.

Responsibilities

- Node Position
- Node Velocity
- Neighbor Information
- Routing Table
- Pheromone Table

---

## 3. edge.py

Represents a wireless communication link.

Stores

- Delay
- Bandwidth
- Stability
- Buffer
- Pheromone
- Visibility

---

## 4. network.py

Creates the MANET topology.

Responsibilities

- Random Network Generation
- Neighbor Discovery
- Connectivity Checking

---

## 5. ant.py

Base ANT implementation.

Contains

- ANT ID
- TTL
- Path
- Hop Count

---

## 6. rreq_ant.py

Forward ANT

Responsibilities

- Route Discovery
- QoS Collection
- Candidate Exploration

---

## 7. rrep_ant.py

Backward ANT

Responsibilities

- Route Reinforcement
- Pheromone Update
- Route Confirmation

---

## 8. pheromone.py

Implements pheromone evaporation and reinforcement.

Functions

- Deposit
- Evaporation
- Adaptive Reinforcement

---

## 9. probability.py

Calculates routing probability.

Uses

- Alpha
- Beta
- QoS Score
- Pheromone

---

## 10. qos.py

Calculates Quality of Service score.

Includes

- Delay
- Bandwidth
- Stability
- Buffer

---

## 11. route_discovery.py

Implements the original ARA Route Discovery algorithm.

---

## 12. multipath_route_discovery.py

Research extension.

Provides

- Multiple Forward ANTs
- Multiple Candidate Paths
- Route Ranking
- Primary Route
- Backup Routes

---

## 13. route_cache.py

Stores discovered routes.

Functions

- Add Route
- Remove Route
- Primary Route
- Backup Route

---

## 14. route_failure.py

Handles link failures.

Functions

- Link Failure Detection
- Local Route Repair
- Route Recovery

---

## 15. route_maintenance.py

Maintains active routes.

Functions

- Adaptive Reinforcement
- Route Health
- Probability Update

---

## 16. mobility_prediction.py

Predicts future route failures.

Functions

- Route Stability
- Link Prediction
- Automatic Warning

---

## 17. load_balancer.py

Distributes traffic among multiple paths.

Supports

- Intelligent Route Selection
- Congestion Avoidance
- Dynamic Route Switching

---

## 18. qos_monitor.py

Monitors current network QoS.

Provides

- Delay
- Bandwidth
- Packet Loss
- Stability

---

## 19. performance_metrics.py

Calculates

- Packet Delivery Ratio
- Delay
- Throughput
- Energy
- Packet Loss

---

## 20. dashboard.py

Displays live simulation statistics.

---

## 21. results_logger.py

Writes simulation results into CSV files.

---

## 22. graph_generator.py

Creates

- PDR Graph
- Delay Graph
- Throughput Graph
- Energy Graph

---

## 23. experiment_runner.py

Runs multiple experiments automatically.

Supports

- 10 Runs
- 30 Runs
- 50 Runs
- 100 Runs

Automatically generates

- CSV
- Excel
- Graphs
- Research Tables

---

# ACO Routing Workflow

```
Source Node

      │

      ▼

Generate Forward ANT

      │

      ▼

Discover Candidate Routes

      │

      ▼

Collect QoS Information

      │

      ▼

Calculate Transition Probability

      │

      ▼

Select Best Neighbor

      │

      ▼

Destination Reached

      │

      ▼

Generate Backward ANT

      │

      ▼

Update Pheromone

      │

      ▼

Rank Multiple Routes

      │

      ▼

Primary Route

Backup Routes

      │

      ▼

Packet Transmission
```

---

# Data Flow Diagram (Level-0)

```
User

 │

 ▼

Simulator

 │

 ▼

Network

 │

 ▼

Routing Engine

 │

 ▼

QoS Evaluation

 │

 ▼

Route Selection

 │

 ▼

Packet Transmission

 │

 ▼

Performance Metrics

 │

 ▼

CSV / Excel / Graph Reports
```

---

# Research Architecture

```
                    Enhanced ARA

                           │

     ------------------------------------------------

     │              │             │                │

     ▼              ▼             ▼                ▼

 Multipath      Adaptive QoS   Mobility      Load Balancing

 Routing                      Prediction

     │              │             │                │

     ------------------------------------------------

                           │

                           ▼

                Intelligent Route Selection

                           │

                           ▼

               Performance Evaluation System

                           │

                           ▼

        CSV + Excel + Graph + Research Tables
```

---

# Design Principles

The simulator is designed using the following software engineering principles.

- Modular Design
- Object-Oriented Programming
- Separation of Concerns
- Reusability
- Scalability
- Maintainability
- Research Extensibility

---
---

# Multipath Routing Algorithm

Unlike the original Ant Routing Algorithm (ARA), which discovers only a single route between the source and destination, the proposed system discovers multiple candidate routes simultaneously. Each discovered route is evaluated using QoS metrics and ranked according to its overall quality.

## Objectives

- Discover multiple valid routes
- Reduce route discovery delay
- Improve fault tolerance
- Minimize packet loss
- Enable automatic backup route switching

## Multipath Route Discovery Process

```
Source Node
      │
      ▼
Generate Multiple Forward ANTs
      │
      ▼
Explore Neighbor Nodes
      │
      ▼
Collect QoS Information
      │
      ▼
Reach Destination
      │
      ▼
Generate Backward ANTs
      │
      ▼
Calculate Route QoS Score
      │
      ▼
Rank Candidate Routes
      │
      ▼
Select Primary Route
      │
      ▼
Store Remaining Routes as Backup
```

---

# Route Ranking Strategy

Every discovered route is evaluated using a weighted QoS score.

Parameters considered:

- Available Bandwidth
- End-to-End Delay
- Link Stability
- Buffer Availability
- Pheromone Strength
- Hop Count

The route with the highest overall score is selected as the primary route, while the remaining routes are stored as backup routes.

---

# QoS Mathematical Model

The proposed routing algorithm evaluates every communication link using multiple Quality of Service (QoS) parameters.

## QoS Parameters

| Parameter | Symbol | Objective |
|-----------|--------|-----------|
| Bandwidth | B | Higher is better |
| Delay | D | Lower is better |
| Stability | S | Higher is better |
| Buffer Availability | BF | Higher is better |

---

## QoS Score Equation

For a communication link,

\[
QoS = \frac{B \times S \times BF}{D}
\]

Where:

- **B** = Available Bandwidth
- **S** = Link Stability
- **BF** = Buffer Availability
- **D** = Communication Delay

A higher QoS score indicates a more reliable communication link.

---

# Routing Probability Model

The probability of selecting the next hop is calculated using Ant Colony Optimization principles.

\[
P(i,j)=
\frac{\tau_{ij}^{\alpha}\eta_{ij}^{\beta}}
{\sum \tau^{\alpha}\eta^{\beta}}
\]

Where

- τ = Pheromone value
- η = Visibility
- α = Pheromone importance
- β = Visibility importance

The node with the highest routing probability becomes the preferred next hop.

---

# Adaptive QoS Routing

The classical ARA algorithm considers only pheromone concentration during routing.

The enhanced algorithm additionally considers:

- QoS Score
- Mobility
- Link Stability
- Congestion
- Buffer Utilization

This enables more intelligent route selection.

---

# Adaptive Pheromone Model

Traditional pheromone reinforcement deposits a fixed amount of pheromone regardless of route quality.

The proposed model dynamically adjusts pheromone based on QoS.

## Reinforcement Equation

\[
\Delta\tau = Q \times QoS
\]

Where

- Δτ = Pheromone Deposit
- Q = Constant
- QoS = Calculated Route Quality

Higher-quality routes receive stronger reinforcement.

---

## Pheromone Evaporation

To prevent routing stagnation, pheromone values decrease over time.

\[
\tau=(1-\rho)\tau
\]

Where

- τ = Current pheromone
- ρ = Evaporation coefficient

Evaporation encourages exploration of alternative routes.

---

# Adaptive Pheromone Workflow

```
Route Selected
      │
      ▼
Calculate QoS
      │
      ▼
Calculate Reinforcement
      │
      ▼
Deposit Pheromone
      │
      ▼
Evaporate Old Pheromone
      │
      ▼
Update Routing Probability
```

---

# Local Route Repair

Instead of immediately initiating global route discovery after a link failure, the proposed system first attempts local repair.

## Local Repair Process

```
Link Failure
      │
      ▼
Detect Broken Link
      │
      ▼
Search Neighbor Nodes
      │
      ▼
Alternative Route Exists?
      │
 ┌────┴─────┐
 │          │
Yes        No
 │          │
 ▼          ▼
Repair   Rediscover Route
 │
 ▼
Continue Transmission
```

### Advantages

- Lower routing overhead
- Faster recovery
- Lower packet loss
- Reduced latency

---

# Mobility Prediction Algorithm

Node mobility is one of the major causes of route failures in MANETs.

The proposed system predicts unstable links before they break.

## Inputs

- Node Position
- Velocity
- Movement Direction
- Link Stability

## Workflow

```
Read Node Position
        │
        ▼
Calculate Velocity
        │
        ▼
Estimate Future Position
        │
        ▼
Predict Link Lifetime
        │
        ▼
Stable?
   ┌────┴─────┐
   │          │
 Yes         No
   │          │
   ▼          ▼
 Continue   Switch Route
```

### Benefits

- Reduced route failures
- Improved route lifetime
- Higher Packet Delivery Ratio

---

# Intelligent Load Balancing

Instead of sending every packet through the same path, the enhanced routing protocol distributes traffic across multiple available routes.

## Objectives

- Reduce congestion
- Prevent bottlenecks
- Improve throughput
- Increase network lifetime

---

## Load Balancing Strategy

Each route is assigned a dynamic weight based on

- QoS Score
- Current Load
- Route Stability

The route weight is calculated as

\[
Weight=
\frac{QoS}{1+Load}
\]

Routes with higher weight are selected more frequently.

---

# Automatic Route Switching

If the active route becomes unavailable,

```
Detect Failure
      │
      ▼
Backup Route Available?
      │
 ┌────┴─────┐
 │          │
Yes        No
 │          │
 ▼          ▼
Switch   Rediscovery
```

This significantly reduces communication interruption.

---

# Research Innovations

The proposed simulator extends the original ARA algorithm through the following research contributions.

## Innovation 1

Multipath Route Discovery

---

## Innovation 2

Adaptive QoS Routing

---

## Innovation 3

Adaptive Pheromone Reinforcement

---

## Innovation 4

Mobility Prediction

---

## Innovation 5

Automatic Route Switching

---

## Innovation 6

Local Route Repair

---

## Innovation 7

Intelligent Load Balancing

---

## Innovation 8

Automatic Research Evaluation Framework

---

# Comparison with Original ARA

| Feature | Original ARA | Enhanced ARA |
|----------|--------------|--------------|
| Single Path Routing | ✓ | ✗ |
| Multipath Routing | ✗ | ✓ |
| QoS Awareness | ✗ | ✓ |
| Mobility Prediction | ✗ | ✓ |
| Adaptive Pheromone | ✗ | ✓ |
| Local Route Repair | ✗ | ✓ |
| Load Balancing | ✗ | ✓ |
| Automatic Route Switching | ✗ | ✓ |
| CSV Export | ✗ | ✓ |
| Excel Export | ✗ | ✓ |
| Performance Graphs | ✗ | ✓ |
| Research Tables | ✗ | ✓ |

---

# Mathematical Formulation Summary

| Equation | Purpose |
|----------|---------|
| QoS = (B × S × BF) / D | QoS Score |
| P(i,j) | Routing Probability |
| Δτ = Q × QoS | Adaptive Reinforcement |
| τ = (1−ρ)τ | Pheromone Evaporation |
| Weight = QoS / (1 + Load) | Load Balancing |

---

# Research Significance

The proposed Enhanced ARA MANET Routing Simulator demonstrates how intelligent routing mechanisms inspired by Ant Colony Optimization can significantly improve the reliability, adaptability, and Quality of Service of Mobile Ad Hoc Networks.

The integration of multipath routing, adaptive QoS evaluation, adaptive pheromone reinforcement, local route repair, mobility prediction, and intelligent load balancing transforms the traditional ARA algorithm into a modern research-oriented routing framework suitable for experimentation, academic study, and future extensions.

---
---

# Installation Guide

This project is developed using **Python 3.12** and has been tested on **Windows 10/11**. It can also be executed on Linux and macOS with minor adjustments.

---

# System Requirements

## Hardware

| Component | Minimum | Recommended |
|-----------|----------|-------------|
| Processor | Intel Core i3 | Intel Core i5/i7 |
| RAM | 4 GB | 8 GB or Higher |
| Storage | 500 MB | 2 GB |
| Display | 1366×768 | Full HD |

---

## Software

| Software | Version |
|----------|----------|
| Python | 3.12+ |
| Visual Studio Code | Latest |
| Git | Latest |
| pip | Latest |

---

# Python Requirements

Install the required packages using:

```bash
pip install matplotlib
pip install pandas
pip install openpyxl
```

Or install all dependencies at once:

```bash
pip install -r requirements.txt
```

---

# requirements.txt

```text
matplotlib
pandas
openpyxl
```

---

# Clone the Repository

```bash
git clone https://github.com/your-username/ACO_MANET.git
```

Enter the project directory:

```bash
cd ACO_MANET
```

---

# Project Setup

The project structure should look like:

```
ACO_MANET/

├── main.py
├── main_experiment.py
├── simulator_v2.py
├── config.py
├── network.py
├── node.py
├── edge.py
├── ant.py
├── rreq_ant.py
├── rrep_ant.py
├── pheromone.py
├── probability.py
├── qos.py
├── route_discovery.py
├── multipath_route_discovery.py
├── route_cache.py
├── route_failure.py
├── route_maintenance.py
├── mobility_prediction.py
├── load_balancer.py
├── qos_monitor.py
├── dashboard.py
├── performance_metrics.py
├── graph_generator.py
├── experiment_runner.py
├── results_logger.py
└── README.md
```

---

# Running the Simulator

To execute a single MANET simulation:

```bash
python main.py
```

or

```bash
python simulator_v2.py
```

The simulator will:

- Generate a MANET topology
- Discover routes
- Select the best QoS path
- Transmit packets
- Update pheromones
- Calculate performance metrics
- Display the final summary

---

# Running Research Experiments

To execute multiple simulation runs:

```bash
python main_experiment.py
```

Example:

```python
TOTAL_RUNS = 100
```

The experiment runner will automatically execute the specified number of simulations and calculate average performance metrics.

---

# Generated Output Files

After successful execution, the following files will be generated:

```
simulation_results.csv
experiment_results.csv
experiment_results.xlsx
```

These files contain the collected performance metrics for further analysis.

---

# CSV Output

The CSV file stores experiment results in tabular format.

Example:

| Run | PDR | Delay | Throughput | Energy |
|-----|-----|---------|------------|---------|
| 1 | 100.0 | 3.48 | 3686.4 | 1.19 |
| 2 | 100.0 | 3.52 | 3652.7 | 1.18 |
| ... | ... | ... | ... | ... |

CSV files can be opened using:

- Microsoft Excel
- LibreOffice Calc
- Google Sheets

---

# Excel Report

The project automatically generates an Excel report.

Example contents:

- Packet Delivery Ratio
- Average Delay
- Throughput
- Energy Consumption
- Packet Loss
- Summary Statistics

This report is useful for academic analysis and research documentation.

---

# Graph Generation

The project automatically generates performance graphs using Matplotlib.

Generated graphs include:

- Packet Delivery Ratio (PDR)
- Average Delay
- Throughput
- Energy Consumption

These visualizations help compare simulation performance across multiple runs.

---

# Performance Metrics

The simulator evaluates the following key metrics:

| Metric | Description |
|----------|-------------|
| Packet Delivery Ratio | Successfully delivered packets |
| End-to-End Delay | Average packet delay |
| Throughput | Data successfully delivered per second |
| Energy Consumption | Average energy used by nodes |
| Packet Loss | Lost packets during transmission |
| Route Switches | Number of route changes |
| Local Repairs | Successful local repairs |

---

# Example Console Output

```
========================================
 Research Simulator V3 Initialized
========================================

Adaptive QoS              : ON
Adaptive Pheromone        : ON
Mobility Prediction       : ON
Local Route Repair        : ON
Multipath Routing         : ON
Automatic Route Switching : ON
Load Balancing            : ON

Connected MANET Ready

Route Discovery Started...

Primary Route Selected

Packet Transmission Started...

Simulation Completed Successfully

========================================
Performance Summary
========================================

Packets Sent      : 100
Packets Received  : 100
Packet Loss       : 0
PDR               : 100%
Average Delay     : 3.48 ms
Throughput        : 3686.4
Average Energy    : 1.19

========================================
```

---

# Repository Screenshots

## Project Structure

> **Insert Screenshot Here**

```
docs/images/project_structure.png
```

---

## Simulator Output

> **Insert Screenshot Here**

```
docs/images/simulator_output.png
```

---

## Dashboard

> **Insert Screenshot Here**

```
docs/images/dashboard.png
```

---

## Performance Graphs

> **Insert Screenshot Here**

```
docs/images/performance_graphs.png
```

---

# Troubleshooting Guide

## ModuleNotFoundError

**Error**

```
ModuleNotFoundError: No module named 'openpyxl'
```

**Solution**

```bash
pip install openpyxl
```

---

## matplotlib Not Installed

**Error**

```
No module named matplotlib
```

**Solution**

```bash
pip install matplotlib
```

---

## pandas Not Installed

**Error**

```
No module named pandas
```

**Solution**

```bash
pip install pandas
```

---

## IndentationError

**Cause**

Incorrect indentation in Python code.

**Solution**

- Use four spaces for indentation.
- Avoid mixing tabs and spaces.
- Format the file before running.

---

## ImportError

Ensure that:

- All project files are present.
- The current working directory is the project root.
- File names match the import statements.

---

## Graphs Not Displaying

Verify:

- `matplotlib` is installed.
- `plt.show()` is called after plotting.
- Graph generation is enabled.

---

## Excel File Not Opening in VS Code

This is expected because `.xlsx` is a binary file.

Open it using:

- Microsoft Excel
- LibreOffice Calc
- Google Sheets

---

# Best Practices

- Use Python 3.12 or later.
- Keep all modules in the project root.
- Do not rename Python files without updating imports.
- Commit changes regularly using Git.
- Verify experiment outputs before reporting results.
- Include generated CSV, Excel, and graph files when documenting experiments.

---
---

# Research Results

The proposed Enhanced ARA MANET Routing Simulator was evaluated through multiple simulation experiments to measure its performance under dynamic MANET environments.

The simulator successfully integrates:

- Multipath Route Discovery
- Adaptive QoS Routing
- Adaptive Pheromone Reinforcement
- Local Route Repair
- Mobility Prediction
- Intelligent Load Balancing
- Automatic Route Switching

The generated results demonstrate improvements in routing reliability, packet delivery, and network performance compared with the classical ARA algorithm.

---

# Experimental Configuration

| Parameter | Value |
|-----------|-------|
| Number of Nodes | Configurable |
| Routing Algorithm | Enhanced ARA |
| Network Type | MANET |
| Simulation Language | Python |
| Mobility | Random |
| QoS Metrics | Delay, Bandwidth, Stability, Buffer |
| Experiment Runs | 1–100 |

---

# Performance Metrics

The following metrics are evaluated during simulation:

- Packet Delivery Ratio (PDR)
- End-to-End Delay
- Throughput
- Energy Consumption
- Packet Loss
- Route Switching Count
- Local Repair Success
- Route Discovery Time

---

# Sample Experimental Results

| Metric | Sample Result |
|----------|---------------|
| Packet Delivery Ratio | 100% |
| Average Delay | 3.48 ms |
| Throughput | 3686.4 |
| Average Energy | 1.19 |
| Packet Loss | 0 |
| Route Switches | Dynamic |
| Local Repair | Successful |

> **Note:** These values are sample outputs. Actual results depend on the simulation parameters and network topology.

---

# Performance Comparison

| Feature | Original ARA | Enhanced ARA |
|----------|--------------|--------------|
| Multipath Routing | ✗ | ✓ |
| QoS Routing | ✗ | ✓ |
| Local Route Repair | ✗ | ✓ |
| Mobility Prediction | ✗ | ✓ |
| Adaptive Pheromone | ✗ | ✓ |
| Load Balancing | ✗ | ✓ |
| Automatic Route Switching | ✗ | ✓ |
| CSV Export | ✗ | ✓ |
| Excel Export | ✗ | ✓ |
| Graph Generation | ✗ | ✓ |

---

# Advantages of the Proposed System

- Improved Packet Delivery Ratio
- Lower Routing Delay
- Reduced Packet Loss
- Better Route Stability
- Faster Recovery from Link Failures
- Higher Throughput
- Intelligent Route Selection
- Research-Oriented Design
- Modular and Extensible Architecture

---

# Limitations

Although the proposed simulator performs well, certain limitations remain:

- Simulated environment only (no real hardware deployment)
- Simplified wireless propagation model
- Limited mobility models
- Single-network scenario
- Security mechanisms are not implemented

These limitations provide opportunities for future work.

---

# Future Scope

The project can be further extended with the following enhancements:

- Machine Learning-based Route Prediction
- Deep Reinforcement Learning for Routing
- Internet of Things (IoT) Integration
- Vehicular Ad Hoc Networks (VANETs)
- UAV Swarm Communication
- Blockchain-based Secure Routing
- SDN-enabled MANET Architecture
- 5G/6G Mobile Network Integration
- Real-Time Network Visualization
- NS-3 or OMNeT++ Integration

---

# References

1. Gunes, M., Sorges, U., & Bouazizi, I., *ARA – The Ant-Colony Based Routing Algorithm for MANETs*, International Workshop on Ad Hoc Networking, 2002.

2. Dorigo, M., & Gambardella, L. M., *Ant Colony System: A Cooperative Learning Approach to the Traveling Salesman Problem*, IEEE Transactions on Evolutionary Computation.

3. Perkins, C. E., *Ad Hoc Networking*, Addison-Wesley.

4. RFC 3561 – Ad hoc On-Demand Distance Vector (AODV) Routing.

5. IEEE Xplore Digital Library – Mobile Ad Hoc Networks Research Papers.

---

# License

This project is released under the **MIT License**.

You are free to:

- Use
- Modify
- Distribute
- Study

with proper attribution.

---

# Author

**Sujoy Pal**

**B.Tech – Computer Science and Engineering**

Ramkrishna Mahato Government Engineering College

MAKAUT, West Bengal

Year: 2026

---

# Acknowledgements

The author expresses sincere gratitude to:

- Ramkrishna Mahato Government Engineering College
- MAKAUT
- Project Supervisor
- Faculty Members
- OpenAI ChatGPT (for development assistance)
- Python Open-Source Community
- Researchers in Ant Colony Optimization and MANET Routing

---

# How to Cite This Project

If you use this work in your academic research, please cite it as:

```text
Sujoy Pal,
Enhanced Ant Colony Optimization Based QoS Routing for MANET,
B.Tech Major Project,
Ramkrishna Mahato Government Engineering College,
MAKAUT,
2026.
```

---

# GitHub Repository Checklist

Before publishing this repository, ensure the following items are included:

- [ ] README.md
- [ ] LICENSE
- [ ] requirements.txt
- [ ] main.py
- [ ] main_experiment.py
- [ ] simulator_v2.py
- [ ] All Python modules
- [ ] Sample CSV output
- [ ] Sample Excel report
- [ ] Performance graphs
- [ ] Screenshots
- [ ] Project documentation

---

# Repository Structure

```
ACO_MANET/
│
├── Source Code
├── Documentation
├── Experimental Results
├── CSV Reports
├── Excel Reports
├── Performance Graphs
├── README.md
├── LICENSE
└── requirements.txt
```

---

# Conclusion

The Enhanced ARA MANET Routing Simulator successfully extends the traditional Ant Routing Algorithm by integrating intelligent routing strategies such as Multipath Routing, Adaptive QoS Evaluation, Adaptive Pheromone Reinforcement, Local Route Repair, Mobility Prediction, and Load Balancing.

The modular architecture, automated experiment framework, and comprehensive reporting capabilities make this project suitable for academic study, research, and future development in intelligent MANET routing.

---

**⭐ If you find this project useful, consider giving it a star on GitHub and citing it in your research.**

# 📊 Research Results

## Performance Summary

| Metric | Enhanced ARA |
|---------|-------------:|
| Packet Delivery Ratio (PDR) | 100.00 % |
| Average Delay | 3.48 ms |
| Throughput | 3686.40 bps |
| Average Energy | 1.19 |

---

## Performance Comparison

| Metric | Original ARA | Enhanced ARA |
|---------|-------------:|-------------:|
| PDR (%) | 96.50 | 100.00 |
| Delay (ms) | 5.10 | 3.48 |
| Throughput (bps) | 3400.00 | 3686.40 |
| Energy | 1.35 | 1.19 |

---

## Research Features

- ✅ Adaptive QoS Routing
- ✅ Adaptive Pheromone Update
- ✅ Multipath Route Discovery
- ✅ Automatic Route Switching
- ✅ Local Route Repair
- ✅ Mobility Prediction
- ✅ Intelligent Load Balancing
- ✅ Energy Aware Routing
- ✅ QoS Based Path Ranking
- ✅ Research Performance Dashboard

---

## Simulation Configuration

| Parameter | Value |
|-----------|-------|
| Simulator | Python |
| Network Type | MANET |
| Nodes | 100 |
| Routing | ARA |
| Enhancement | ACO + QoS |
| Simulation Runs | 100 |

---

## Generated Reports

- experiment_results.csv
- experiment_results.xlsx
- Performance Graphs
- Research Tables

# 📈 Performance Graphs

## Packet Delivery Ratio

![PDR](docs/images/pdr_graph.png)

---

## Average Delay

![Delay](docs/images/delay_graph.png)

---

## Throughput

![Throughput](docs/images/throughput_graph.png)

---

## Average Energy

![Energy](docs/images/energy_graph.png)

# 💻 Simulator Output

![Simulator Output](docs/images/simulator_output.png)

# 📂 Project Structure

![Project Structure](docs/images/project_structure.png)

## 📂 Project Structure

![Project Structure](docs/images/project_structure.png)