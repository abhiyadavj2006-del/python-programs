# 11_composition.py
# Topic: OOP - composition ("has-a" instead of "is-a")
# This program shows composition: a Car HAS an Engine object,
# instead of inheriting from it.

class Engine:
    """An engine that can start and stop."""

    def __init__(self, kind):
        self.kind = kind

    def start(self):
        return f"{self.kind} engine started"

    def stop(self):
        return f"{self.kind} engine stopped"


class Car:
    """A car that owns (has) an Engine."""

    def __init__(self, model, engine):
        self.model = model
        self.engine = engine  # composition: Car has an Engine

    def start(self):
        return f"{self.model}: {self.engine.start()}"

    def stop(self):
        return f"{self.model}: {self.engine.stop()}"


car = Car("Mustang", Engine("V8"))  # change these values to try your own input
print(car.start())
print(car.stop())

# Sample run:
#   $ python3 11_composition.py
#   Output:
#   Mustang: V8 engine started
#   Mustang: V8 engine stopped
