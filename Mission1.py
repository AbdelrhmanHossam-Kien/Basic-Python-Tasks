import random

posture = random.choice(["sitting", "standing"])
direction = random.choice(["left", "right", "facing"])
distance = random.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print(f"Start State -> Posture: {posture}, Direction: {direction}, Distance:{distance}")

def stages(posture,direction,distance):
    if posture == "sitting":
        print("Nexus stands up")
    if direction == "left" or direction == "right":
        print("Nexus turns towards the door")
    while distance > 0 :
        print(f"Nexus moving ... {distance} steps left")
        distance-=1
    
stages(posture,direction,distance)