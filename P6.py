# -*- coding: utf-8 -*-
import numpy as np
import matplotlib.pyplot as plt

def nTiO2(wl):
    n = (5.913+0.2441/(wl**2-0.0803))**.5
    return n

def nMgF2(wl):
    n = (1+0.27620+0.60967/(1-(0.08636/wl)**2)+0.0080/(1-(18.0/wl)**2)+2.14973/(1-(25.0/wl)**2))**.5
    return n

def nBK7(wl):
    n = (1+1.03961212/(1-0.00600069867/wl**2)+0.231792344/(1-0.0200179144/wl**2)+1.01046945/(1-103.560653/wl**2))**.5
    return n
#I create the functions that return the 3 refractive index

wl1 = np.linspace(0.43, 1.53, 1000)
wl2 = np.linspace(0.14, 7.5, 1000)
wl3 = np.linspace(0.3, 2.5, 1000)
#As the equations of the refractive index are defined in different ranges,
# I creare 3 different arrays

plt.figure(figsize=(12, 4))
plt.suptitle("Coeficients de refracció")
plt.subplot(131)
plt.grid(True)
plt.title("nTiO2")
plt.plot(wl1, nTiO2(wl1))
plt.xlabel("$\lambda(\mu m)$")
plt.ylabel("n")
plt.subplot(132)
plt.grid(True)
plt.title("nMgF2")
plt.plot(wl2, nMgF2(wl2))
plt.xlabel("$\lambda(\mu m)$")
plt.ylabel("n")
plt.tight_layout()
plt.subplot(133)
plt.grid(True)
plt.title("nBK7")
plt.plot(wl3, nBK7(wl3))
plt.xlabel("$\lambda(\mu m)$")
plt.ylabel("n")
plt.tight_layout()
#Plot the 3 refractive index

def M(wl, n, d):
    A = 2*np.pi*n*d/wl
    M = np.array([[np.cos(A), (1j/n)*np.sin(A)], [1j*n*np.sin(A), np.cos(A)]])
    return M
#I define the function that creates the matrix that characterizes each layer 
# of the multilayer system

wlr = 0.65
wl4 = np.linspace(0.45, 0.85, 1000)
d1 = wlr/(4*nTiO2(wlr))
d2 = wlr/(4*nMgF2(wlr))
#I choose my reference wavelength and a new array that belongs to the visible spectrum.
#Then i calculate the length of the different layers

M1 = M(wl4, nTiO2(wl4), d1)
M2 = M(wl4, nMgF2(wl4), d2)

def R(m1, m2, N, ns):
    MT = np.zeros((2, 2, 1000), dtype=complex)
    BC = np.zeros((2, 1, 1000), dtype=complex)
    B = np.zeros((1000), dtype=complex)
    C = np.zeros((1000), dtype=complex)

    for z in range (1000):
        MT[:, :, z] = np.linalg.matrix_power(np.dot(m1[:, :, z], m2[:, :, z]), N)
        BC[:, :, z] = np.dot(MT[:, :, z], np.array([[1], [ns]]))
        B[z] = BC[0, 0, z]
        C[z] = BC[1, 0, z]

    r = np.abs(((B - C)/(B + C)))**2
    return r
#I define the function that returns the reflectance of the multilayer system

plt.figure(figsize=(8, 4))
plt.suptitle("Transmitància i Reflectància")
plt.subplot(121)
plt.grid(True)
plt.title("n = 1.52")
plt.plot(wl4, R(M1, M2, 1, 1.53), label = "R")
plt.plot(wl4, 1 - R(M1, M2, 1, 1.53), label = "T")
plt.xlabel("$\lambda(\mu m)$")
plt.ylabel("T, R")
plt.legend(loc="upper right")
plt.subplot(122)
plt.grid(True)
plt.title("BK7")
plt.plot(wl4, R(M1, M2, 1, nBK7(wlr)), label = "R")
plt.plot(wl4, 1 - R(M1, M2, 1, nBK7(wlr)), label = "T")
plt.xlabel("$\lambda(\mu m)$")
plt.ylabel("T, R")
plt.legend(loc="upper right")
plt.tight_layout()
#Plot the 1 multilayer system

plt.figure(figsize=(4, 4))
plt.grid(True)
plt.title("5 multicapes")
plt.plot(wl4, R(M1, M2, 5, nBK7(wlr)), label = "R")
plt.plot(wl4, 1 - R(M1, M2, 5, nBK7(wlr)), label = "T")
plt.xlabel("$\lambda(\mu m)$")
plt.ylabel("T, R")
plt.legend(loc="upper right")
plt.tight_layout()
#Plot the 5 multilayer system