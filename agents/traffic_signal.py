class TrafficSignalAgent:

    def __init__(self, agent_id, communication, environment):
        self.agent_id = agent_id
        self.agent_type = "TRAFFIC_SIGNAL"

        self.communication = communication
        self.environment = environment

        self.priority_requested = False
        self.emergency_road = None

    def perceive(self):
        messages = self.communication.receive_messages(self.agent_id)

        return messages

    def decide(self, messages):

        for message in messages:

            if message["message_type"] == "PRIORITY_REQUEST":

                self.priority_requested = True

                self.emergency_road = message["data"]["road"]

                print(f"Signal received priority request " f"for {self.emergency_road}")

    def act(self):

        if self.priority_requested:

            response = {
                "sender": self.agent_id,
                "receiver": "ambulance_1",
                "message_type": "PRIORITY_RESPONSE",
                "data": {"status": "REQUEST_RECEIVED", "road": self.emergency_road},
            }

            self.communication.send_message(response)
