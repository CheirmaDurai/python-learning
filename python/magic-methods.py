class Device:
    def __init__(self, name, type, description=None):
        self.name = name
        self.type = type
        self.description = description or "first line\nsecond line"

    # Invoked while trying to convert the object as string
    def __str__(self):
        return f'Device name {self.name!r} and it\'s type {self.type!r}, Description: {self.description!r}'

    # Mainly used for debugging purpose.
    # This method will be invoked while converting the object to string if __str__ is not present
    # If __repr__ and __str__ are not defined then class object will be shown while converting as string
    def __repr__(self):
        return f'Device({self.name!r}, {self.type!r}, {self.description!r})'
    
    def displayName(self):
        print(f'Device Name: {self.name}')
        print(self)

device = Device('Mouse', 'input device')
print(device)
device.displayName()