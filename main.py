import db

def register():
    print("\n============= REGISTER =============")
    username=input('username: ').strip()
    password=input('password: ').strip()
    confirm=input('confirm password: ').strip()

    if password!=confirm:
        print("\nParollar bir xil bo'lishi kerak\n")
        return
    
    if db.username_exists(username):
        print("\nusername takrorlanmasligi kerak\n")
        return
    
    db.create_user(username, password)
    print('\nRegistration successful!\n')

def login():
    print("\n============= LOGIN =============")
    username = input("username: ").strip()
    password = input("password: ").strip()

    if username=='admin' and password=='admin':
        admin_page()
        return
    
    if db.check_login(username, password):
        user_page()
    else:
        print("\nusername registerdan o'tgan bo'lishi kerak\n")

def user_page():
    while True:
        print("\n============= USER PAGE =============")
        print("1. Kitoblar ro'yxati")
        print("0. Chiqish -> Menu")
        choice = input("> ").strip()
 
        if choice == "1":
            list_books()
        elif choice == "0":
            break
        else:
            print("Noto'g'ri tanlov")

def admin_page():
    while True:
        print("\n============= ADMIN PAGE =============")
        print("1. Userlar ro'yxati")
        print("2. Kitob qo'shish")
        print("3. Kitoblar ro'yxati")
        print("4. Kitob o'chirish")
        print("0. Chiqish -> MENU")
        choice = input("> ").strip()
 
        if choice == "1":
            list_users()
        elif choice == "2":
            add_book()
        elif choice == "3":
            list_books()
        elif choice == "4":
            remove_book()
        elif choice == "0":
            break
        else:
            print("Noto'g'ri tanlov")

def list_users():
    users = db.get_all_users()
    print("\n--- Userlar ---")
    if not users:
        print("(bo'sh)")
    for u in users:
        print(f"- {u}")
    
def list_books():
    books = db.get_all_books()
    print("\n--- Kitoblar ---")
    if not books:
        print("(bo'sh)")
    for title, author, description in books:
        print(f"- {title} | {author} | {description}")

def add_book():
    print("\n--- Kitob qo'shish ---")
    title = input("title: ").strip()
    author = input("author: ").strip()
    description = input("description: ").strip()
    db.add_book(title, author, description)
    print("\nKitob qo'shildi!\n")

def remove_book():
    print("\n--- Kitob o'chirish ---")
    title = input("title: ").strip()
    if db.delete_book(title):
        print(f"\n'{title}' deleted\n")
    else:
        print("\nBunday kitob topilmadi\n")

def main_menu():
    while True:
        print("\n** MENU **")
        print("1. Register")
        print("2. Login")
        print("3. Chiqish - dastur to'xtadi")
        choice = input("> ").strip()
 
        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            print("Dastur to'xtadi. Xayr!")
            break
        else:
            print("Noto'g'ri tanlov")

if __name__ == "__main__":
    db.create_tables()
    main_menu()
 