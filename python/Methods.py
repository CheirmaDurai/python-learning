class Device:
    name = 'Default device name'
    count = 0

    def __init__(self, name=name):
        self.name = name
        Device.count += 1
        self.count = 0

    @classmethod
    def device_overwrite(cls):
        Device.count = 0
        return cls(name = 'New Device Name')

    def displayName(self):
        print(f"Name: {self.name}")
        print(f"Self Count: {self.count}, Device Count: {Device.count}")
        print("=========================")
    
    @staticmethod
    def static_method_example():
        print("This is a static method. It does not have access to instance or class variables.")

device = Device()
device.displayName()

input_device = Device('Keyboard')
input_device.displayName()

device3 = device.device_overwrite()
device3.displayName()
device.static_method_example()