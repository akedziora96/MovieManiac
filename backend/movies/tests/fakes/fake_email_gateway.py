class FakeEmailGateway:
    """Fake email gateway for testing."""

    def __init__(self):
        self.sent = []

    def send(self, builder_name: str, **kwargs) -> None:
        self.sent.append({
            "builder": builder_name,
            "kwargs": kwargs,
        })
