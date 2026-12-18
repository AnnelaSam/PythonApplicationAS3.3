
import random

# Mängijate punktid
mängija_punktid = 0
robot_punktid = 0

# Tulemuste loend
tulemused = []

print("=== KIVI, KÄÄRID, PABER ===")
mängija = input("Sisesta oma nimi: ")

valikud = ["kivi", "käärid", "paber"]

while mängija_punktid < 3 and robot_punktid < 3:

    print("\nVali: kivi, käärid või paber")
    valik = input("Sinu valik: ").lower()

    if valik not in valikud:
        print("Vale sisend! Proovi uuesti.")
        continue

    robot = random.choice(valikud)

    print("Sina valisid:", valik)
    print("Robot valis:", robot)

    if valik == robot:
        print("Viik!")

    elif (
        (valik == "kivi" and robot == "käärid") or
        (valik == "käärid" and robot == "paber") or
        (valik == "paber" and robot == "kivi")
    ):
        print(mängija, "võitis vooru!")
        mängija_punktid += 1

    else:
        print("Robot võitis vooru!")
        robot_punktid += 1

    # Salvestame tulemuse loendisse
    tulemused.append(
        [mängija, mängija_punktid, robot_punktid]
    )

    print("Seis:", mängija, mängija_punktid,
          "-", "Robot", robot_punktid)

# Mängu lõpptulemus
print("\n=== MÄNG LÕPPES ===")

if mängija_punktid == 3:
    print(mängija, "VÕITIS MÄNGU!")
else:
    print("ROBOT VÕITIS MÄNGU!")

print("\nTulemuste ajalugu:")

for tulemus in tulemused:
    print(tulemus[0], "-", tulemus[1],
          ":", tulemus[2])