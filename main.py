expenses = []

def show_menu():
    print("="*35)
    print("     PERSONAL EXPENSE TRACKER")
    print("="*35)
    print("1. Tambah Pengeluaran")
    print("2. Lihat Pengeluaran")
    print("3. Total Pengeluaran")
    print("4. Cari Pengeluaran")
    print("5. Hapus Pengeluaran")
    print("6. Keluar")
    print("="*35)
    
def add_expense():
    nama = input("Nama: ")
    nominal = int(input("Nominal: "))
    kategori = input("Kategori: ")
    
    expense = {
        "nama": nama,
        "nominal": nominal,
        "kategori": kategori
    }
    expenses.append(expense)
    
    print("Data berhasil dibuat")
    print(expense)
    
def view_expense():
    if not expenses:
        print("Tidak ada data")
        
    else:
        for index, expense in enumerate(expenses, start=1):
            print (f"{index}.")
            print (f"Nama     :{expense['nama']}")
            print (f"Nominal  :{expense['nominal']}")
            print (f"Kategori :{expense['kategori']}")
            
while True:
    show_menu()
    
    choice = input("Pilih menu: ")
   
    
    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expense()
    elif choice == "6":
        print("Terima kasih telah menggunakan Expense Tracker.")
        break
    
    else:
        print(f"Menu {choice} belum tersedia.\n")
        

