import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

barang = ctrl.Antecedent(np.arange(0, 101, 1), 'barang_terjual')
permintaan = ctrl.Antecedent(np.arange(0, 301, 1), 'permintaan')
harga = ctrl.Antecedent(np.arange(0, 100001, 1), 'harga_per_item')
profit = ctrl.Antecedent(np.arange(0, 4000001, 1), 'profit')
stok = ctrl.Consequent(np.arange(0, 1001, 1), 'stok_makanan')

barang['Rendah'] = fuzz.trapmf(barang.universe, [0, 0, 20, 40])
barang['Sedang'] = fuzz.trimf(barang.universe, [30, 50, 70])
barang['Tinggi'] = fuzz.trapmf(barang.universe, [50, 90, 100, 100])

permintaan['Rendah'] = fuzz.trapmf(permintaan.universe, [0, 0, 50, 100])
permintaan['Sedang'] = fuzz.trimf(permintaan.universe, [50, 150, 250])
permintaan['Tinggi'] = fuzz.trapmf(permintaan.universe, [200, 250, 300, 300])

harga['Murah'] = fuzz.trapmf(harga.universe, [0, 0, 20000, 40000])
harga['Sedang'] = fuzz.trimf(harga.universe, [30000, 50000, 70000])
harga['Mahal'] = fuzz.trapmf(harga.universe, [60000, 80000, 100000, 100000])

profit['Rendah'] = fuzz.trapmf(profit.universe, [0, 0, 1000000, 2000000])
profit['Sedang'] = fuzz.trimf(profit.universe, [1500000, 2500000, 3500000])
profit['Tinggi'] = fuzz.trapmf(profit.universe, [2500000, 3500000, 4000000, 4000000])

stok['Sedang'] = fuzz.trapmf(stok.universe, [0, 0, 400, 700])
stok['Banyak'] = fuzz.trapmf(stok.universe, [600, 900, 1000, 1000])

rule1 = ctrl.Rule(barang['Tinggi'] & permintaan['Tinggi'] & harga['Murah'] & profit['Tinggi'], stok['Banyak'])
rule2 = ctrl.Rule(barang['Tinggi'] & permintaan['Tinggi'] & harga['Murah'] & profit['Sedang'], stok['Sedang'])
rule3 = ctrl.Rule(barang['Tinggi'] & permintaan['Sedang'] & harga['Murah'] & profit['Sedang'], stok['Sedang'])
rule4 = ctrl.Rule(barang['Sedang'] & permintaan['Tinggi'] & harga['Murah'] & profit['Sedang'], stok['Sedang'])
rule5 = ctrl.Rule(barang['Sedang'] & permintaan['Tinggi'] & harga['Murah'] & profit['Tinggi'], stok['Banyak'])
rule6 = ctrl.Rule(barang['Rendah'] & permintaan['Rendah'] & harga['Sedang'] & profit['Sedang'], stok['Sedang'])

stok_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6])
prediksi_stok = ctrl.ControlSystemSimulation(stok_ctrl)

prediksi_stok.input['barang_terjual'] = 80
prediksi_stok.input['permintaan'] = 255
prediksi_stok.input['harga_per_item'] = 25000
prediksi_stok.input['profit'] = 3500000

prediksi_stok.compute()

hasil_stok = prediksi_stok.output['stok_makanan']
if hasil_stok <= 600:
    status_stok = "Sedang"
else:
    status_stok = "Banyak"

print("=== HASIL STUDI KASUS 1 ===")
print(f"Rekomendasi Jumlah Stok : {hasil_stok:.2f} unit")
print(f"Status Kategori Stok    : {status_stok}")