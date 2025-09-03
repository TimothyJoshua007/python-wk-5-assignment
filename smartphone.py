# Parent Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"


# Child Class (Inheritance from Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        # calling parent constructor
        super().__init__(brand, model)
        self.storage = storage
        self.battery = battery

    # method
    def make_call(self, number):
        return f"Calling {number} from {self.brand} {self.model}..."

    # method
    def charge(self):
        return f"{self.brand} {self.model} is charging."

    # encapsulation example
    def phone_info(self):
        return f"{self.device_info()} with {self.storage}GB storage and {self.battery}mAh battery."


# Testing the class
phone1 = Smartphone("Samsung", "Galaxy S21", 128, 4000)
phone2 = Smartphone("Apple", "iPhone 14", 256, 3200)

print(phone1.make_call("+255123456789"))
print(phone2.charge())
print(phone1.phone_info())
