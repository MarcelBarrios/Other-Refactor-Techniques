# Kami Bigdely
# Move Field
#
# REFACTORED:
# 1. Moved the 'tpms' attribute from the 'Car' class to the 'Wheel' class.
# 2. Updated 'Wheel.__init__' to accept a 'tpms' object.
# 3. Updated 'Car.__init__' to remove the 'tpms_di' parameter.
# 4. Rewrote 'Wheel.install_tire' and 'Wheel.read_tire_pressure' to
#    use their own 'self.tpms' attribute.
# 5. Updated the main script to inject the TPMS objects into each Wheel
#    before creating the Car.
# 6. Fixed a bug in 'install_tire' where 'get_serial_number' was not
#    being called as a function.

import math

class Car:
    # 'tpms_di' has been removed from the constructor
    def __init__(self, engine, wheels, cabin, fuel_tank):
        self.engine = engine
        self.wheels = wheels
        # Set wheels' car reference into each wheel.
        for w in wheels:
            w.set_car(self)
            
        self.cabin = cabin
        self.fuel_tank = fuel_tank

    
class Wheel:
    # Updated __init__ to accept wheel_location and its corresponding tpms
    def __init__(self, wheel_location, tpms, car=None):
        self.car = car
        self.wheel_location = wheel_location
        # 'tpms' is now an attribute of Wheel
        self.tpms = tpms

    def install_tire(self):
        print('remove old tube.')
        # Rewritten to use the Wheel's own tpms attribute
        # Also fixed the bug: added () to call the method
        print('cleaned tpms: ', 
              self.tpms.get_serial_number(), 
              '.')
        print('installed new tube.')        
        
    def read_tire_pressure(self):
        # Rewritten to use the Wheel's own tpms attribute
        return self.tpms.get_pressure()
    
    def set_car(self, car):
        self.car = car


class Tpms:
    """Tire Pressure Monitoring System.
    """
    def __init__(self, serial_number):
        self.serial_number = serial_number
        self.sensor_transmit_range = 300 # [feet]
        self.sensor_pressure_range = (8,300) # [PSI]
        self.battery_life = 6 # [year]
        
    def get_pressure(self):
        # Simulating a pressure reading
        return 32
    
    def get_serial_number(self):
        return self.serial_number
    
class Engine:
    def __init__(self):
        pass
    
class FuelTank:
    def __init__(self):
        pass
    
class Cabin:
    def __init__(self):
        pass    
    

# --- Main script, updated to reflect the new structure ---

engine = Engine()
cabin = Cabin()
fuel_tank = FuelTank()

# 1. Create the Tpms objects, using the location as a key
tpms_di = {
    'front-right': Tpms(983408543),
    'front-left': Tpms(4343083),
    'back-right': Tpms(23654835),
    'back-left': Tpms(3498857)  
}

# 2. Create the Wheel objects, injecting the correct TPMS object into each
wheels = [
    Wheel('front-right', tpms_di['front-right']),
    Wheel('front-left', tpms_di['front-left']),
    Wheel('back-right', tpms_di['back-right']),
    Wheel('back-left', tpms_di['back-left'])
]

# 3. Create the Car. It no longer needs the tpms_di.
my_car = Car(engine, wheels, cabin, fuel_tank)

# --- Example of new methods in action ---
print(f"Reading pressure from {my_car.wheels[0].wheel_location} wheel:")
pressure = my_car.wheels[0].read_tire_pressure()
print(f"Pressure: {pressure} PSI")

print(f"\nInstalling tire on {my_car.wheels[1].wheel_location} wheel:")
my_car.wheels[1].install_tire()