from agents.base_vehicle import BaseVehicle


class EmergencyVehicleAgent(BaseVehicle):

    def __init__(self, agent_id, road, position, speed, destination, route):
        super().__init__(
            agent_id=agent_id,
            vehicle_type="EMERGENCY",
            road=road,
            position=position,
            speed=speed,
            destination=destination,
        )

        self.route = route
        self.priority_requested = False
        self.role = "EMERGENCY_VEHICLE"
        self.passage_notified = False

    def request_priority(self, communication):

        if self.priority_requested:
            return

        message = {
            "sender": self.agent_id,
            "receiver": "signal_1",
            "message_type": "PRIORITY_REQUEST",
            "data": {"road": self.road, "position": self.position},
        }

        communication.send_message(message)

        self.priority_requested = True

        print("Ambulance sent priority request")

    def receive_priority_response(self, communication):

        messages = communication.receive_messages(self.agent_id)

        for message in messages:

            if message["message_type"] == "PRIORITY_RESPONSE":

                print("Ambulance received:", message["data"]["status"])

    def warn_ordinary_vehicles(self, communication):

        communication.broadcast_to_role(
            sender_id=self.agent_id,
            receiver_role="ORDINARY_VEHICLE",
            message_type="EMERGENCY_WARNING",
            data={"road": self.road, "position": self.position},
        )

        print("Ambulance sent emergency warning")

    def notify_passage(self, communication):

        message = {
            "sender": self.agent_id,
            "receiver": "signal_1",
            "message_type": "PASSAGE_NOTIFICATION",
            "data": {"road": self.road, "status": "PASSED"},
        }

        communication.send_message(message)

        print("Ambulance notified signal: passage completed")
