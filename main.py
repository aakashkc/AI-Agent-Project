from communication.message_system import MessageSystem
from environment.traffic_environment import TrafficEnvironment

from agents.emergency_vehicle import EmergencyVehicleAgent
from agents.ordinary_vehicle import OrdinaryVehicleAgent
from agents.traffic_signal import TrafficSignalAgent

from evaluation.metrics import SimulationMetrics


def run_simulation(enable_priority):

    environment = TrafficEnvironment()
    communication = MessageSystem()
    metrics = SimulationMetrics()

    # Same vehicles and starting positions in both scenarios
    ambulance = EmergencyVehicleAgent(
        agent_id="ambulance_1",
        road="east",
        position=1,
        speed=1,
        destination="hospital",
        route=["east", "west"],
    )

    car = OrdinaryVehicleAgent(
        agent_id="car_1",
        vehicle_type="CAR",
        road="north",
        position=0,
        speed=1,
        destination="south",
    )

    bus = OrdinaryVehicleAgent(
        agent_id="bus_1",
        vehicle_type="BUS",
        road="south",
        position=0,
        speed=1,
        destination="north",
    )

    signal = TrafficSignalAgent(
        agent_id="signal_1", communication=communication, environment=environment
    )

    vehicles = [ambulance, car, bus]

    for agent in vehicles + [signal]:
        communication.register_agent(agent)

    for vehicle in vehicles:
        environment.add_vehicle(vehicle)

    start_times = {vehicle.agent_id: 0 for vehicle in vehicles}

    priority_granted = False

    # Run the simulation
    for step in range(35):

        # A. Request priority only in Scenario B
        if enable_priority and not ambulance.priority_requested:

            ambulance.request_priority(communication)
            ambulance.warn_ordinary_vehicles(communication)

            metrics.record_priority_request()

        # B. Perceive
        for vehicle in vehicles:
            if vehicle.agent_id in environment.vehicle_positions:
                vehicle.perceive(environment)

        # C. Signal processes messages
        messages = signal.perceive()
        signal.decide(messages)

        if signal.state == "EMERGENCY_GREEN":
            priority_granted = True

        # D. Ordinary vehicles receive warnings
        car.receive_messages(communication)
        bus.receive_messages(communication)

        # E. Decide
        for vehicle in vehicles:
            if vehicle.agent_id in environment.vehicle_positions:
                vehicle.decide()

        # F. Measure waiting and queue length
        queue_length = 0

        for vehicle in vehicles:

            if vehicle.agent_id not in environment.vehicle_positions:
                continue

            if (
                vehicle.current_action is not None
                and vehicle.current_action["type"] == "WAIT"
                and vehicle.knowledge["position"] >= 1
            ):
                queue_length += 1

                if vehicle.agent_type == "EMERGENCY":
                    metrics.record_waiting(True, True)

        metrics.record_queue_length(queue_length)

        # G. Remember active vehicles before actions
        active_before = {
            vehicle.agent_id: vehicle.agent_id in environment.vehicle_positions
            for vehicle in vehicles
        }

        # H. Act
        for vehicle in vehicles:
            if vehicle.agent_id in environment.vehicle_positions:
                vehicle.act(environment)

        # I. Record exits
        for vehicle in vehicles:

            vehicle_id = vehicle.agent_id

            if (
                active_before[vehicle_id]
                and vehicle_id not in environment.vehicle_positions
            ):

                is_emergency = vehicle.agent_type == "EMERGENCY"

                metrics.record_vehicle_exit(
                    vehicle_id,
                    start_times[vehicle_id],
                    environment.simulation_time,
                    is_emergency,
                )

                if is_emergency:

                    if priority_granted:
                        metrics.record_successful_priority()

                    if enable_priority and not ambulance.passage_notified:
                        ambulance.notify_passage(communication)
                        ambulance.passage_notified = True

        # J. Update safety count
        metrics.safety_violations = environment.safety_violations

        # K. Update signal and environment
        signal.act()
        environment.next_step()

    print("\n========== SCENARIO RESULTS ==========")

    if enable_priority:
        print("Scenario B: Emergency priority enabled")
    else:
        print("Scenario A: Normal traffic control")

    metrics.display_results()

    return metrics


# Run both experiments
scenario_a = run_simulation(enable_priority=False)
scenario_b = run_simulation(enable_priority=True)


# Compare results
print("\n========== SCENARIO COMPARISON ==========")

print("Ambulance journey time - Scenario A:", scenario_a.emergency_journey_time)

print("Ambulance journey time - Scenario B:", scenario_b.emergency_journey_time)

print(
    "Ordinary average journey time - Scenario A:",
    scenario_a.get_average_ordinary_journey_time(),
)

print(
    "Ordinary average journey time - Scenario B:",
    scenario_b.get_average_ordinary_journey_time(),
)

print(
    "Average queue length - Scenario A:",
    round(scenario_a.get_average_queue_length(), 2),
)

print(
    "Average queue length - Scenario B:",
    round(scenario_b.get_average_queue_length(), 2),
)
