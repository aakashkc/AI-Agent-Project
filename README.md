# Emergency Vehicle Priority Multi-Agent System (EVP-MAS)

## 1. Project Overview

The Emergency Vehicle Priority Multi-Agent System (EVP-MAS) is a Python-based simulation that demonstrates how autonomous agents can cooperate to give emergency vehicles priority at a road junction.

The system simulates an ambulance, ordinary vehicles and an intelligent traffic signal. Agents communicate through a message-passing system and make decisions based on their observations and received messages.

The main objective is to reduce emergency vehicle waiting and journey times while maintaining safe traffic signal transitions.

## 2. Project Objectives

- Develop autonomous agents with different responsibilities.
- Implement communication between agents using message queues.
- Allow an ambulance to request priority at a junction.
- Enable ordinary vehicles to respond to emergency conditions.
- Implement safe traffic signal transitions.
- Compare normal traffic control with emergency-priority control.

## 3. System Architecture

The project contains the following components:

### Emergency Vehicle Agent

- Travels towards its destination.
- Sends a priority request to the traffic signal.
- Broadcasts emergency warnings to ordinary vehicles.
- Sends a passage notification after crossing the junction.

### Ordinary Vehicle Agents

- Represent ordinary traffic, including cars and buses.
- Observe their environment and make movement decisions.
- Respond to emergency conditions by yielding when required.

### Traffic Signal Agent

- Controls normal traffic signal phases.
- Processes emergency priority requests.
- Uses an all-red clearance phase before activating emergency green.
- Restores normal traffic after receiving the passage notification.

### Traffic Environment

- Represents a junction using a grid-based road model.
- Stores vehicle positions and signal states.
- Provides observations to agents.
- Validates vehicle movement and records safety violations.

### Communication System

- Maintains an agent directory.
- Uses individual message queues.
- Supports direct messaging and broadcasting to agents with a particular role.

### Simulation and Evaluation

- Runs the agents through a sequence of simulation steps.
- Records waiting time, journey time, queue length, priority success and safety violations.
- Compares normal traffic control against emergency-priority control.

## 4. Project Structure

```text
MAS/
├── agents/
│   ├── base_agent.py
│   ├── base_vehicle.py
│   ├── emergency_vehicle.py
│   ├── ordinary_vehicle.py
│   └── traffic_signal.py
├── communication/
│   └── message_system.py
├── environment/
│   └── traffic_environment.py
├── evaluation/
│   └── metrics.py
├── simulation/
├── main.py
├── test_communication.py
├── test_emergency_warning.py
├── test_passage.py
├── test_priority.py
├── test_signal.py
└── README.md
```

## 5. Requirements

- Python 3
- No external Python packages are currently required.

## 6. How to Run

Activate the virtual environment if you use one:

```bash
source env/bin/activate
```

Run the simulation:

```bash
python main.py
```

Run the individual tests:

```bash
for file in test_*.py; do
    python "$file" || break
done
```

## 7. Experimental Evaluation

Two scenarios are compared:

- Scenario A: Normal traffic control without emergency priority.
- Scenario B: Emergency-priority control enabled.

Both scenarios use the same initial vehicle positions and a simulation duration of 35 steps.

### Experimental Results

| Metric                        | Scenario A | Scenario B |
| ----------------------------- | ---------: | ---------: |
| Emergency waiting time        |          6 |          3 |
| Emergency journey time        |          9 |          6 |
| Average ordinary journey time |          4 |         14 |
| Average queue length          |       0.17 |       0.66 |
| Priority success rate         |         0% |       100% |
| Safety violations             |          0 |          0 |

These results show that emergency priority reduced ambulance waiting time and journey time in this simulation. However, ordinary traffic experienced longer journey times and a higher average queue length.

The results represent a single deterministic comparison and should not be treated as proof of real-world traffic performance.

## 8. Limitations

- The simulation represents a simplified junction rather than a complete road network.
- Vehicle movement uses a basic grid-based model.
- The experiments use a limited number of vehicles.
- Results are based on a single deterministic run for each scenario.
- The simulation does not represent all real-world emergency traffic conditions.

## 9. Future Improvements

- Introduce multiple junctions and more complex road networks.
- Test with larger numbers of vehicles.
- Conduct repeated experiments using different initial conditions.
- Improve emergency-warning and yielding behaviour.
- Introduce more detailed traffic flow and timing models.

## 10. Conclusion

The project demonstrates how multiple autonomous agents can communicate and cooperate to manage emergency vehicle priority at a junction. The experimental comparison shows improved ambulance travel performance, alongside additional delays for ordinary traffic.

The prototype provides a foundation for exploring multi-agent coordination in intelligent transportation systems.
