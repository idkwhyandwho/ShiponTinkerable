class Agent:
    def __init__(self, name="TinkerableAgent", greeting_message="Hello, I am at your service."):
        self.name = name
        self.greeting_message = greeting_message

    def greet(self):
        return f"[{self.name}] {self.greeting_message}"
