class Device:
    name = 'Default device name'
    count = 0

    def __init__(self, name=name):
        self.name = name
        Device.count += 2
        self.count = 0

    @classmethod
    def device_overwrite(cls):
        Device.count = 0
        return cls(name = 'New Device Name')

    def displayName(self):
        print(f"Name: {self.name}")
        print(f"Self Count: {self.count}, Device Count: {Device.count}")
        print("=========================")

device = Device()
device.displayName()

input_device = Device('Keyboard')
input_device.displayName()

device3 = device.device_overwrite()
device3.displayName()