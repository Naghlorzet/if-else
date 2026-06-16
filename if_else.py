menu = input("masukkan daftar kelompok: ")

if menu == ".menu":
    print("""
╔════════════════════════════════════╗
║         DAFTAR KELOMPOK            ║
╠════════════════════════════════════╣
║ • Kelompok Sepak Bola              ║
║ • Kelompok IT                      ║
║ • Kelompok Pahlawan Indonesia      ║
║ • Kelompok Orang Terkaya Indonesia ║
║ • Kelompok Orang Terkaya Dunia     ║
╚════════════════════════════════════╝
""")

kelompok = input("Masukkan kelompok: ")

ada = False

if kelompok == "sepak bola":
    print("""
╔════════════════════════╗
║   KELOMPOK SEPAK BOLA  ║
╠════════════════════════╣
║ ⚽ Ronaldo             ║
║ ⚽ Ronaldinho          ║
║ ⚽ Neymar              ║
╚════════════════════════╝
""")

if kelompok == "IT":
    print("""
╔════════════════════════╗
║      KELOMPOK IT       ║
╠════════════════════════╣
║ 💻 Rafi                ║
║ 💻 Sul                 ║
║ 💻 Messi               ║
╚════════════════════════╝
""")

if kelompok == "pahlawan Indonesia":
    print("""
╔══════════════════════════════╗
║  PAHLAWAN INDONESIA          ║
╠══════════════════════════════╣
║ 🇮🇩 Mohammad Hatta            ║
║ 🇮🇩 Ki Hajar Dewantara        ║
║ 🇮🇩 Jenderal Sudirman         ║
╚══════════════════════════════╝
""")

if kelompok == "orang terkaya Indonesia":
    print("""
╔══════════════════════════════╗
║ ORANG TERKAYA INDONESIA      ║
╠══════════════════════════════╣
║ 💰 Prajogo Pangestu          ║
║ 💰 R. Budi Hartono           ║
║ 💰 Low Tuck Kwong            ║
╚══════════════════════════════╝
""")

if kelompok == "orang terkaya di dunia":
    print("""
╔══════════════════════════════╗
║   ORANG TERKAYA DUNIA        ║
╠══════════════════════════════╣
║ 🌎 Elon Musk                 ║
║ 🌎 Larry Page                ║
║ 🌎 Sergey Brin               ║
╚══════════════════════════════╝
""")

if ada == False:
    print("Mohon masukkan nama kelompok yang benar!")
print("Terima kasih atas kunjungan Anda!")
