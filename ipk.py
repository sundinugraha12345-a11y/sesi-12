def hitung_bobot(nilai_huruf):
    pemetaan = {'A': 4, 'B': 3, 'C': 2, 'D': 1, 'E': 0}
    return pemetaan.get(nilai_huruf.upper(), 0)

while True:
    try:
        jumlah_mahasiswa = int(input("Masukkan jumlah mahasiswa: "))
        if jumlah_mahasiswa > 0:
            break
        print("Jumlah mahasiswa harus lebih dari 0.")
    except ValueError:
        print("Masukkan angka yang valid.")

daftar_mahasiswa = []
total_ipk_kelas = 0

for i in range(jumlah_mahasiswa):
    print(f"\n==================================")
    nama = input(f"Nama mahasiswa ke-{i+1}: ")
    
    while True:
        try:
            jumlah_matkul = int(input("Jumlah mata kuliah: "))
            if jumlah_matkul > 0:
                break
            print("Jumlah mata kuliah harus lebih dari 0.")
        except ValueError:
            print("Masukkan angka yang valid.")
            
    total_bobot_sks = 0
    total_sks = 0
    
    for j in range(jumlah_matkul):
        print(f"\nMata kuliah {j+1}:")
        nama_matkul = input("Nama mata kuliah: ")
        
        while True:
            try:
                sks = int(input("SKS: "))
                if sks > 0:
                    break
                print("SKS harus lebih dari 0.")
            except ValueError:
                print("Masukkan angka yang valid.")
                
        while True:
            nilai_huruf = input("Nilai (A/B/C/D/E): ").upper()
            if nilai_huruf in ['A', 'B', 'C', 'D', 'E']:
                break
            print("Nilai tidak valid! Masukkan huruf A, B, C, D, atau E.")
            
        bobot = hitung_bobot(nilai_huruf)
        total_bobot_sks += (bobot * sks)
        total_sks += sks

    ipk = total_bobot_sks / total_sks if total_sks > 0 else 0
    daftar_mahasiswa.append({"nama": nama, "ipk": ipk})
    total_ipk_kelas += ipk

print(f"\n==================================")
print(f"          LAPORAN IPK             ")
print(f"==================================")

for mhs in daftar_mahasiswa:
    print(f"Nama: {mhs['nama']} | IPK: {mhs['ipk']:.2f}")

print(f"----------------------------------")
rata_rata_kelas = total_ipk_kelas / jumlah_mahasiswa if jumlah_mahasiswa > 0 else 0
print(f"Rata-rata IPK Kelas: {rata_rata_kelas:.2f}")
print(f"==================================")