# -*- coding: utf-8 -*-
"""
Created on Tue Nov 25 13:28:59 2025

@author: ns1925
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
cap_data=pd.read_csv("C:/Users/ns1925/OneDrive - Imperial College London/Lab python code/Data for Capacitcance experiment/CIR1_T2.CSV",skiprows=710)

x_t=cap_data.iloc[:,0].to_numpy()
y_V=cap_data.iloc[:,1].to_numpy()
y_lnV=np.log(y_V)
plt.plot(x_t,y_lnV)
plt.show()




#%%

cap_data=pd.read_csv("C:/Users/ns1925/OneDrive - Imperial College London/Lab python code/Data for Capacitcance experiment/CIR1_T3.CSV",skiprows=2300)

x_t=cap_data.iloc[:,0].to_numpy()
y_V=cap_data.iloc[:,1].to_numpy()
y_lnV=np.log(y_V)
plt.plot(x_t,y_lnV)
plt.show()


#%%


cap_data=pd.read_csv("C:/Users/ns1925/OneDrive - Imperial College London/Lab python code/Data for Capacitcance experiment/CIR1_T4.CSV",skiprows=2000)

x_t=cap_data.iloc[:,0].to_numpy()
y_V=cap_data.iloc[:,1].to_numpy()
y_lnV=np.log(y_V)
plt.plot(x_t,y_lnV)
plt.show()

#%%

cap_data=pd.read_csv("C:/Users/ns1925/OneDrive - Imperial College London/Lab python code/Data for Capacitcance experiment/CIR1_T5.CSV",skiprows=2300)

x_t=cap_data.iloc[:,0].to_numpy()
y_V=cap_data.iloc[:,1].to_numpy()
y_lnV=np.log(y_V)
plt.plot(x_t,y_lnV)
plt.show()

#%%

cap_data=pd.read_csv("C:/Users/ns1925/OneDrive - Imperial College London/Lab python code/Data for Capacitcance experiment/CIR1_T6.CSV",skiprows=1530)

x_t=cap_data.iloc[:,0].to_numpy()
y_V=cap_data.iloc[:,1].to_numpy()
y_lnV=np.log(y_V)
plt.plot(x_t,y_lnV)
plt.show()





