from communication.message_system import MessageSystem


class TestAgent:
    def __init__(self, agent_id):
        self.agent_id = agent_id


# Create communication system
communication = MessageSystem()

# Create agents
ambulance = TestAgent("ambulance_1")
signal = TestAgent("signal_1")

# Register agents
communication.register_agent(ambulance)
communication.register_agent(signal)

# Ambulance sends a message
message = {
    "sender": "ambulance_1",
    "receiver": "signal_1",
    "message_type": "PRIORITY_REQUEST",
    "data": {"road": "north"},
}

communication.send_message(message)

# Signal receives the message
received = communication.receive_messages("signal_1")

print("Signal received:", received)
