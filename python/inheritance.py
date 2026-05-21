from Methods import Device

class Printer(Device):
    type = 'Thermal Printer'

    def __init__(self, name, type='USB Printer'):
        super().__init__(name)
        self.type = type
    
    def printDocument(self, document):
        print(f"Printing document: {document} on {self.type}")
    
    @classmethod
    def printDocument(cls, document):
        print(f"Class method printing document: {document} on {cls.type}")

printer = Printer('Office Printer')
printer.displayName()
printer.printDocument("Annual Report") #Class method will override instance method
print(printer.__sizeof__())