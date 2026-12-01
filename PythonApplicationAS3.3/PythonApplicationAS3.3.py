#     *** Arvu numbrid ***

# Sisesta täisarv => tere
# See ei ole täisarv
# Sisesta täisarv => 4.5
# See ei ole täisarv
# Sisesta täisarv => 2026
# Arvus on 4 numbrit
# Numbrite summa: 10

# print("*** Arvu numbrid ***")
# print()
# while True:
#     try:
#         arv = abs int(input("Sisesta täisarv => tere "))
#         break
#     except ValueError:
#     print("See ei ole täisarv")
# if arv = 0:
#     print("Nulliga pole mõtet midagi teha")
# else:
#     kogus = 0
#     summa == 0
#     b = arv
#     while b > 0:
#         number = b % 10
#         summa =+ number
#         kogus += 1
#     b = b // 10
#     print("Arvus on", kogus "numbrit")
#     print("Numbrite summa:", summa)


# print("*** Arvu numbrid ***")
# print()
# while True:
#     try:
#         arv = abs((int(input("Sisesta täisarv => "))))
#         break
#     except ValueError:
#       print("See ei ole täisarv")
#       if arv == 0:
#         print("Nulliga pole mõtet midagi teha")
# else:
#     kogus == 0
#     summa == 0
#     b = arv
#     while b > 0:
#         number = b % 10
#         summa += number
#         kogus += 1
#     b = b // 10
#     print("Arvus on", kogus "numbrit")
#     print("Numbrite summa:", summa)

#     print("*** Arvu numbrid ***')
# print()

while True:
    try:
        arv = abs(int(input("Sisesta täisarv => ")))
        break
    except ValueError:
        print("See ei ole täisarv")
if arv == 0:
    print("Nulliga pole mõtet midagi teha")
else:
    kogus = 0
    summa = 0
    b = arv
    while b > 0:
        number = b % 10
        summa += number
        kogus += 1
    b = b // 10
    print("Arvus on", kogus, "numbrit")
    print("Numbrite summa:", summa)