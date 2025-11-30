# -*- coding: utf-8 -*-
"""
Created on Sat Nov 29 20:55:15 2025

@author: jjt25
"""
import numpy as np
import pandas as pd
#mean: row 22
#std: row 23
#C1: column 3
#C2: column 5
#phase: column 7
unc_C_data = np.zeros(12)
C_data = np.zeros(12)
R = 6730
unc_R = 0.05 * R
frequency = np.zeros(12)
#%%
#THIS CODE BLOCK IS ONLY FOR CAPACITANCE CALCULATION
for i in range(12):
    def data(i):
        return np.loadtxt(f"C:/Users/jjt25/OneDrive - Imperial College London/Lab/Lab report/Data/CIR3_{i+1}.CSV", skiprows = 21, usecols= (2, 4, 6),  delimiter = ',', max_rows = 2)
    #I skipped all the irrelevant rows and only made it read in the mean and std rows. I also restricted it to read the columns we're interested in
    #The read in data should only mean + std of contain channel 1, channel 2 and phase (in this order)
    def V_in(i):
        return data(i)[0, 0]
    def unc_V_in(i):
        return data(i)[1, 0]
    def V_out(i):
        return data(i)[0, 1]
    def unc_V_out(i):
        return data(i)[1, 1]
    def phase(i):
        return data(i)[0, 2] * np.pi/180
    def unc_phase(i):
        return data(i)[1, 2] * np.pi/180
#here the phase is in degrees, we need to convert to radians since that is what np.sin operates in
#also when calculating uncertainties, we also need to use radians to propagate them
    def f(i):
        return np.piecewise(i, [i<3, 3<=i<6, 6<=i<9, 9<=i<12], [25000, 50000, 75000, 100000])
#since we used different frequencies for different trials I defined a piecewise function for f
    frequency[i] = f(i)
    def C(i):
        return (1/(2 * np.pi * f(i))) * (V_in(i) * np.sin(phase(i)))/(V_out(i) * R) - 2e-11
    #This is the function to calculate capacitance. Note that you need to subtract 20 pF at the end to account for the oscilloscope's capacitance
    C_data[i] = C(i)
    

C_data

 
#Capacitance values:
#array([5.61925134e-10, 5.58966414e-10, 5.60354589e-10, 5.53025167e-10,
       #5.52102232e-10, 5.52906468e-10, 5.45544953e-10, 5.45286753e-10,
       #5.45304562e-10, 5.35010815e-10, 5.35270498e-10, 5.35197720e-10]) 
#eh looks quite right, all in the mid 500 pF range
#%%
#THIS CODE BLOCK IS FOR UNCERTAINTY CALCULATION
for i in range(12):
    def unc_C(i):
        return np.sqrt((C(i) * unc_phase(i)/np.tan(phase(i)))**2 + ((C(i)/R) * unc_R)**2 )
    #here I neglected the uncertainty in the voltages and frequency. Feel free to ask me about this line tmr
    unc_C_data[i] = unc_C(i)
    #uncertainty values:
        #array([2.92358695e-11, 2.91456491e-11, 2.92383922e-11, 2.79439400e-11,
        #       2.79390885e-11, 2.79346774e-11, 2.74688774e-11, 2.74507102e-11,
        #       2.74656649e-11, 2.69094434e-11, 2.69276354e-11, 2.69450786e-11])
#makes sense, since last week I calculated around 27 pF. Here we have around 27-29 pF uncertainty for all trials

mean_C, mean_unc_C = np.mean(C_data), np.mean(unc_C_data)
mean_C, mean_unc_C
#(5.484079420032563e-10, 2.7883752216697063e-11)
#548 +/- 28 pF