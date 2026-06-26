from database import load_users, save_users


def find_user(username, users):
    for user in users:
        if user["username"] == username:
            return user
    return None


def register():
    users = load_users()

    username = input("Kullanıcı adı: ")

    if find_user(username, users):
        print("Kullanıcı zaten mevcut.")
        return

    password = input("Şifre: ")

    new_user = {
        "username": username,
        "password": password
    }

    users.append(new_user)
    save_users(users)

    print("Kayıt başarılı.")


def login():
    users = load_users()

    username = input("Kullanıcı adı:")
    password = input("şifre:")

    user = find_user(username,users)

    if user is None:
        print("Kullanıcı bulunamadı.")
        return
    if user["password"] == password:
        print("Giriş başarılı.")
    else:
        print("Şifre yanlış.")

def change_password():
    users = load_users()

    username = input("Kullanıcı adınızı giriniz: ")
    password = input("Mevcut şifrenizi giriniz: ")

    user = find_user(username, users)

    if user is None:
        print("Kullanıcı bulunamadı.")
        return

    if user["password"] == password:
        new_password = input("Yeni şifrenizi giriniz: ")
        user["password"] = new_password
        save_users(users)
        print("Şifre başarıyla değiştirildi.")
    else:
        print("Mevcut şifre yanlış.")




def delete_account():
    users = load_users()

    username = input("Kullanıcı adınızı giriniz: ")
    password = input("Şifrenizi giriniz: ")

    user = find_user(username, users)

    if user is None:
        print("Kullanıcı bulunamadı.")
        return

    if user["password"] == password:
        users.remove(user)
        save_users(users)
        print("Hesap başarıyla silindi.")
    else:
        print("Girilen şifre yanlış.")

