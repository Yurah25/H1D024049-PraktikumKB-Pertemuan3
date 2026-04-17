import numpy as np
import pandas as pd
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

kepuasan['Tidak Memuaskan'] = fuzz.trapmf(kepuasan.universe, [0, 0, 50, 75])
kepuasan['Kurang Memuaskan'] = fuzz.trimf(kepuasan.universe, [50, 100, 150])
kepuasan['Cukup Memuaskan'] = fuzz.trimf(kepuasan.universe, [150, 250, 325])
kepuasan['Memuaskan'] = fuzz.trimf(kepuasan.universe, [275, 325, 350])
kepuasan['Sangat Memuaskan'] = fuzz.trapmf(kepuasan.universe, [325, 350, 400, 400])

df_rules = pd.read_csv('81_fuzzy_rules.csv')
aturan_fuzzy = []

for index, row in df_rules.iterrows():
    val_info = str(row['Kejelasan Informasi']).strip().replace('\n', '')
    val_syarat = str(row['Kejelasan Persyaratan']).strip().replace('\n', '')
    val_petugas = str(row['Kemampuan Petugas']).strip().replace('\n', '')
    val_sarpras = str(row['Ketersediaan Sarpras']).strip().replace('\n', '')
    val_kepuasan = str(row['Kepuasan Pelayanan']).strip().replace('\n', '')
    
    antecedent = (info[val_info] & syarat[val_syarat] & petugas[val_petugas] & sarpras[val_sarpras])
    consequent = kepuasan[val_kepuasan]
    
    aturan_fuzzy.append(ctrl.Rule(antecedent, consequent))

pelayanan_ctrl = ctrl.ControlSystem(aturan_fuzzy)
simulasi_pelayanan = ctrl.ControlSystemSimulation(pelayanan_ctrl)

simulasi_pelayanan.input['Kejelasan Informasi'] = 80
simulasi_pelayanan.input['Kejelasan Persyaratan'] = 60
simulasi_pelayanan.input['Kemampuan Petugas'] = 50
simulasi_pelayanan.input['Ketersediaan Sarpras'] = 90

simulasi_pelayanan.compute()

print(f"Skor Tingkat Kepuasan Pelayanan : {simulasi_pelayanan.output['Kepuasan Pelayanan']:.2f}")