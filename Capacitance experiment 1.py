   #%%
# -*- coding: utf-8 -*-
#RUN THE ENTIRE FILE!!!!!
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
cap_data=pd.read_csv("C:/Users/ns1925/OneDrive - Imperial College London/Lab python code/Data for Capacitcance experiment/CIR1_T2.CSV",skiprows=710)
#Row skips have been selected so as to remove the constant loading p.d
def exp_decay(t,V_0,tau):    # V(t)=V_0 e^(-t/tau)
 R=-t/tau
 return V_0*np.exp(R)

def weighted_mean(x,sigma):
    weights=1/sigma**2
    mean=np.sum(x*weights)/np.sum(weights)
    mean_unc=np.sqrt(1/np.sum(weights))
    return mean, mean_unc


C_array=[]
C_array_unc=[]

x_t=cap_data.iloc[:,0].to_numpy()
y_V=cap_data.iloc[:,1].to_numpy()
#print(x_t)
#Array of initial fit parameters:
V_guess=5
tau=10
p0=[V_guess,tau]
fit_params,fit_cov=curve_fit(exp_decay, x_t, y_V, p0=p0)
  
data_fit=exp_decay(x_t,*fit_params)

plt.plot(x_t,y_V)
plt.title('Trial 1')
plt.plot(x_t,data_fit)
res=y_V-data_fit
plt.show()
plt.plot(x_t,res)
plt.show()
tau_fit=fit_params[1]
tau_unc=np.sqrt(fit_cov[1,1])

R=9830 #ohms
R_unc=1
C=tau_fit/R
C_unc=np.sqrt(((tau_unc)/R)**2 + ((tau_fit*R_unc)/R**2)**2)

C_array.append(C)
C_array_unc.append(C_unc)

# C=tau/R

#%%
cap_data=pd.read_csv("C:/Users/ns1925/OneDrive - Imperial College London/Lab python code/Data for Capacitcance experiment/CIR1_T3.CSV",skiprows=2300)

x_t=cap_data.iloc[:,0].to_numpy()
y_V=cap_data.iloc[:,1].to_numpy()

#Array of initial fit parameters:
V_guess=5
tau=10
p0=[V_guess,tau]
fit_params,fit_cov=curve_fit(exp_decay, x_t, y_V, p0=p0)
  
data_fit=exp_decay(x_t,*fit_params)

plt.plot(x_t,y_V)
plt.title('Trial 2')
plt.plot(x_t,data_fit)
plt.show()
tau_fit=fit_params[1]
tau_unc=np.sqrt(fit_cov[1,1])

R=9830 #ohms
R_unc=1
C=tau_fit/R
C_unc=np.sqrt(((tau_unc)/R)**2 + ((tau_fit*R_unc)/R**2)**2)

C_array.append(C)
C_array_unc.append(C_unc)

#%%


cap_data=pd.read_csv("C:/Users/ns1925/OneDrive - Imperial College London/Lab python code/Data for Capacitcance experiment/CIR1_T4.CSV",skiprows=2000)


x_t=cap_data.iloc[:,0].to_numpy()
y_V=cap_data.iloc[:,1].to_numpy()

#Array of initial fit parameters:
V_guess=5
tau=10
p0=[V_guess,tau]
fit_params,fit_cov=curve_fit(exp_decay, x_t, y_V, p0=p0)
  
data_fit=exp_decay(x_t,*fit_params)

plt.plot(x_t,y_V)
plt.title('Trial 3')
plt.plot(x_t,data_fit)
plt.show()
tau_fit=fit_params[1]
tau_unc=np.sqrt(fit_cov[1,1])

R=9830 #ohms
R_unc=1
C=tau_fit/R
C_unc=np.sqrt(((tau_unc)/R)**2 + ((tau_fit*R_unc)/R**2)**2)

C_array.append(C)
C_array_unc.append(C_unc)

#%%


cap_data=pd.read_csv("C:/Users/ns1925/OneDrive - Imperial College London/Lab python code/Data for Capacitcance experiment/CIR1_T5.CSV",skiprows=2300)


x_t=cap_data.iloc[:,0].to_numpy()
y_V=cap_data.iloc[:,1].to_numpy()

#Array of initial fit parameters:
V_guess=5
tau=10
p0=[V_guess,tau]
fit_params,fit_cov=curve_fit(exp_decay, x_t, y_V, p0=p0)
  
data_fit=exp_decay(x_t,*fit_params)

plt.plot(x_t,y_V)
plt.title('Trial 4')
plt.plot(x_t,data_fit)
plt.show()
tau_fit=fit_params[1]
tau_unc=np.sqrt(fit_cov[1,1])

R=9830 #ohms
R_unc=1
C=tau_fit/R #farads
C_unc=np.sqrt(((tau_unc)/R)**2 + ((tau_fit*R_unc)/R**2)**2)

C_array.append(C)
C_array_unc.append(C_unc)


#%%
#1


cap_data=pd.read_csv("C:/Users/ns1925/OneDrive - Imperial College London/Lab python code/Data for Capacitcance experiment/CIR1_T6.CSV",skiprows=1530)

x_t=cap_data.iloc[:,0].to_numpy()
y_V=cap_data.iloc[:,1].to_numpy()

#Array of initial fit parameters:
V_guess=5
tau=10
p0=[V_guess,tau]
fit_params,fit_cov=curve_fit(exp_decay, x_t, y_V, p0=p0)
  
data_fit=exp_decay(x_t,*fit_params)

plt.plot(x_t,y_V)
plt.title('Trial 5')
plt.plot(x_t,data_fit)
plt.show()
tau_fit=fit_params[1]
tau_unc=np.sqrt(fit_cov[1,1])

R=9830 #ohms
R_unc=1
C=tau_fit/R
C_unc=np.sqrt(((tau_unc)/R)**2 + ((tau_fit*R_unc)/R**2)**2)

C_array.append(C)
C_array_unc.append(C_unc)

C_array = np.array(C_array, dtype=float)
C_array_unc = np.array(C_array_unc, dtype=float)
w_mean,w_unc=weighted_mean(C_array,C_array_unc)
print(f'The weighted mean of capacitance across the 5 trials is ({w_mean*(10**6):.0f}+-{w_unc*(10**6):.4f} microFarads)')
#1
