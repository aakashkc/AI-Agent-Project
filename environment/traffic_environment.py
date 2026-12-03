class TrafficEnvironment:

    def __init__(self):
        self.roads = {
            "north": [None, None, None, None, None],
            "south": [None, None, None, None, None],
            "east": [None, None, None, None, None],
            "west": [None, None, None, None, None],
        }

        self.vehicle_positions = {}
        self.vehicle_types = {}

        self.simulation_time = 0
        self.signal_state = "NORTH_SOUTH_GREEN"
        self.emergency_road = None
        self.junction_clearance_position = 4

        # Count attempted movements against a red or incompatible signal.
        self.safety_violations = 0

    def is_junction_clear(self):
        for road, cells in self.roads.items():
            position = self.junction_clearance_position

            if cells[position] is not None:
                return False

        return True

    def add_vehicle(self, vehicle):
        road = vehicle.road
        position = vehicle.position

        if road not in self.roads:
            raise ValueError("Invalid road")

        if not 0 <= position < len(self.roads[road]):
            raise ValueError("Invalid position")

        if self.roads[road][position] is not None:
            raise ValueError("Cell is already occupied")

        self.roads[road][position] = vehicle.agent_id

        self.vehicle_positions[vehicle.agent_id] = {"road": road, "position": position}

        self.vehicle_types[vehicle.agent_id] = vehicle.agent_type

    def observe_vehicle(self, vehicle_id):
        location = self.vehicle_positions[vehicle_id]

        road = location["road"]
        position = location["position"]

        next_position = position + 1

        next_cell_empty = (
            next_position < len(self.roads[road])
            and self.roads[road][next_position] is None
        )

        vehicle_type = self.vehicle_types[vehicle_id]

        if self.signal_state == "NORTH_SOUTH_GREEN":
            signal_allows_movement = road in ["north", "south"]

        elif self.signal_state == "EAST_WEST_GREEN":
            signal_allows_movement = road in ["east", "west"]

        elif self.signal_state == "EMERGENCY_GREEN":
            signal_allows_movement = (
                vehicle_type == "EMERGENCY" and road == self.emergency_road
            )

        else:
            signal_allows_movement = False

        return {
            "road": road,
            "position": position,
            "next_cell_empty": next_cell_empty,
            "signal_state": self.signal_state,
            "signal_allows_movement": signal_allows_movement,
            "at_exit": position == len(self.roads[road]) - 1,
        }

    def apply_action(self, action):
        if action["type"] == "WAIT":
            return False

        if action["type"] == "EXIT":
            vehicle_id = action["vehicle_id"]
            current = self.vehicle_positions.get(vehicle_id)

            if current is None:
                return False

            road = current["road"]
            position = current["position"]

            if road != action["road"]:
                return False

            if position != len(self.roads[road]) - 1:
                return False

            # The vehicle entered the final cell under a permitted signal.
            # It can now clear the road.
            self.roads[road][position] = None
            del self.vehicle_positions[vehicle_id]
            self.vehicle_types.pop(vehicle_id, None)

            return True

        if action["type"] != "MOVE":
            return False

        vehicle_id = action["vehicle_id"]
        road = action["road"]
        new_position = action["new_position"]

        current = self.vehicle_positions.get(vehicle_id)

        if current is None:
            return False

        if current["road"] != road:
            return False

        # Environment-level safety validation.
        vehicle_type = self.vehicle_types[vehicle_id]

        if self.signal_state == "NORTH_SOUTH_GREEN":
            signal_allows_movement = road in ["north", "south"]

        elif self.signal_state == "EAST_WEST_GREEN":
            signal_allows_movement = road in ["east", "west"]

        elif self.signal_state == "EMERGENCY_GREEN":
            signal_allows_movement = (
                vehicle_type == "EMERGENCY" and road == self.emergency_road
            )

        else:
            signal_allows_movement = False

        if not signal_allows_movement:
            self.safety_violations += 1
            return False

        old_position = current["position"]

        if new_position != old_position + 1:
            return False

        if not 0 <= new_position < len(self.roads[road]):
            return False

        if self.roads[road][new_position] is not None:
            return False

        self.roads[road][old_position] = None
        self.roads[road][new_position] = vehicle_id

        self.vehicle_positions[vehicle_id]["position"] = new_position

        return True

    def next_step(self):
        self.simulation_time += 1

    def display(self):
        print("Simulation time:", self.simulation_time)

        for direction, cells in self.roads.items():
            print(direction, cells)
