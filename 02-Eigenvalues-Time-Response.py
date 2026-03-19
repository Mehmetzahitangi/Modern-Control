import numpy as np
import control as ct
import matplotlib.pyplot as plt


# x_dot = Ax + Bu

A = np.array([[0, 1],
              [-2, -3]])

B = np.array([[0],
              [5]])


# C matrisi => sadece 1. durumu (x1) gözlemlemek için [1, 0] seçmeliyiz
C = np.array([[1, 0]]) 
D = np.array([[0]])


# Sistem oluşturma
sys = ct.ss(A, B, C, D)

# Sistemin Karakter Analizi - EIGENVALUES

# A matrisinin özdeğerlerini ve özvektörlerini hesaplayalım
eigenvalues, eigenvectors = np.linalg.eig(A)

print("Sistemin Özdeğerleri (Kökleri): ")
print(eigenvalues) 

if all(eigenvalues < 0):
    print("Sonuç: Özdeğerler negatif olduğu için sistem KARARLIDIR (Stable).")
else:
    print("Sonuç: Sistem KARARSIZDIR (Unstable).")

# Zaman İçinde Simülasyon 


# Senaryo 1: Başlangıç Koşulu Tepkisi (Initial Condition Response). Sisteme dışarıdan girdi (u=0) vermiyoruz. 
# Sadece x1'i başlangıçta 1 konumundan bırakıyoruz (x0 = [1, 0])
t_init, y_init = ct.initial_response(sys, X0=[1, 0]) # X0 = initial state

# Senaryo 2: Basamak Girdisi Tepkisi (Step Response)
# Başlangıç 0 iken, sisteme dışarıdan u=1 değerinde sürekli bir kuvvet uyguluyoruz.
t_step, y_step = ct.step_response(sys)


plt.figure(figsize=(12, 5))

# İlk Grafik: Kendi Haline Bırakılan Sistem
plt.subplot(1, 2, 1)
plt.plot(t_init, y_init, 'b', linewidth=2)
plt.title('Başlangıç Koşulu Tepkisi (u=0, x0=[1,0])\n Özdeğerler sistemi sönümlüyor')
plt.xlabel('Zaman (s)')
plt.ylabel('Durum (x1)')
plt.grid(True)

# İkinci Grafik: Dışarıdan Kuvvet Uygulanan Sistem
plt.subplot(1, 2, 2)
plt.plot(t_step, y_step, 'r', linewidth=2)
plt.title('Birim Basamak Tepkisi (u=1, x0=[0,0])')
plt.xlabel('Zaman (s)')
plt.ylabel('Durum (x1)')
plt.grid(True)

plt.tight_layout()
plt.show()