import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

info = ctrl.Antecedent(np.arange(0, 101, 1), 'Kejelasan Informasi')
syarat = ctrl.Antecedent(np.arange(0, 101, 1), 'Kejelasan Persyaratan')
petugas = ctrl.Antecedent(np.arange(0, 101, 1), 'Kemampuan Petugas')
sarpras = ctrl.Antecedent(np.arange(0, 101, 1), 'Ketersediaan Sarpras')

kepuasan = ctrl.Consequent(np.arange(0, 401, 1), 'Kepuasan Pelayanan')

labels_input = ['Tidak Memuaskan', 'Cukup Memuaskan', 'Memuaskan']

for var in [info, syarat, petugas, sarpras]:
    var[labels_input[0]] = fuzz.trapmf(var.universe, [0, 0, 60, 75])
    var[labels_input[1]] = fuzz.trimf(var.universe, [60, 75, 90])
    var[labels_input[2]] = fuzz.trapmf(var.universe, [75, 90, 100, 100])

kepuasan['Kurang Memuaskan'] = fuzz.trimf(kepuasan.universe, [50, 100, 150])
kepuasan['Cukup Memuaskan'] = fuzz.trimf(kepuasan.universe, [150, 250, 325])
kepuasan['Memuaskan'] = fuzz.trimf(kepuasan.universe, [275, 325, 350])
kepuasan['Sangat Memuaskan'] = fuzz.trapmf(kepuasan.universe, [325, 350, 400, 400])

aturan_fuzzy = []
bobot = {'Tidak Memuaskan': 0, 'Cukup Memuaskan': 1, 'Memuaskan': 2}

for i in labels_input:
    for s in labels_input:
        for p in labels_input:
            for r in labels_input:
                total = bobot[i] + bobot[s] + bobot[p] + bobot[r]
                
                if total == 0:
                    hasil = 'Kurang Memuaskan'
                elif 1 <= total <= 3:
                    hasil = 'Cukup Memuaskan'
                elif 4 <= total <= 5:
                    hasil = 'Memuaskan'
                else: 
                    hasil = 'Sangat Memuaskan'
                    
                aturan_fuzzy.append(ctrl.Rule(info[i] & syarat[s] & petugas[p] & sarpras[r], kepuasan[hasil]))

pelayanan_ctrl = ctrl.ControlSystem(aturan_fuzzy)
simulasi_pelayanan = ctrl.ControlSystemSimulation(pelayanan_ctrl)

simulasi_pelayanan.input['Kejelasan Informasi'] = 80
simulasi_pelayanan.input['Kejelasan Persyaratan'] = 60
simulasi_pelayanan.input['Kemampuan Petugas'] = 50
simulasi_pelayanan.input['Ketersediaan Sarpras'] = 90

simulasi_pelayanan.compute()

skor_akhir = simulasi_pelayanan.output['Kepuasan Pelayanan']

if skor_akhir <= 100:
    status_kepuasan = "Tidak Memuaskan"
elif 100 < skor_akhir <= 150:
    status_kepuasan = "Kurang Memuaskan"
elif 150 < skor_akhir <= 250:
    status_kepuasan = "Cukup Memuaskan"
elif 250 < skor_akhir <= 325:
    status_kepuasan = "Memuaskan"
else:
    status_kepuasan = "Sangat Memuaskan"

print("=== HASIL STUDI KASUS 2 ===")
print(f"Skor Tingkat Kepuasan : {skor_akhir:.2f}")
print(f"Kesimpulan Pelayanan  : {status_kepuasan}")