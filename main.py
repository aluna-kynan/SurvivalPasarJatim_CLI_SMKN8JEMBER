from market import start_shopping

def main_menu():
    while True:
        print("""
=============================
   GAME PASAR TRADISIONAL JATIM
=============================
1. Mulai Game Belanja
2. Keluar
""")

        try:
            pilihan = input("Milih menu sek cak: ")
        except KeyboardInterrupt:
            # CTRL+C pas lagi milih menu
            print("\n\n❌ Programe wes mandek rek (CTRL + C).")
            print("Suwun yo wes dolanan rek 😆")
            return

        if pilihan == "1":
            try:
                start_shopping()
            except KeyboardInterrupt:
                # CTRL+C pas lagi belanja
                print("\n\n❌ Programe wes mandek rek (CTRL + C).")
                print("Suwun yo wes dolanan rek 😆")
                return

        elif pilihan == "2":
            print("Suwun yo wes dolanan, rek!")
            break

        else:
            print("Pilihanmu loh gak onok rek.\n")

if __name__ == "__main__":
    main_menu()
    # try:
    #     main_menu()
    # except KeyboardInterrupt:
    #     # Backup handler kalau ada error tak terduga
    #     print("\n\n❌ Programe wes mandek rek (CTRL + C).")
    #     print("Suwun yo wes dolanan rek 😆")
