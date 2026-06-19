# Edge CDN Video Streaming Bandwidth Allocation Simulator

A Python-based simulation system designed to evaluate and compare egress bandwidth allocation performance on Edge Content Delivery Networks (CDNs) under heavy traffic conditions (*flash-crowd* scenarios). 

This application simulates three allocation control approaches: **First-Come First-Served (FCFS)**, **Greedy Heuristics**, and a centralized optimization model using **Dynamic Programming for the Multiple-Choice Knapsack Problem (DP-MCKP)**.

---

## Problem Overview
During a *flash-crowd* event, a massive number of concurrent users (DASH/HLS clients) selfishly request video streams at the highest available resolution (e.g., 4K). If the edge server remains passive or uses naïve scheduling heuristics (like FCFS or localized Greedy), users arriving later in the queue will suffer from packet drops, leading to severe buffering loops (*stalls*).

This project demonstrates that transforming the edge node into a centralized orchestrator using the **MCKP** mathematical model optimizes the *global Quality of Experience* (QoE) across the entire user base without triggering network saturation or server collapse.

---

## Implemented Algorithms

1. **First-Come, First-Served (`solve_fcfs`)**
   * Allocates network capacity strictly based on the temporal sequence of incoming requests.
   * Operates blindly, frequently inducing a "starvation effect" for clients handled late in the arrival loop.
2. **Greedy Allocation (`solve_greedy`)**
   * Processes users sequentially and attempts to fulfill their maximum demanded resolution layer as long as residual capacity permits.
   * Focuses entirely on short-sighted local utility optimization (*local optimum*).
3. **Proposed DP-MCKP (`solve_dp_mckp`)**
   * A centralized optimization framework using a 2-Dimensional bottom-up tabulation grid.
   * Maximizes cumulative global QoE by leveraging the *diminishing marginal utility* function of human visual perception.

---

## Default Simulation Specifications

* **Maximum Egress Bandwidth Capacity ($C$):** 20 Mbps
* **Active Concurrent Video Sessions ($M$):** 4 Users
* **Initial Client Requests:** Every user decentralizedly requests a **4K** stream (Aggregate demand = 60 Mbps, severely exceeding the 20 Mbps physical threshold).

### Video Profile & Utility Mapping (Table I)
| Index | Resolution Label | Bandwidth Consumption (Weight) | Satisfaction Score (QoE/Profit) |
| :---: | :--- | :---: | :---: |
| 0 | Stall / Dropped | 0 Mbps | 0 |
| 1 | 360p | 1 Mbps | 1 |
| 2 | 720p | 3 Mbps | 2 |
| 3 | 1080p | 5 Mbps | 4 |
| 4 | 4K | 15 Mbps | 7 |

---

##  How to Run the Program

### Prerequisites
* Python 3.x installed on your machine.
* No external dependencies are required (Built entirely using standard Python libraries).

### Execution Command
Open your terminal or command prompt inside the project's root directory and execute:

```bash
python src/main.py