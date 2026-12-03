from communication.message_system import MessageSystem
from environment.traffic_environment import TrafficEnvironment

from agents.emergency_vehicle import EmergencyVehicleAgent
from agents.ordinary_vehicle import OrdinaryVehicleAgent
from agents.traffic_signal import TrafficSignalAgent

from evaluation.metrics import SimulationMetrics

# 1. Create environment, communication and evaluation systems
environment = TrafficEnvironment()
communication = MessageSystem()
metrics = SimulationMetrics()


# 2. Create vehicle agents
ambulance = EmergencyVehicleAgent(
    agent_id="ambulance_1",
    road="north",
    position=1,
    speed=1,
    destination="hospital",
    route=["north", "south"],
)

car = OrdinaryVehicleAgent(
    agent_id="car_1",
    vehicle_type="CAR",
    road="east",
    position=0,
    speed=1,
    destination="west",
)

bus = OrdinaryVehicleAgent(
    agent_id="bus_1",
    vehicle_type="BUS",
    road="west",
    position=0,
    speed=1,
    destination="east",
)


# 3. Create traffic signal
signal = TrafficSignalAgent(
    agent_id="signal_1", communication=communication, environment=environment
)


# 4. Register agents
agents = [ambulance, car, bus, signal]

for agent in agents:
    communication.register_agent(agent)


# 5. Add vehicles to the environment
vehicles = [ambulance, car, bus]

for vehicle in vehicles:
    environment.add_vehicle(vehicle)


# Record each vehicle's starting simulation time
start_times = {vehicle.agent_id: environment.simulation_time for vehicle in vehicles}

priority_granted = False
priority_request_recorded = False


# 6. Run simulation
for step in range(25):

    print("\n========== STEP", step + 1, "==========")

    # A. Ambulance requests priority and warns ordinary vehicles
    if ambulance.position >= 1 and not ambulance.priority_requested:

        ambulance.request_priority(communication)
        ambulance.warn_ordinary_vehicles(communication)

        metrics.record_priority_request()
        priority_request_recorded = True

    # B. Vehicles perceive their environment
    for vehicle in vehicles:

        if vehicle.agent_id in environment.vehicle_positions:
            vehicle.perceive(environment)

    # C. Signal processes incoming messages
    signal_messages = signal.perceive()
    signal.decide(signal_messages)

    # Remember whether emergency priority was granted
    if signal.state == "EMERGENCY_GREEN":
        priority_granted = True

    # D. Ordinary vehicles receive emergency warnings
    car.receive_messages(communication)
    bus.receive_messages(communication)

    # E. Agents make decisions
    for vehicle in vehicles:

        if vehicle.agent_id in environment.vehicle_positions:
            vehicle.decide()

    # F. Record waiting time and queue length
    queue_length = 0

    for vehicle in vehicles:

        if vehicle.agent_id not in environment.vehicle_positions:
            continue

        action = vehicle.current_action
        knowledge = vehicle.knowledge

        if (
            action is not None
            and action["type"] == "WAIT"
            and knowledge["position"] >= 3
        ):
            queue_length += 1

            if vehicle.agent_type == "EMERGENCY":
                metrics.record_waiting(is_emergency=True, at_junction=True)

    metrics.record_queue_length(queue_length)

    # G. Remember which vehicles are active before acting
    active_before = {
        vehicle.agent_id: vehicle.agent_id in environment.vehicle_positions
        for vehicle in vehicles
    }

    # H. Agents perform their actions
    for vehicle in vehicles:

        if vehicle.agent_id in environment.vehicle_positions:
            vehicle.act(environment)

    # I. Record vehicle exits
    for vehicle in vehicles:

        vehicle_id = vehicle.agent_id

        was_active = active_before[vehicle_id]
        is_active = vehicle_id in environment.vehicle_positions

        if was_active and not is_active:

            metrics.record_vehicle_exit(
                vehicle_id=vehicle_id,
                start_time=start_times[vehicle_id],
                exit_time=environment.simulation_time,
                is_emergency=(vehicle.agent_type == "EMERGENCY"),
            )

            if vehicle.agent_type == "EMERGENCY":

                if priority_granted:
                    metrics.record_successful_priority()

                # Ambulance informs the signal that it has passed
                if not ambulance.passage_notified:
                    ambulance.notify_passage(communication)
                    ambulance.passage_notified = True

    # J. Record any rejected unsafe movement attempts
    metrics.safety_violations = environment.safety_violations

    # K. Signal updates the environment
    signal.act()

    # L. Advance simulation
    environment.next_step()

    # M. Display environment
    environment.display()


# 7. Display final evaluation results
print("\n\n========== FINAL SIMULATION REPORT ==========")

metrics.display_results()

print("Environment safety violations:", environment.safety_violations)
