from communication.message_system import MessageSystem
from environment.traffic_environment import TrafficEnvironment

from agents.emergency_vehicle import EmergencyVehicleAgent
from agents.traffic_signal import TrafficSignalAgent

# Create environment
environment = TrafficEnvironment()

# Create communication system
communication = MessageSystem()

# Create ambulance
ambulance = EmergencyVehicleAgent(
    agent_id="ambulance_1",
    road="north",
    position=1,
    speed=1,
    destination="hospital",
    route=["north", "south"],
)

# Create traffic signal
signal = TrafficSignalAgent(
    agent_id="signal_1", communication=communication, environment=environment
)

# Register agents
communication.register_agent(ambulance)
communication.register_agent(signal)

# Ambulance requests priority
ambulance.request_priority(communication)

# Signal receives and processes request
messages = signal.perceive()
signal.decide(messages)
signal.act()

# Ambulance receives response
ambulance.receive_priority_response(communication)
