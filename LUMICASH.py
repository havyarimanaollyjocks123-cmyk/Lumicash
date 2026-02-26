#initialisation
balance = 0
pin = "0000" #kabangapar default

while True:
    print("Muhawe ikaze muri Lumicash")
    print("1.Kubika")
    print("2.Kubikura")
    print("3.Ubutunzi")
    print("4.Guhindura kabanga")
    print("0.kuvamwo")

    choix = input("Muhitemwo : ")

    
    #kubika
    if choix== "1":
        entre_pin = input("Mushiremwo kabanga yanyu : ")
        if entre_pin== pin:
            montant = float(input("Mushaka kubika angahe : "))
            balance += montant
            print("Ivyo mwakoze vyakunze")
        else:
            print("Igiharuro Kabanga Sico!")
    #kubikura
    elif choix== "2":
        entre_pin = input("Mushiremwo kabanga yanyu : ")
        if entre_pin== pin:
            montant = float(input("Mushaka kubikura angahe : "))
            if montant <= balance:
                balance -= montant
                print("vyo mwakoze vyakunze")
            else:
                print("Ubutunzi bwanyu ntibukwiye!mwongereze ubutunzi bwanyu")
        else:
            print("Igiharuro Kabanga Sico!")
    elif choix== "3":
        entre_pin = input("Mushiremwo kabanga yanyu :")
        if entre_pin== pin:
            print(f"Ubutunzi bwanyu ni {balance} ")
        else:
            print("Igiharuro Kabanga Sico!")
    #guhindura kabanga
    elif choix == "4":
        entre_pin = input("Mushiremwo igiharuro kabanga canyu")
        if entre_pin == pin:
            new_pin = input("Mushiremwo igiharuro kabanga mwifuza: ")
            pin = new_pin
            print("Igikorwa co guhindura igiharuro kabanga cagenze neza!")
        else:
            print("Igiharuro kabanga canyu sico!")
    #kuvamwo
    elif choix == "0":
        print("Mwakoze gukoresha servisi za Lumitel!naho ubutaha")
        break
    else:
        print("Ivyo mwakoze sivyo,mwemerewe guhitamwo hagati ya 0-4")
