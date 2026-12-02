from environment.traffic_environment import TrafficEnvironment

from agents.emergency_vehicle import EmergencyVehicleAgent
from agents.ordinary_vehicle import OrdinaryVehicleAgent

# Create the environment
environment = TrafficEnvironment()
# environment.signal_state = "EAST_WEST_GREEN"


# Create an ambulance
ambulance = EmergencyVehicleAgent(
    agent_id="EV-001",
    road="north",
    position=1,
    speed=2,
    destination="Hospital",
    route=["north", "junction", "south"],
)


# Create a car
car = OrdinaryVehicleAgent(
    agent_id="CAR-001",
    vehicle_type="CAR",
    road="south",
    position=1,
    speed=1,
    destination="East",
)


# Register vehicles in the environment
vehicles = [ambulance, car]

for vehicle in vehicles:
    environment.add_vehicle(vehicle)


# Run one simulation cycle
for vehicle in vehicles:
    print("Vehicle:", vehicle.agent_id)
    print("Class:", type(vehicle).__name__)
    print("Method owner:", type(vehicle).perceive.__qualname__)
    vehicle.perceive(environment)
    vehicle.decide()
    vehicle.act(environment)


environment.next_step()
environment.display()

# Test code
# Test the ordinary vehicle's knowledge.
car.perceive(environment)

print("Car knowledge:")
print(car.knowledge)

# Test ordinary vehicle decision-making.
car.decide()

print("Car decision:")
print(car.current_action)
