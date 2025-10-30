print("car egine status checker")
print("..............\n")
      
engine_temp = float(input("Enter engine temperature (°C): "))
oil_level = float(input("Enter oil level (liters): "))
battery_voltage = float(input("Enter battery voltage (volts): "))

print("\Checking egine status...\n")

# Analyze engine temperature
if engine_temp < 70:
    print("Engine Temperature: LOW — allow the car to warm up.")
elif 70 <= engine_temp <= 100:
    print("Engine Temperature: NORMAL.")
else:
    print("Engine Temperature: HIGH — stop the car and check the cooling system.")

# Analyze oil level
if oil_level < 2:
    print("Oil Level: LOW — add more engine oil.")
elif 2 <= oil_level <= 4:
    print("Oil Level: GOOD.")
else:
    print("Oil Level: TOO HIGH — reduce to recommended level.")

# Analyze battery voltage
if battery_voltage < 12:
    print("Battery Voltage: LOW — check your battery or alternator.")
elif 12 <= battery_voltage <= 14.5:
    print("Battery Voltage: NORMAL.")
else:
    print("Battery Voltage: TOO HIGH — possible charging system issue.")

print("\nEngine check complete. Drive safely!")
