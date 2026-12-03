class TrafficSignalAgent:

    def __init__(self, agent_id, communication, environment):

        self.agent_id = agent_id
        self.agent_type = "TRAFFIC_SIGNAL"
        self.role = "TRAFFIC_SIGNAL"

        self.communication = communication
        self.environment = environment

        self.normal_state = "NORTH_SOUTH_GREEN"
        self.state = self.normal_state

        self.priority_requested = False
        self.emergency_road = None

        self.phase = None
        self.timer = 0
        self.passage_confirmed = False

    def perceive(self):
        return self.communication.receive_messages(self.agent_id)

    def decide(self, messages):

        for message in messages:

            if message["message_type"] == "PRIORITY_REQUEST":

                self.priority_requested = True
                self.emergency_road = message["data"]["road"]

                print("Priority request received")

            if message["message_type"] == "PASSAGE_NOTIFICATION":

                self.passage_confirmed = True

                print("Signal received passage notification")

        if self.state == self.normal_state:

            if self.priority_requested:

                self.state = "ALL_RED"
                self.phase = "CLEARANCE"
                self.timer = 2

                print("Starting safe clearance")

        elif self.state == "ALL_RED" and self.phase == "CLEARANCE":

            if self.timer > 0:
                self.timer -= 1

            elif self.environment.is_junction_clear():

                self.state = "EMERGENCY_GREEN"
                self.timer = 3

                print("Emergency green activated")

        elif self.state == "EMERGENCY_GREEN":

            if self.passage_confirmed or self.timer <= 0:

                self.state = "ALL_RED"
                self.phase = "RECOVERY"
                self.timer = 2

                self.passage_confirmed = False

                print("Starting recovery phase")

            else:
                self.timer -= 1

        elif self.state == "ALL_RED" and self.phase == "RECOVERY":

            if self.timer > 0:
                self.timer -= 1

            elif self.environment.is_junction_clear():

                self.state = self.normal_state
                self.priority_requested = False
                self.emergency_road = None
                self.phase = None

                print("Normal traffic restored")

    def act(self):

        self.environment.signal_state = self.state
        self.environment.emergency_road = self.emergency_road
