import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

suhu = ctrl.Antecedent(np.arange(0, 41, 1), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan')
kipas = ctrl.Consequent(np.arange(0, 101, 1), 'kipas')

# Suhu
suhu['dingin'] = fuzz.trimf(suhu.universe, [0, 0, 20])
suhu['normal'] = fuzz.trimf(suhu.universe, [10, 20, 30])
suhu['panas'] = fuzz.trimf(suhu.universe, [20, 40, 40])

# Kelembapan
kelembapan['kering'] = fuzz.trimf(kelembapan.universe, [0, 0, 50])
kelembapan['normal'] = fuzz.trimf(kelembapan.universe, [25, 50, 75])
kelembapan['lembap'] = fuzz.trimf(kelembapan.universe, [50, 100, 100])

# Output Kipas
kipas['lambat'] = fuzz.trimf(kipas.universe, [0, 0, 50])
kipas['sedang'] = fuzz.trimf(kipas.universe, [25, 50, 75])
kipas['cepat'] = fuzz.trimf(kipas.universe, [50, 100, 100])

rule1 = ctrl.Rule(suhu['dingin'] & kelembapan['kering'], kipas['lambat'])
rule2 = ctrl.Rule(suhu['normal'] & kelembapan['normal'], kipas['sedang'])
rule3 = ctrl.Rule(suhu['panas'] & kelembapan['lembap'], kipas['cepat'])
rule4 = ctrl.Rule(suhu['panas'] & kelembapan['kering'], kipas['sedang'])
rule5 = ctrl.Rule(suhu['dingin'] & kelembapan['lembap'], kipas['sedang'])

kipas_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5])
simulasi = ctrl.ControlSystemSimulation(kipas_ctrl)

suhu_input = float(input("Masukkan suhu (0-40 °C): "))
kelembapan_input = float(input("Masukkan kelembapan (0-100 %): "))

# Validasi input
if suhu_input < 0 or suhu_input > 40:
    print("Suhu harus antara 0 - 40")
    exit()

if kelembapan_input < 0 or kelembapan_input > 100:
    print("Kelembapan harus antara 0 - 100")
    exit()

simulasi.input['suhu'] = suhu_input
simulasi.input['kelembapan'] = kelembapan_input

simulasi.compute()

print("\n=== HASIL ===")
print("Suhu:", suhu_input)
print("Kelembapan:", kelembapan_input)
print("Kecepatan kipas:", simulasi.output['kipas'])

# Visualisasi
kipas.view(sim=simulasi)