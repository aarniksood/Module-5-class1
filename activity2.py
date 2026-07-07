# create class
class vehicle:
    
    # create init method
    def __init__(self, max_speed, mileage):
        
        # bind the arguments
        self.max_speed = max_speed
        self.mileage = mileage
        
# Object creation
modelX = vehicle(240, 18)
modelZ = vehicle(350, 30)

# access the variables inside init method
print("Model1 max speed", modelX.max_speed)
print("Model1 mileage", modelX.mileage)
print("Model2 max speed", modelZ.max_speed)
print("Model2 mileage", modelZ.mileage)