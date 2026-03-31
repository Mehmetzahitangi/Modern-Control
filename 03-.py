"""
Modern Control: Modal Analysis and Uncontrollability Simulation in State-Space

Simulating Uncontrollable Unstable Modes in Diagonal State-Space Form
"""

import numpy as np
import control as ct
import matplotlib.pyplot as plt

# Modlar (Diagonal Form)
A = np.array([[-2.0,  0.0],   # Mod 1: Uçağın ileri hızı (Özdeğer, -2, güvenli ve kararlı)
              [ 0.0,  0.5]])  # Mod 2: Kanat titreşimi (Özdeğer, +0.5. Tehlikeli ve kararsız)

# B Matrisi: TASARIM HATASININ OLDUĞU YER
B = np.array([[5.0],   # Otopilot, 1. Moda (hıza) 5 katı güçle harika etki ediyor.
              [0.0]])  # AMA 2. Moda (titreşime) fiziksel bağı KOPUK! (Wi^T * B = 0 durumu)

# Sensörler (C) her iki durumu da ekranda gösteriyor
C = np.array([[1.0, 1.0]]) 
D = np.array([[0.0]])


sys = ct.ss(A, B, C, D)

# Senaryo 1 : Otopilot devrede, titreşim başlıyor
t = np.linspace(0, 10, 500) # 10 saniyelik uçuş

# Uçak havada rüzgara denk geliyor, başlangıçta çok ufak (0.1 birim) bir titreşim başlıyor
# X0 = [Hız_durumu, Titreşim_durumu]
x0 = [0.0, 0.1]

# OTOPİLOT Kontrolden Çıkıyor 
# Titreşimi durdurmak için motorlara ve kanatçıklara "-10" gücünde ters kuvvet/fren veriliyor
u = np.ones_like(t) * -10.0

# Simülasyon (forced_response: hem başlangıç durumunu hem girdiyi hesaba katar)
response = ct.forced_response(sys, T=t, U=u, X0=x0)


t = response.time
y = response.outputs
x = response.states

#Sonuçlar
plt.figure(figsize=(10, 6))

# Mod 1 (Hız) Grafiği: Otopilot bu modu gayet iyi kontrol ediyor
plt.plot(t, x[0], 'b-', linewidth=2, label='Mod 1 (İleri Hız): Otopilot Kontrolünde')

# Mod 2 (Titreşim) Grafiği: Otopilot ne yaparsa yapsın bu mod patlıyor
plt.plot(t, x[1], 'r--', linewidth=3, label='Mod 2 (Titreşim): KONTROL EDİLEMEZ MOD (Wi^T*B=0)')

plt.title('Uçak Kazası Simülasyonu: Kontrol Edilemeyen Kararsız Mod')
plt.xlabel('Zaman (saniye)')
plt.ylabel('Modların Genliği (Fiziksel Durum)')
plt.axhline(0, color='black', linewidth=0.5)
plt.legend(loc='upper left')
plt.grid(True)
plt.show()