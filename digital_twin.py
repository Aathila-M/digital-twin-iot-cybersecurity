class DigitalTwin:
    def __init__(self):
        self.network_state = []

    def update_state(self, traffic):
        self.network_state.append(traffic)

    def get_latest_state(self):
        return self.network_state[-1] if self.network_state else None
