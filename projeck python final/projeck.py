username_pengguna = "gilzz123"
password_sandi = "gilz123"
data_game = []

# ---------- LOGIN ----------
def login():
    print("=== LOGIN SISTEM ===")
    while True:
        pengguna = input("Nama pengguna: ")
        pw = input("Kata sandi: ")
        if pengguna == username_pengguna and pw == password_sandi:
            print("Login berhasil!\n")
            break
        else:
            print("Nama pengguna atau kata sandi salah!\n")

# ---------- BUAT ----------
def tambah_data():
    nama = input("Nama player: ")
    level = input("Level: ")
    game = {
        "nama": nama,
        "level": level
    }
    data_game.append(game)
    print("Data berhasil ditambahkan!")

# ---------- LIHAT ----------
def lihat_data():
    if len(data_game) == 0:
        print("Belum ada data.")
    else:
        print("\n=== DATA GAME ===")
        for i, g in enumerate(data_game, start=1):
            print(f"{i}. {g['nama']} - {g['level']}")

# ---------- EDIT ----------
def edit_data():
    lihat_data()
    if len(data_game) > 0:
        nomor = int(input("Pilih nomor data: ")) - 1
        if nomor < len(data_game):
            nama = input("Nama baru: ")
            level = input("Level baru: ")
            data_game[nomor]["nama"] = nama
            data_game[nomor]["level"] = level
            print("Data berhasil diperbarui!")

# ---------- HAPUS ----------
def hapus_data():
    lihat_data()
    if len(data_game) > 0:
        nomor = int(input("Pilih nomor yang dihapus: ")) - 1
        if nomor < len(data_game):
            data_game.pop(nomor)
            print("Data berhasil dihapus!")

# ---------- MENU ----------
def menu():
    while True:
        print("\n===== MENU UTAMA =====")
        print("1. Tambah Data")
        print("2. Lihat Data")
        print("3. Edit Data")
        print("4. Hapus Data")
        print("5. Logout / Keluar")
        pilihan = input("Pilih menu: ")
        
        if pilihan == "1":
            tambah_data()
        elif pilihan == "2":
            lihat_data()
        elif pilihan == "3":
            edit_data()
        elif pilihan == "4":
            hapus_data()
        elif pilihan == "5":
            print("Logout berhasil.")
            break
        else:
            print("Menu tidak tersedia!")

# ---------- PROGRAM UTAMA ----------
login()
menu()
print("==Program selesai==")