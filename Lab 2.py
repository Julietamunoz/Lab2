# Function 1: Calculate the height of the ball after time t
# This function should take the initial height h0 and time as inputs, and return
def calculate_height(h0, t):
    g=9.8 # Acceleration due to gravity in m/s^2
    height=h0 - 0.5 * g * t**2
    return round(height) # Round to one decimal place or precision

# Funtion 2: Calculate the distance traveled by the car
# This function should take the time t as input and return the distance travelled by
def calculate_car_distance(t):
        speed = 20 # Speed of the car in meters per second
        distance = speed * t
        return distance

if __name__ == '__main__':
        h0= float(input("Enter a initial height in m: "))
        t= float(input("Enter the time elapsed(in seconds):"))
        time_for_car=float(input("Enter the time(in seconds):"))
        print(f"The height of the ball at the initial height of {h0} meters and at {t} second(s) is {(calculate_height(h0,t))} meters")
        print(f"The car distance at the speed 20 m/s and at {time_for_car} second(s) is {(calculate_car_distance(time_for_car))} meters")


        print(calculate_height(50, 3)) # 50 - 0.5 * 9.8 * 3^2 = 5.9 meters
        print(calculate_car_distance(1)) # 20 * 1= 20 meters
        print(calculate_car_distance(2)) # 20 * 3= 60 meters 