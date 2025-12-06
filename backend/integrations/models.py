class IntegrationItem:
    def __init__(self, id, name, parameters=None):
        self.id = id
        self.name = name
        self.parameters = parameters or {}

    def __repr__(self):
        return f"IntegrationItem(id={self.id}, name={self.name}, parameters={self.parameters})"
