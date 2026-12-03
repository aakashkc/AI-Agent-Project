from communication.message_system import MessageSystem
from environment.traffic_environment import TrafficEnvironment

from agents.emergency_vehicle import EmergencyVehicleAgent
from agents.ordinary_vehicle import OrdinaryVehicleAgent
from agents.traffic_signal import TrafficSignalAgent

# 1. Create environment and communication system
environment = TrafficEnvironment()
communication = MessageSystem()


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
environment.add_vehicle(ambulance)
environment.add_vehicle(car)
environment.add_vehicle(bus)


# 6. Run simulation
for step in range(25):

    print("\n========== STEP", step + 1, "==========")

    # A. Ambulance requests priority and warns vehicles
    if ambulance.position >= 1 and not ambulance.priority_requested:

        ambulance.request_priority(communication)
        ambulance.warn_ordinary_vehicles(communication)

    # B. Vehicles perceive their environment
    for vehicle in [ambulance, car, bus]:

        if vehicle.agent_id in environment.vehicle_positions:
            vehicle.perceive(environment)

    # C. Signal receives and processes messages
    signal_messages = signal.perceive()
    signal.decide(signal_messages)

    # D. Ordinary vehicles receive warnings
    car.receive_messages(communication)
    bus.receive_messages(communication)

    # Agents make decisions
    for vehicle in [ambulance, car, bus]:

        if vehicle.agent_id in environment.vehicle_positions:
            vehicle.decide()

    # Agents perform actions
    for vehicle in [ambulance, car, bus]:

        if vehicle.agent_id in environment.vehicle_positions:
            vehicle.act(environment)

    # G. Signal updates environment
    signal.act()

    # H. Advance simulation
    environment.next_step()

    # I. Display environment
    environment.display()
