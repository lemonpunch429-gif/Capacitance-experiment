# -*- coding: utf-8 -*-
"""
Created on Thu Nov 27 09:45:25 2025

@author: Jeffrey
"""

# -*- coding: utf-8 -*-
"""
Created on Thu Nov 20 10:58:56 2025

@author: Jeffrey
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
C_data = np.zeros(15)
unc_C_data = np.zeros(15)
#%%
for i in range (5):
    def time(i):
        return np.loadtxt(f"C:/Users/jjt25/OneDrive - Imperial College London/Lab/Lab Report/Data/CIR2_{i+1}.CSV", skiprows = 1, delimiter = ',', unpack = True)[0]
    def voltage(i):
        return np.loadtxt(f"C:/Users/jjt25/OneDrive - Imperial College London/Lab/Lab Report/Data/CIR2_{i+1}.CSV", skiprows = 1, delimiter = ',', unpack = True)[1]
    def actual_time(i):
        return time(i) - time(i)[0]

    def exp_fit(t, V, tau):
        return V * np.exp(-t/tau)

    guess_V = 5
    guess_tau = 0.00001 
    p0 = [guess_V, guess_tau]
    def po(i):
        return curve_fit(exp_fit, actual_time(i), voltage(i), p0 = p0)[0]
    def cov(i):
        return curve_fit(exp_fit, actual_time(i), voltage(i), p0 = p0)[1]
    plt.plot(actual_time(i), voltage(i), 'o', label = 'Scope signal')
    plt.plot(actual_time(i), exp_fit(actual_time(i), po(i)[0], po(i)[1]), label = 'Curve fit')
    plt.title(f"Trial {i+1} of 100000 Ohm resistor")
    plt.xlabel("time")
    plt.ylabel("Voltage")
    plt.legend()
    plt.show()
    def tau(i):
        return po(i)[1]
    def unc_tau(i):
        return np.sqrt(cov(i)[1,1])
    R = 98990
    unc_R = 0.05 * R


    def C(i):
        return tau(i)/R
    def unc_C(i):
        return (tau(i)/(R) ** 2) * unc_R
    C_data[i] = C(i)
    unc_C_data[i] = unc_C(i)
#%%
C_data, unc_C_data
#%%
for i in range (4):
    def time(i):
        return np.loadtxt(f"C:/Users/jjt25/OneDrive - Imperial College London/Lab/Lab Report/Data/CIR2_{i+6}.CSV", skiprows = 1, delimiter = ',', unpack = True)[0]
    def voltage(i):
        return np.loadtxt(f"C:/Users/jjt25/OneDrive - Imperial College London/Lab/Lab Report/Data/CIR2_{i+6}.CSV", skiprows = 1, delimiter = ',', unpack = True)[1]
    def actual_time(i):
        return time(i) - time(i)[0]

    def exp_fit(t, V, tau):
        return V * np.exp(-t/tau)

    guess_V = 5
    guess_tau = 0.00001 
    p0 = [guess_V, guess_tau]
    def po(i):
        return curve_fit(exp_fit, actual_time(i), voltage(i), p0 = p0)[0]
    def cov(i):
        return curve_fit(exp_fit, actual_time(i), voltage(i), p0 = p0)[1]
    plt.plot(actual_time(i), voltage(i), 'o', label = 'Scope signal')
    plt.plot(actual_time(i), exp_fit(actual_time(i), po(i)[0], po(i)[1]), label = 'Curve fit')
    plt.xlabel("Time (s)")
    plt.ylabel("Voltage (V)")
    plt.title(f"Tr")
    plt.legend()
    plt.show()
    def tau(i):
        return po(i)[1]
    def unc_tau(i):
        return np.sqrt(cov(i)[1,1])
    R = 9895
    unc_R = 0.05 * R


    def C(i):
        return tau(i)/R
    def unc_C(i):
        return (tau(i)/(R) ** 2) * unc_R
    C_data[i+5] = C(i)
    unc_C_data[i+5] = unc_C(i)
#%%
time_10, voltage_10 = np.loadtxt("C:/Users/jjt25/OneDrive - Imperial College London/Lab/Lab Report/Data/CIR2_10.CSV", skiprows = 5000, delimiter = ',', unpack = True, max_rows = 35000)

actual_time_10 = time_10 - time_10[0]

def exp_fit(t, V, tau):
    return V * np.exp(-t/tau)
R = 9895
unc_R = 0.05 * R
guess_V = 5
guess_tau = 0.00001 
p0 = [guess_V, guess_tau]
po10, cov10 = curve_fit(exp_fit, actual_time_10, voltage_10, p0 = p0)
plt.plot(actual_time_10, voltage_10, 'o')
plt.plot(actual_time_10, exp_fit(actual_time_10, po10[0], po10[1]))
plt.show()
tau10 = po10[1]
unc_tau10 = np.sqrt(cov10[1,1])
C10 = tau10/R
unc_C10 = (tau10/(R) ** 2) * unc_R
C_data[9] = C10
unc_C_data[9] = unc_C10
#%%
time_11, voltage_11 = np.loadtxt("C:/Users/jjt25/OneDrive - Imperial College London/Lab/Lab Report/Data/CIR2_11.CSV", skiprows = 15000, delimiter = ',', unpack = True, max_rows = 35000)


actual_time_11 = time_11 - time_11[0]

def exp_fit(t, V, tau):
    return V * np.exp(-t/tau)
R = 6730
unc_R = 0.05 * R
guess_V = 5
guess_tau = 0.00001 
p0 = [guess_V, guess_tau]
po11, cov11 = curve_fit(exp_fit, actual_time_11, voltage_11, p0 = p0)
plt.plot(actual_time_11, voltage_11, 'o')
plt.plot(actual_time_11, exp_fit(actual_time_11, po11[0], po11[1]))
plt.show()
tau11 = po11[1]
unc_tau11 = np.sqrt(cov11[1,1])
C11 = tau11/R
unc_C11 = (tau11/(R) ** 2) * unc_R
C_data[10] = C11
unc_C_data[10] = unc_C11
#%%
time_12, voltage_12 = np.loadtxt("C:/Users/jjt25/OneDrive - Imperial College London/Lab/Lab Report/Data/CIR2_12.CSV", skiprows = 15000, delimiter = ',', unpack = True, max_rows = 35000)


actual_time_12 = time_12 - time_12[0]

def exp_fit(t, V, tau):
    return V * np.exp(-t/tau)
R = 6730
unc_R = 0.05 * R
guess_V = 5
guess_tau = 0.00001 
p0 = [guess_V, guess_tau]
po12, cov12 = curve_fit(exp_fit, actual_time_12, voltage_12, p0 = p0)
plt.plot(actual_time_12, voltage_12, 'o')
plt.plot(actual_time_12, exp_fit(actual_time_12, po12[0], po12[1]))
plt.show()
tau12 = po12[1]
unc_tau12 = np.sqrt(cov12[1,1])
C12 = tau12/R
unc_C12 = (tau12/(R) ** 2) * unc_R
C_data[11] = C12
unc_C_data[11] = unc_C12
#%%
for i in range (3):
    def time(i):
        return np.loadtxt(f"C:/Users/jjt25/OneDrive - Imperial College London/Lab/Lab Report/Data/CIR2_{i+13}.CSV", skiprows = 1, delimiter = ',', unpack = True)[0]
    def voltage(i):
        return np.loadtxt(f"C:/Users/jjt25/OneDrive - Imperial College London/Lab/Lab Report/Data/CIR2_{i+13}.CSV", skiprows = 1, delimiter = ',', unpack = True)[1]
    def actual_time(i):
        return time(i) - time(i)[0]

    def exp_fit(t, V, tau):
        return V * np.exp(-t/tau)

    guess_V = 5
    guess_tau = 0.00001 
    p0 = [guess_V, guess_tau]
    def po(i):
        return curve_fit(exp_fit, actual_time(i), voltage(i), p0 = p0)[0]
    def cov(i):
        return curve_fit(exp_fit, actual_time(i), voltage(i), p0 = p0)[1]
    plt.plot(actual_time(i), voltage(i), 'o')
    plt.plot(actual_time(i), exp_fit(actual_time(i), po(i)[0], po(i)[1]))
    plt.show()
    def tau(i):
        return po(i)[1]
    def unc_tau(i):
        return np.sqrt(cov(i)[1,1])
    R = 6730
    unc_R = 0.05 * R


    def C(i):
        return tau(i)/R
    def unc_C(i):
        return (tau(i)/(R) ** 2) * unc_R
    C_data[i+12] = C(i)
    unc_C_data[i+12] = unc_C(i)
#%%
C_data, unc_C_data
#(array([5.51883570e-10, 5.53618743e-10, 5.53525155e-10, 5.53656423e-10,
#        5.56101088e-10, 6.10660025e-10, 6.06535600e-10, 6.09067389e-10,
#        6.07749552e-10, 6.16306613e-10, 6.10137901e-10, 6.27411951e-10,
#        6.03160742e-10, 6.05177857e-10, 6.05985654e-10]),
#array([2.75941785e-11, 2.76809372e-11, 2.76762578e-11, 2.76828211e-11,
#        2.78050544e-11, 3.05330013e-11, 3.03267800e-11, 3.04533695e-11,
#        3.03874776e-11, 3.08153306e-11, 3.05068951e-11, 3.13705975e-11,
#        3.01580371e-11, 3.02588929e-11, 3.02992827e-11]))
#np.mean(C_data), np.std(C_data) = (5.913985509091825e-10, 2.718178345377026e-11)
#np.mean(unc_C_data) = 2.956992754545913e-11
2.718178345377026e-11 + 2.956992754545913e-11
#5.675171099922939e-11
#592 +/- 57 pF

def weighted_mean(x, sigma):
    weight = 1/sigma**2
    mean = np.sum(x * weight)/np.sum(weight)
    mean_unc = np.sqrt(1/np.sum(weight))
    return mean, mean_unc
weighted_mean(C_data, unc_C_data)
#548 +/- 8 pF for experiment 3
#%%
C_data = np.array([5.51883570e-10, 5.53618743e-10, 5.53525155e-10, 5.53656423e-10,
        5.56101088e-10, 6.10660025e-10, 6.06535600e-10, 6.09067389e-10,
        6.07749552e-10, 6.16306613e-10, 6.10137901e-10, 6.27411951e-10,
        6.03160742e-10, 6.05177857e-10, 6.05985654e-10])
unc_C_data = np.array([2.75941785e-11, 2.76809372e-11, 2.76762578e-11, 2.76828211e-11,
       2.78050544e-11, 3.05330013e-11, 3.03267800e-11, 3.04533695e-11,
        3.03874776e-11, 3.08153306e-11, 3.05068951e-11, 3.13705975e-11,
        3.01580371e-11, 3.02588929e-11, 3.02992827e-11])
weighted_mean(C_data, unc_C_data)
#589 +/- 8 pF for experiment 2