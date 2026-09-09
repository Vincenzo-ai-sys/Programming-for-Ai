density = input("Enter density: ")
emergency = input("Emergency vehicle? (yes/no): ")

# if/elif is appropriate because we are checking one condition at a time.

if density == "low":
    time = 20
elif density == "medium":
    time = 40
elif density == "high":
    time = 60
else:
    print("Invalid density")
    time = 0

if time != 0:
    if emergency == "yes":
        print("Emergency override: route receives immediate green.")
    else:
        print("Green light time:", time, "seconds")