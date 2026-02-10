
def traffic_decision(light,pedestrian):
    if light== "red":
        return "Stop!"
    elif light == "yellow":
        if pedestrian == "yes":
            return "Slow down and come to a complete stop"
        else:
            return "Slow down!"
    elif light == "green":
        if pedestrian == "yes":
            return "Stop! and wait for the pedestrians to cross"
        else:
            return "Move!"
    else:
        return "Wrong colour!"

simulation = 0

while True:
    colour = input("What is the colour of the traffic light(red/yellow/green):").lower().strip()
    if colour == "exit":
        print("Simulation ended")
        break
    simulation += 1
    pedestrians = input("Are there pedestrians?:(yes/no)").lower().strip()
    time = input("What is the time(24hrs for eg.(14:30))")
    location = input("What is you location").title()
    decision=traffic_decision(colour,pedestrians)
    print("\n--- Decision Report ---")
    print(f"Location: {location}.")
    print(f"Time: {time}.")
    print(f"Action: {decision}\nStay Safe")
    print("-----------------------\n")

print(f"A total of {simulation} simulations were recorded today.")
