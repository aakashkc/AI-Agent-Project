from communication.message_system import MessageSystem
from environment.traffic_environment import TrafficEnvironment

from agents.emergency_vehicle import EmergencyVehicleAgent
from agents.ordinary_vehicle import OrdinaryVehicleAgent

# Create communication system
communication = MessageSystem()

# Create environment
environment = TrafficEnvironment()

# Create ambulance
ambulance = EmergencyVehicleAgent(
    agent_id="ambulance_1",
    road="north",
    position=1,
    speed=1,
    destination="hospital",
    route=["north", "south"],
)

# Create ordinary vehicles
car = OrdinaryVehicleAgent(
    agent_id="car_1",
    vehicle_type="CAR",
    road="east",
    position=1,
    speed=1,
    destination="west",
)

bus = OrdinaryVehicleAgent(
    agent_id="bus_1",
    vehicle_type="BUS",
    road="west",
    position=1,
    speed=1,
    destination="east",
)

# Register all agents
communication.register_agent(ambulance)
communication.register_agent(car)
communication.register_agent(bus)

environment.add_vehicle(ambulance)
environment.add_vehicle(car)
environment.add_vehicle(bus)
# Ambulance broadcasts warning
ambulance.warn_ordinary_vehicles(communication)

# Ordinary vehicles receive messages
car.receive_messages(communication)
bus.receive_messages(communication)


# Vehicles observe their environment
car.perceive(environment)
bus.perceive(environment)

# Simulate the emergency signal phase
environment.signal_state = "EMERGENCY_GREEN"
environment.emergency_road = "north"

# Ordinary vehicles make decisions
car.decide()
bus.decide()

# Check decisions
print("Car yielding:", car.is_yielding)
print("Bus yielding:", bus.is_yielding)
print("Car action:", car.current_action)
print("Bus action:", bus.current_action)
