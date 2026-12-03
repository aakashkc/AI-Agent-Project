class TrafficSignalAgent:
    def __init__(self, agent_id, communication, environment):
        self.agent_id = agent_id
        self.agent_type = "TRAFFIC_SIGNAL"
        self.role = "TRAFFIC_SIGNAL"

        self.communication = communication
        self.environment = environment

        self.state = "NORTH_SOUTH_GREEN"

        # Normal traffic cycle
        self.normal_states = ["NORTH_SOUTH_GREEN", "EAST_WEST_GREEN"]
        self.normal_timer = 4
        self.normal_duration = 4
        self.next_normal_state = "EAST_WEST_GREEN"

        # Emergency priority
        self.priority_requested = False
        self.emergency_road = None
        self.phase = None
        self.timer = 0
        self.passage_confirmed = False

    def perceive(self):
        return self.communication.receive_messages(self.agent_id)

    def decide(self, messages):
        # Process incoming messages
        for message in messages:
            if message["message_type"] == "PRIORITY_REQUEST":
                self.priority_requested = True
                self.emergency_road = message["data"]["road"]
                print("Priority request received")

            elif message["message_type"] == "PASSAGE_NOTIFICATION":
                self.passage_confirmed = True
                print("Signal received passage notification")

        # Emergency priority overrides normal traffic
        if self.priority_requested and self.state in self.normal_states:
            self.state = "ALL_RED"
            self.phase = "CLEARANCE"
            self.timer = 2
            print("Starting safe clearance")

        elif (
            self.priority_requested
            and self.state == "ALL_RED"
            and self.phase == "NORMAL_SWITCH"
        ):
            self.phase = "CLEARANCE"
            self.timer = 2
            print("Emergency request received during normal transition")

        # Emergency clearance phase
        if self.state == "ALL_RED" and self.phase == "CLEARANCE":
            if self.timer > 0:
                self.timer -= 1

            elif self.environment.is_junction_clear():
                self.state = "EMERGENCY_GREEN"
                self.timer = 5
                print("Emergency green activated")

        # Emergency vehicle movement phase
        elif self.state == "EMERGENCY_GREEN":
            if self.passage_confirmed or self.timer <= 0:
                self.state = "ALL_RED"
                self.phase = "RECOVERY"
                self.timer = 2
                self.passage_confirmed = False
                print("Starting recovery phase")
            else:
                self.timer -= 1

        # Emergency recovery phase
        elif self.state == "ALL_RED" and self.phase == "RECOVERY":
            if self.timer > 0:
                self.timer -= 1

            elif self.environment.is_junction_clear():
                self.state = "NORTH_SOUTH_GREEN"
                self.normal_timer = self.normal_duration
                self.priority_requested = False
                self.emergency_road = None
                self.phase = None
                print("Normal traffic restored")

        # Normal traffic transition
        elif self.state == "ALL_RED" and self.phase == "NORMAL_SWITCH":
            if self.timer > 0:
                self.timer -= 1

            else:
                self.state = self.next_normal_state
                self.normal_timer = self.normal_duration
                self.phase = None
                print("Normal signal changed to:", self.state)

        # Normal traffic cycle
        elif self.state in self.normal_states:
            self.normal_timer -= 1

            if self.normal_timer <= 0:
                if self.state == "NORTH_SOUTH_GREEN":
                    self.next_normal_state = "EAST_WEST_GREEN"
                else:
                    self.next_normal_state = "NORTH_SOUTH_GREEN"

                self.state = "ALL_RED"
                self.phase = "NORMAL_SWITCH"
                self.timer = 1
                print("Starting normal signal transition")

    def act(self):
        self.environment.signal_state = self.state
        self.environment.emergency_road = self.emergency_road
