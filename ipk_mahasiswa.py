#Program Menghitung IPK Mahasiswa
def nilai_ke_angka(nilai):
    konversi = {
        'A' : 4.0,
        'B' : 3.0,
        'C' : 2.0,
        'D' : 1.0,
        'E' : 0.0
    }
    return  konversi.get(nilai.upper(), 0)

#Input Jumlah Mahasiswa
jumlah_mahasiswa = int(input("Masukan jumlah mahasiswa: "))
data_mahasiswa = []
for i in range(jumlah_mahasiswa):
    print(f"\nNama mahasiswa ke-{i+1}: ", end="") 
    nama = input()

    jumlah_matkul = int(input("Masukan jumlah matkul: "))
    total_sks = 0
    total_nilai = 0.0
    
    for j in range(jumlah_matkul):
        print(f"Nama matkul {j+1}: ", end="")
        nama_matkul = input()
        
        sks = int(input("SKS:"))
        nilai = input("Nilai: ")
        
        angka = nilai_ke_angka(nilai)
        total_sks += sks
        total_nilai += angka * sks
        
    ipk = total_nilai / total_sks if total_sks > 0 else 0
    data_mahasiswa.append({
        'nama': nama,
        'ipk': ipk
    })    
    
#Output IPK Mahasiswa
    print("\n=== IPK Mahasiswa ===")
    for mhs in data_mahasiswa:
        print(f"{mhs['nama']}: {mhs['ipk']:.2f}")
        
#Menghitung rata-rata IPK
total_ipk = sum(mhs['ipk'] for mhs in data_mahasiswa) 
rata_rata = total_ipk / jumlah_mahasiswa if jumlah_mahasiswa > 0 else 0 
print(f"\nRata-rata IPK: {rata_rata:.2f}")