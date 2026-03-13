import numpy as np
import matplotlib.pyplot as plt
import control as ct

# Fiziksel Parametreler
m = 1.0 # Kütle (kg) - Araç Ağırlığı 
k = 20.0 # Yay Sabiti (N/m) - Yay Sertliği
c = 2.0 # # Sönümleyici katsayısı (Ns/m) - Amortisör direnci

# State-Space Matrisleri
A = np.array([[0, 1],
              [-k/m, -c/m]])

B = np.array([[0],
              [1/m]])

C = np.array([[1, 0]]) # Sensörümüz sadece 1. durumu (pozisyonu) ölçüyor diye düşünelim 
D = np.array([[0]])

# Sistem Tanımlama
sys_identify = ct.ss(A, B, C, D)

# Simülasyon: Sisteme 1 Basamak (Step) Kuvveti Uygulayalım. Sisteme aniden 1 Newton'luk bir kuvvet verip sabit tutuyoruz yani.
t, y = ct.step_response(sys_identify)

# Sonuç Görselleştirme
plt.figure(figsize=(8, 5))
plt.plot(t, y, label='Pozisyon (x)', color='b', linewidth=2)
plt.title('Yay-Kütle-Damper Sistemi: Adım Tepkisi (Step Response)')
plt.xlabel('Zaman (saniye)')
plt.ylabel('Pozisyon (metre)')
plt.axhline(y=0.05, color='r', linestyle='--', label='Hedef Denge Noktası')
plt.grid(True)
plt.legend()
plt.show()