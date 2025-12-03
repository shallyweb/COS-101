def speed():
    print("Formula: Speed = Distance / Time")
    d = float(input("Enter distance (m): "))
    t = float(input("Enter time (s): "))
    print("Speed =", d / t, "m/s")

def density():
    print("Formula: Density = Mass / Volume")
    m = float(input("Enter mass (kg): "))
    v = float(input("Enter volume (m^3): "))
    print("Density =", m / v, "kg/m^3")

def pressure():
    print("Formula: Pressure = Force / Area")
    f = float(input("Enter force (N): "))
    a = float(input("Enter area (m^2): "))
    print("Pressure =", f / a, "Pa")

def simple_force():
    print("Formula: Force = Mass * Acceleration")
    m = float(input("Enter mass (kg): "))
    a = float(input("Enter acceleration (m/s^2): "))
    print("Force =", m * a, "N")

def power():
    print("Formula: Power = Work / Time")
    w = float(input("Enter work done (J): "))
    t = float(input("Enter time (s): "))
    print("Power =", w / t, "W")

def main():
    print("choose a physics formula")
    print("a. Speed")
    print("b. Density")
    print("c. Pressure")
    print("d. Force")
    print("e. Power")

    choice = input("Choose an option: ")

    if choice == "a":
        speed()
    elif choice == "b":
        density()
    elif choice == "c":
        pressure()
    elif choice == "d":
        simple_force()
    elif choice == "e":
        power()
    else:
        print("Invalid")
        
main()