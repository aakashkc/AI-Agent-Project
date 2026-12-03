from communication.message_system import MessageSystem
from environment.traffic_environment import TrafficEnvironment
from agents.traffic_signal import TrafficSignalAgent


class TestAgent:
    def __init__(self, agent_id):
        self.agent_id = agent_id


communication = MessageSystem()
environment = TrafficEnvironment()

ambulance = TestAgent("ambulance_1")
signal = TrafficSignalAgent("signal_1", communication, environment)

communication.register_agent(ambulance)
communication.register_agent(signal)

# Send a priority request
communication.send_message(
    {
        "sender": "ambulance_1",
        "receiver": "signal_1",
        "message_type": "PRIORITY_REQUEST",
        "data": {"road": "north"},
    }
)

# Run signal decision cycles
for step in range(12):

    messages = signal.perceive()

    signal.decide(messages)

    signal.act()

    print(f"Step {step + 1}: " f"{environment.signal_state}")
