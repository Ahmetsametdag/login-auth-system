from auth import register, login, change_password, delete_account

while True:
    print("\n=== Login Auth System ===")
    print("1. Kayıt Ol")
    print("2. Giriş Yap")
    print("3. Şifre Değiştir")
    print("4. Hesap Sil")
    print("5. Çıkış")

    choice = input("Seçiminiz: ")

    if choice == "1":
        register()

    elif choice == "2":
        login()

    elif choice == "3":
        change_password()

    elif choice == "4":
        delete_account()

    elif choice == "5":
        print("Program sonlandırıldı.")
        break

    else:
        print("Geçersiz seçim! Lütfen tekrar deneyin.")

