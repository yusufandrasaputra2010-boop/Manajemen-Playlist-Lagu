# ----------------------------- #
# -- Manajemen Playlist Lagu -- #
# ----------------------------- #
username_benar = "Ucup" #Ini untuk menyimpan username yang benar
password_benar = "2010" #Ini untuk menyimpan password yang benar

playlist = [] #Untuk simpanan daftar list lagu dalam playlist

# ------- Sistem Login ------- #
def login(): 
    print("=== Aplikasi Login Playlist ===")

    while True:
        user = input("Masukkan Username: ")
        pw = input("Masukkan Password: ")

        if user == username_benar and pw == password_benar:
            print("\nLogin berhasil!")
            break
        else:
            print("\nLogin gagal, sepertinya username dan password yang kamu masukkan salah, coba lagi!")

# ------------ Menu ------------ #
def menu():

    while True: 

        print("\n===== MENU PLAYLIST =====") # Daftar menu untuk sistem Crud playlist lagu
        print("1. Tambah Lagu")
        print("2. Lihat Playlist") 
        print("3. Edit Lagu")
        print("4. Hapus Lagu")
        print("5. Keluar")

        pilih = input("Pilih menu: ") # menyuruh pengguna memasukkan ilihan menu yang tersedia

        if pilih == "1":
            tambah_lagu()

        elif pilih == "2":
            lihat_playlist()

        elif pilih == "3":
            edit_lagu()

        elif pilih == "4":
            hapus_lagu()

        elif pilih == "5":
            print("Terima kasih telah menggunakan program.")
            break

        else:
            print("Menu tidak tersedia!")

# ----- Crud Menambahkan Lagu ----- #
def tambah_lagu():
    judul = input("Masukkan judul lagu: ")
    artis = input("Masukkan nama artis: ")

    lagu = {
        "judul": judul,
        "artis": artis
    }

    playlist.append(lagu)

    print("Lagu berhasil ditambahkan!")

# ---- Crud Lihat Playlist ---- #
def lihat_playlist():

    if len(playlist) == 0:
        print("Tidak ada lagu dalam playlist!")

    else:
        print("\n=== PLAYLIST LAGU ===")

        for i, lagu in enumerate(playlist, start=1):
            print(f"{i}. {lagu['judul']} - {lagu['artis']}")

# ------ Crud Edit Lagu ------ #
def edit_lagu():

    lihat_playlist()

    if len(playlist) > 0:

        nomor = int(input("Pilih nomor lagu: ")) - 1

        if nomor < len(playlist):

            judul = input("Masukkan judul baru: ")
            artis = input("Masukkan artis baru: ")

            playlist[nomor]["judul"] = judul
            playlist[nomor]["artis"] = artis

            print("Lagu berhasil diperbarui!")

# ----- Crud Hapus Lagu ----- #
def hapus_lagu():

    lihat_playlist()

    if len(playlist) > 0:

        nomor = int(input("Pilih nomor lagu yang dihapus: ")) - 1

        if nomor < len(playlist):

            playlist.pop(nomor)

            print("Lagu berhasil dihapus!")

# -------- Program Utama -------- #
login()
menu()

print("Program selesai.")

# def berfungsi membuat sistem fungsi baru
# while untuk perulangan