class my_class(object):
    pass




def summa_ja_korrutis(a, b):
    s = a + b
    k = a * b
    return s, k

summa, korrutis = summa_ja_korrutis(5, 4)
print(summa)      # 9
print(korrutis)   # 20