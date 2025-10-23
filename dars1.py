avtosalon={}

def mashina_qoshish(d: dict):
    l=len(d)
    nomi=input("Nomini kiriting=")
    rangi=input("Rangini kiriting=")
    narxi=input("Narxini kiriting=")
    tezligi=input("Tezligini kiriting=")
    davlati=input("Yilini kiriting=")
    d[l+1]={
        "nomi":nomi,
        "rangi":rangi,
        "narxi":narxi,
        "tezligi":tezligi,
        "davlati":davlati
    }
def mashinalar(d:dict):
    if len(d)==0:
        print("hali mashinalar yoq")
    else:
        print("Avtosalondagi mashinalar")
        for i,j in d.items():
            print(f"{i}) {j['nomi']}  Narxi: {j['narxi']}  Rangi: {j['rangi']} Tezligi: {j['tezligi']} Davlati {j['davlati']}")

def mashina_ochirish(d: dict):
    if len(d) == 0:
        print("Mashina yoq")
    else:
        mashinalar(d)
        tanlash = int(input("Mashina raqami:"))
        if tanlash in d:
            del d[tanlash]
            print("Mashina oвЂchirildi")
        else:
            print("O'chirilmadi ")

while True:
    print("1 Mashina qo'shish:")
    print("2 Mashinalarni ko'rish:")
    print("3 Mashinani o'chirish:")
    print("4 Chiqish:")

    tanlash=input('Menu tanlang: ')

    if tanlash=="1":
        mashina_qoshish(avtosalon)
    elif tanlash=='2':
        mashinalar(avtosalon)
    elif tanlash=="3":
        mashina_ochirish(avtosalon)
    elif tanlash=='4':
        print('Chiqib ketildi')
        break
    else:
        print("Bu menu mavjud emas")