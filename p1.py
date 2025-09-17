# 1. Variabel dan Tipe Data
a = 10              
b = 3.14            
c = ["apel", "jeruk", "mangga"]  

print("Tipe data a:", type(a))
print("Tipe data b:", type(b))
print("Tipe data c:", type(c))

# 2 List dan Manipulasi
print("\n--- List dan Manipulasi ---")
belanja = ["beras", "minyak", "telur"]

def tambah_item(lst, item):
    lst.append(item)

tambah_item(belanja, "gula")
tambah_item(belanja, "kopi")
for item in belanja:
    print(item)

# 3. Dictionary
print("\n--- Dictionary ---")
harga_belanja = {
    "beras": 12000,
    "minyak": 17000,
    "telur": 24000,
    "gula": 15000,
    "kopi": 20000
}

# Hitung total
total = sum(harga_belanja.values())
print("Daftar harga belanja:", harga_belanja)
print("Total belanja:", total)

# 4. Fungsi luas dan keliling persegi panjang
print("\n--- Fungsi ---")
def persegi_panjang(panjang, lebar):
    luas = panjang * lebar
    keliling = 2 * (panjang + lebar)
    return luas, keliling

luas, keliling = persegi_panjang(5, 3)
print(f"Luas = {luas}, Keliling = {keliling}")

# 5. Percabangan
print("\n--- Percabangan ---")
usia = int(input("Masukkan usia: "))

if usia <= 13:
    print("Anak")
elif 14 <= usia <= 24:
    print("Remaja")
elif 25 <= usia <= 49:
    print("Dewasa")
else:
    print("Lansia")
