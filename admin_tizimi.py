#Kitaplar ha'm bahasi
kitap_atlari = ["Besh bolali yigitcha", "Python asoslari", "Oq kema"]
kitap_bahalari = [6, 12, 8]

#Admin parol
parol = "dokon777"
urinis = 5

durispa = False

#Menu 
menu = ["Kitaplar", "Kitap qosiw", "Bahasin o'zgertiw", "Kitapti o'shiriw", "Shigiw"]

#-------------------- Func --------------------
def parol_tekseriw():
    """Parolni soraydi ha'm tekseredi. Duris bolsa durispa = True,
    qate bolsa urinis 1 ewge kemeyedi, neshe qalganini shigaradi."""
    global urinis, durispa
    
    while True:
        tekseriw = input("Parol kiriting: ")
        urinis -= 1
        
        if parol == tekseriw:
            durispa = True
            menu_korsetiw()
            break
        else:

            if urinis > 0 and not durispa:
                print(f"Sizde {urinis} urinis qaldi.")
            else:
                print("Kiriw bloklandi.")
                break

def menu_korsetiw():
    print("\n========== ADMIN PANEL ==========\n")
    san = 1
    for i in menu:
        print(f"{san}. {i}")
        san += 1
    global durispa
    while True:
        
        try:
            tanlaw = int(input("\n\nTanlan': "))
        except ValueError:
            print("Tek san 1-5 ke shekem")
            continue

        if tanlaw == 1:
            kitaplardi_korsetiw()
        elif tanlaw == 2:
            kitap_qosiw()
        elif tanlaw == 3:
            baha_ozgertiw()
        elif tanlaw == 4:
            kitap_oshiriw()
        elif tanlaw == 5:
            durispa = False
            print("Xosh!")
            break
        elif tanlaw == 0:
            print("\n========== ADMIN PANEL ==========\n")
            san = 1
            for i in menu:
                print(f"{san}. {i}")
                san += 1
        else:
            print("Bunda buyriq joq")

    
            



def kitaplardi_korsetiw():
    """Harbir kitap atin ha'm bahasin dollirda shiqaradi.
    Kitap qalmagan bolsa "Dukanda kitap joq" deydi."""

    global kitap_bahalari
    if not kitap_atlari:
        print("Dukanda kitap joq")
        return

    print("\n\n| Kitab |          Ati           |   Bahasi   |")
    print("|_______|________________________|____________|")
    for i in range(len(kitap_atlari)):
        ati = kitap_atlari[i]
        baha = kitap_bahalari[i]
        san = i + 1
        print(f"|  📕   |{ati:<24}| {baha:>6}$    |")

    print("\n0. Menu qaytw")


def kitap_qosiw():
    """Jan'a kitap Atin ha'm bahasin soraydi. Kitapti royxatqa qosadi
    ha'm "Kitap qosildi!" deydi. Kitap aldinnan bar bolsa "Bul kitap bar" deydi."""

    ati = input("Kitap atin kiritin': ").strip()

    if ati in kitap_atlari:
        print("Bul kitap bar")

        print("\n\n0. Menu ga qaytiw")
        return

    try:
        bahasi_kir = int(input("Bahasin kiritin': "))
    except ValueError:
        print("Bahani san menen kiritin'!")
        return

    kitap_atlari.append(ati)
    kitap_bahalari.append(bahasi_kir)
    print("Kitap qosildi!")
    
    print("\n\n0. Menu ga qaytiw")

def baha_ozgertiw():
    """Kitap ati  ha'm jan'a bahani soraydi. Kitap bar bolsa bahasin jan'alaydi
    ha'm "Bahasi o'zgerdi!" deydi, joq bolsa "Bunday kitap joq" deydi."""
    ati = input("Kitap atin kiritin': ").strip()

    if ati in kitap_atlari:
        try:
            baha_kir = int(input(f"{ati} kitabi ushin jan'a baha kiritin': "))
        except ValueError:
            print("Bahani san menen kiritin'!")
            return
        
        indeks = kitap_atlari.index(ati)
        kitap_bahalari[indeks] = baha_kir
        print("Bahasi o'zgerdi!")

        print("\n\n0. Menu ga qaytiw")
    else:
        print("Bunday kitap joq.")

        print("\n\n0. Menu ga qaytiw")


def kitap_oshiriw():
    """Kitap atin soraydi. Kitap bar bolsa oni royxattan o'shiredi
    ha'm "Kitap o'shirildi!" deydi, joq bolsa "Bunday kitap joq" deydi."""
    ati = input("Kitap atin kiritin': ").strip()

    if ati in kitap_atlari:
        indeks = kitap_atlari.index(ati)
        kitap_atlari.pop(indeks)
        kitap_bahalari.pop(indeks)


        print("Kitap o'shirildi!")

        print("\n\n0. Menu ga qaytiw")
    else:
        print("Bunday kitap joq")

        print("\n\n0. Menu ga qaytiw")



def boshqarish_tizimi():
    """Basli funksiya: parolni tekseredi ha'm menu di while bilan takrorlaydi."""
    parol_tekseriw()
#==============================================


boshqarish_tizimi()
