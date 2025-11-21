import random
from pedagang import pedagang_list, kata_sopan, kata_kasar
from data import items

def evaluasi_toko(mood_key):
    if mood_key == "seneng":
        return "🌟 Toko iki tergolong MURAH! Awakmu diladeni apik."
    elif mood_key in ["kesel", "mangkel"]:
        return "⚖️ Toko iki hargane STANDAR, lumayan aman."
    else:
        return "💸 Toko iki NIPU rek! Nggetok harga pol!"

def hitung_harga(harga_base, mood):
    # mood tinggi → harga turun sedikit
    return max(1000, harga_base + (1000 * (1 - mood)))

def start_shopping():
    uang = 50000
    print("\n🛒 Sampeyan dikongkon ibu belonjo ndek Pasar Blauran – Surabaya!")
    print(f"💵 Duwek mu: {uang}\n")

    daftar = list(items.keys())

    for barang in daftar:
        harga = items[barang]
        print(f"\n📌 Barang: {barang.capitalize()} | Rego target: {harga}\n")

        # Pilih pedagang
        pedagang_names = list(pedagang_list.keys())
        for i, p in enumerate(pedagang_names, 1):
            print(f"{i}. Toko {p}")

        try:
            pilih = int(input("Milih toko sek cak: "))
            pedagang = pedagang_names[pilih - 1]
        except:
            print("Pilihanmu salah cak → otomatis ndek toko pertama.")
            pedagang = pedagang_names[0]

        data = pedagang_list[pedagang]
        print(f"\nAwakmu mlebu neng Toko {pedagang}...\n")

        # MOOD
        mood = 0

        for line in data["dialog"]:
            print(f"{pedagang}: {line}")
            user = input("Sampeyan: ").lower()

            if any(k in user for k in kata_sopan):
                mood += 1
            if any(k in user for k in kata_kasar):
                mood -= 1

        # peluang reaksi tambahan
        if random.random() < 0.3:
            print(f"{pedagang}: {random.choice(data['reaksi'])}")

        # mood final
        # MOOD FINAL FIX — versimu yang paling akurat
        if mood >= 2:
            mood_key = "seneng"
        elif mood == 1:
            mood_key = "seneng"
        elif mood == 0:
            mood_key = "kesel"
        elif mood == -1:
            mood_key = "mangkel"
        else:  # mood <= -2
            mood_key = "ngamuk"

        print(f"\n{pedagang}: {data['mood_akhir'][mood_key]}\n")

        # ===============================
        # SISTEM TEBAK MOOD (kayak versi 1)
        # ===============================
        tebak = input("Menurutmu mood baku sektas opo? (ngamuk/kesel/seneng/mangkel): ").lower()
        if tebak == mood_key:
            print("🎉 Bener rek! Awakmu peka men wong e!")
        else:
            print(f"❌ Salah rek… mood asline: {mood_key}")

        # ===============================
        # STATUS TOKO MU / MAHAL / NIPU
        # ===============================
        print(evaluasi_toko(mood_key))

        # Hitung harga akhir
        harga_akhir = hitung_harga(harga, mood)

        print(f"\n💰 Rego Akhir: {harga_akhir}")
        uang -= harga_akhir
        print(f"💵 Sisa duwek mu: {uang}\n")

        if uang <= 0:
            print("❌ Duwek mu entek rek! Kapok moleh mu diserampang sandal karo ibu mu cak!☠️")
            break

    print("\n🎉 Yey, belonjomu wes mari rek!")
