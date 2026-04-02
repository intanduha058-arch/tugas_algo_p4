#input
TotalDetik = int(input("masukan TotalDetik  :"))

#proses
hari = TotalDetik // 86400
SisaHari = TotalDetik % 86400

jam = SisaHari // 3600
sisajam = SisaHari % 3600

menit = sisajam // 60
detik = sisajam % 60

#output
print("hasil konversi ", TotalDetik, "Detik adalah,",hari, "hari,", jam, "Jam,", menit, "menit,", detik, "Detik,")