# 🚁 Smart Drone Obstacle Avoidance System 

# Input sensor values
front = float(input("Enter FRONT distance (meters): "))
left = float(input("Enter LEFT distance (meters): "))
right = float(input("Enter RIGHT distance (meters): "))

# Drone parameters
base_thrust = 10  # base thrust value
safe_distance = 3

print("\n--- DRONE STATUS ---")

# 🧠 Decision Making
if front >= safe_distance:
    print("✅ Path is clear.")
    direction = "FORWARD"
else:
    print("⚠️ Obstacle detected ahead!")

    if left > right and left > safe_distance:
        direction = "LEFT"
    elif right > left and right > safe_distance:
        direction = "RIGHT"
    else:
        direction = "HOVER"

# 🚀 Thrust Calculation
if direction == "FORWARD":
    thrust = base_thrust + 5
elif direction in ["LEFT", "RIGHT"]:
    thrust = base_thrust + 2
else:
    thrust = base_thrust - 3

# 🚨 Emergency Logic
if front < 1:
    print("🚨 EMERGENCY! Too close to obstacle!")
    print("🛑 Initiating Emergency Landing...")
    thrust = 0
    direction = "LAND"

# 📊 Final Output
print(f"Direction Decision: {direction}")
print(f"Calculated Thrust: {thrust} units")