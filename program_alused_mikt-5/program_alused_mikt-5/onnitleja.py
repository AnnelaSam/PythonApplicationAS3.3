
import random
import smtplib
from email.messages import EmailMessage
saajad=["sk.sofia.kozevikova@gmail.com"]
soovid=["Palju õnne!"]

#1osa Andmed ja nende kogumine

def kogu_soovid()->list:
    """Funktsioon küsib, mitu soovi lisada, ja lisab soovid tsüklis loendisse soovid"""
    while true:
        try:
            arv=int(input("Mitu soovi soovid lisada? "))
            break
        except ValueError:
            print("Palun sisesta soov: ")
    for i in range(arv):
        soov = input("Sisesta soov: ")
        soovid.append(soov)

    return soovid

def kogu_saajad()->list:
    """funktsion küsib, mitu saajat lisada, ja lisab saajad tsüklis loendisse saajad"""
    arv = int(input("Mitu saajat soovid lisada?"))
    
    for i in range(arv):
        aadress = input("Sisesta e-posti aadress: ")

        if "@" in aadress:
            saajad.append(aadress)
        else:
            print("Vale e-posti aadress!")

    return saajad

#2osa Õnnistluste koostamine

def genereeri_juhuslik_soov(soovid:list)->str:
    """funktsioon valib juhusliku soovi loendist soovid ja tagastab selle"""
    if len(soovide_list) == 0:
        raise ValueError("Soove ei ole lisatud")
    return random.choice(soovide_list)

    
    return soov

def kosta_onnitlused(valitud_saajad=None)->list:
    """funktsioon koostab õnnitlused valitud saajatele. kui argument on None, kasuta kõiki aadresse loendist saajad. 
    Iga saaja jaoks tee sõne kujul "saaja@mail.ee: soov". Tagasta õnnitluste loend."""
    if valitud_saajad is None:
        valitud_saajad = saajad
    onnitlused = []
    
    for saaja in valitud_saajad:
        soov=genereeri_juhuslik_soov(soovid)
        tekst = saaja + ": " + soovonnitlused.append(tekst)

    return onnitlused

#3osa e-kirja saatmine
def saada_kiri(saaja, sisu):
    """Saadab saajale e-kirja. Tagastab True, kui kiri läks teele, muidu False."""
    saatja = "sk.sofia.kozevnikova@gmail.com"
    parool = input("Sisesta rakenduse parool: ")                     # rakenduse parool – ÄRA pane seda GitHubi!
    kiri = EmailMessage()
    kiri["Subject"] = "Häid jõule!"
    kiri["From"] = saatja
    kiri["To"] = saaja
    kiri.set_content(sisu)
    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 587) as server:
            server.login(saatja, parool)
            server.send_message(kiri)
        return True
    except (smtplib.SMTPException, OSError) as viga:
        print("Kirja ei saanud saata:", viga)
        return False

