# def tervita():
#     print("Tere tulemast!")

# tervita()
# # tervita()
# def tervita(nimi):
#     print("Tere,", nimi + "!")

# # tervita("Mari")
# # tervita("Juku")
# # def summa(a, b):
# #     return a + b

# tulemus = summa(2, 3)
# print(tulemus)              # 5
# # print(summa(10, 20) * 2)    # tulemust saab kohe kasutada
# def summa(a, b):
#     return a + b

# tulemus = summa(2, 3)
# print(tulemus)              # 5
# print(summa(10, 20) * 2)    # tulemust saab kohe kasutada
# def liida_tekst(a, b):
#     return a + b

# print(liida_tekst('Tere', ' maailm'))

# def ruut(x):
#     print(x * x)

# tulemus = ruut(4)
# print("Tulemus:", tulemus)
# def ruut(x):
#     return x * x

# tulemus = ruut(4)
# print("Tulemus:", tulemus)
# def summa_ja_korrutis(a, b):
#     s = a + b
#     k = a * b
#     return s, k

# summa, korrutis = summa_ja_korrutis(5, 4)
# print(summa)      # 9
# print(korrutis)   # 20
# def korruta(a, b):
#     return a * b

# x = int(input("Sisesta esimene arv: "))
# y = int(input("Sisesta teine arv: "))
# print("Korrutis on:", korruta(x, y))
def tervita(nimi="sõber", keel="et"):
    if keel == "en":
        return f"Hello, {nimi}!"
    return f"Tere, {nimi}!"

print(tervita())
print(tervita("Mari"))
print(tervita("Mari", "en"))
print(tervita(keel="en"))      # nimeline argument

