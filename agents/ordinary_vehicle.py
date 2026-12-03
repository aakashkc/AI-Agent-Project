from agents.base_vehicle import BaseVehicle


class OrdinaryVehicleAgent(BaseVehicle):
    def __init__(self, agent_id, vehicle_type, road, position, speed, destination):
        super().__init__(
            agent_id=agent_id,
            vehicle_type=vehicle_type,
            road=road,
            position=position,
            speed=speed,
            destination=destination,
        )

        self.emergency_warning_received = False
        self.is_yielding = False
        self.role = "ORDINARY_VEHICLE"

    def receive_messages(self, communication):
        messages = communication.receive_messages(self.agent_id)

        for message in messages:
            if message["message_type"] == "EMERGENCY_WARNING":
                self.emergency_warning_received = True
                print(f"{self.agent_id} received emergency warning")

    def decide(self):
        if not self.knowledge:
            self.current_action = None
            return

        # Allow vehicles at the end of their road to exit
        if self.knowledge["at_exit"]:
            self.is_yielding = False
            self.current_action = {
                "type": "EXIT",
                "vehicle_id": self.agent_id,
                "road": self.road,
            }
            return

        # Yield when an emergency warning is received
        # or when the signal requires vehicles to stop
        if self.knowledge["signal_state"] in ["ALL_RED", "EMERGENCY_GREEN"]:
            self.is_yielding = True
            self.current_action = {"type": "WAIT", "vehicle_id": self.agent_id}
            return

        self.is_yielding = False
        super().decide()
