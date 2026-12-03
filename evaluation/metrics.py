class SimulationMetrics:
    def __init__(self):
        self.emergency_waiting_time = 0
        self.emergency_journey_time = None

        self.ordinary_journey_times = {}
        self.queue_lengths = []

        self.priority_requests = 0
        self.successful_priorities = 0

        self.safety_violations = 0

    def record_waiting(self, is_emergency, at_junction):
        if not at_junction:
            return

        if is_emergency:
            self.emergency_waiting_time += 1

    def record_vehicle_exit(
        self, vehicle_id, start_time, exit_time, is_emergency=False
    ):
        journey_time = exit_time - start_time

        if is_emergency:
            self.emergency_journey_time = journey_time
        else:
            self.ordinary_journey_times[vehicle_id] = journey_time

    def record_queue_length(self, queue_length):
        self.queue_lengths.append(queue_length)

    def record_priority_request(self):
        self.priority_requests += 1

    def record_successful_priority(self):
        self.successful_priorities += 1

    def record_safety_violation(self):
        self.safety_violations += 1

    def get_average_queue_length(self):
        if not self.queue_lengths:
            return 0

        return sum(self.queue_lengths) / len(self.queue_lengths)

    def get_average_ordinary_journey_time(self):
        if not self.ordinary_journey_times:
            return 0

        times = self.ordinary_journey_times.values()

        return sum(times) / len(times)

    def get_priority_success_rate(self):
        if self.priority_requests == 0:
            return 0

        return (self.successful_priorities / self.priority_requests) * 100

    def display_results(self):
        print("\n========== EVALUATION RESULTS ==========")

        print("Emergency waiting time:", self.emergency_waiting_time)

        print("Emergency journey time:", self.emergency_journey_time)

        print("Ordinary journey times:", self.ordinary_journey_times)

        print(
            "Average ordinary journey time:", self.get_average_ordinary_journey_time()
        )

        print("Average queue length:", round(self.get_average_queue_length(), 2))

        print("Priority success rate:", round(self.get_priority_success_rate(), 2), "%")

        print("Safety violations:", self.safety_violations)
