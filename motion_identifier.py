def convert_velocity(value, unit):
    if unit == "m/s":
        return value
    elif unit == "ft/s":
        return value * 0.3048
    elif unit == "km/s":
        return value * 1000
    elif unit == "mi/s":
        return value * 1609.344
    else:
        raise ValueError("The unit of velocity is unsupported. Please use m/s, ft/s, km/s, or mi/s instead.")
 

def convert_acceleration(value, unit):
    if unit == "m/s²":
        return value
    elif unit == "ft/s²":
        return value * 0.3048
    elif unit == "km/s²":
        return value * 1000
    elif unit == "mi/s²":
        return value * 1609.344
    else:
        raise ValueError("The unit of acceleration is unsupported.. Please use m/s², ft/s², km/s², or mi/s².")
 

def motion_type(v, a):
    if abs(v) < 1e-9:
        return "At Rest"
    elif v > 0 and abs(a) < 1e-9:
        return "Uniform Motion"
    elif v > 0 and a > 0:
        return "Accelerated Motion"
    elif v > 0 and a < 0:
        return "Decelerated Motion"
    else:
        return "Complex or non-standard motion"



v_value = float(input("Enter velocity value: "))

v_unit = input("Enter the unit of velocity (m/s, ft/s, km/s, mi/s): ")



a_value = float(input("Enter the value of acceleration: "))

a_unit = input("Enter the unit of acceleration (m/s², ft/s², km/s², mi/s²): ")



v_si = convert_velocity(v_value, v_unit)      
a_si = convert_acceleration(a_value, a_unit)  

 
motion = motion_type(v_si, a_si)              

print("\n--- Results ---")

print(f"Velocity = {v_si:.3f} m/s")

print(f"Acceleration = {a_si:.3f} m/s²")

print(f"Motion Type = {motion}")