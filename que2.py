
from abc import ABC ,abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass
    @abstractmethod
    def stop(self):
        pass
    @abstractmethod
    def fuel_type(self):
        pass

class Car(Vehicle):
    def car_started(self):
        print("car_started with petrol")

class Bike(Car):
    def bike_started(self):
        print("bike started")

class Tesla(Bike):
    def tesla_started(self):
        print("electric")


s=Tesla()
s.bike_started()
s.car_started()
s.tesla_started()
