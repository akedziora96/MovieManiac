from movies.tasks import send_email


class CeleryEmailGateway:
    def send(self, builder_name: str, **kwargs) -> None:
        send_email.delay(builder_name, **kwargs)
