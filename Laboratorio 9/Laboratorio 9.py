import numpy as np
import matplotlib.pyplot as plt 
import pandas as pd
from pathlib import Path

archivo_excel = Path(__file__).resolve().parent / "Laboratorio 9.xlsx"
df = pd.read_excel(archivo_excel, sheet_name="Momento de Inercia", header=0, index_col=0)

r0=0.0325
g=9.774
h=0.62
inc_regla=0.0005
inc_t=0.001
inc_m=0.001

m_armazon=df.iloc[1,3]
m_disco=df.iloc[2,3]
m_anillo=df.iloc[3,3]
m_cilindro1=df.iloc[4,3]
m_cilindro2=df.iloc[5,3]
h=df.iloc[6,3]
m_colgante=df.iloc[4,6:11].values
m_colgante=np.array(m_colgante,dtype=float)

t1=df.iloc[5,6:11].values
t2=df.iloc[12,6:11].values
t3=df.iloc[19,6:11].values
t4=df.iloc[26,6:11].values
t5=df.iloc[33,6:11].values
t6=df.iloc[40,6:11].values
t7=df.iloc[47,6:11].values
t8=df.iloc[54,6:11].values
t9=df.iloc[61,6:11].values

t1=np.array(t1,dtype=float)
t2=np.array(t2,dtype=float)
t3=np.array(t3,dtype=float)
t4=np.array(t4,dtype=float)
t5=np.array(t5,dtype=float)
t6=np.array(t6,dtype=float)
t7=np.array(t7,dtype=float)
t8=np.array(t8,dtype=float)
t9=np.array(t9,dtype=float)


def incertidumbres(caso):
    if caso==1:
        nombre="Armazón"
        t=t1
        masa=m_armazon
    if caso==2:
        nombre="Armazón y disco"
        t=t2
        masa=m_armazon+m_disco
    if caso==3:
        nombre="Armazón, disco y anillo"
        t=t3
        masa=m_armazon+m_disco+m_anillo
    if caso==4:
        nombre="Un cilindro en el centro"
        t=t4
        masa=m_armazon+m_anillo+m_disco+m_cilindro1
    if caso==5:
        nombre="Un cilindro en el extremo"
        t=t5
        masa=m_armazon+m_anillo+m_disco+m_cilindro1
    if caso==6:
        nombre="Dos cilindros juntos en el centro"
        t=t6
        masa=m_armazon+m_anillo+m_disco+m_cilindro1+m_cilindro2
    if caso==7:
        nombre="Dos cilindros opuestos"
        t=t7
        masa=m_armazon+m_anillo+m_disco+m_cilindro1+m_cilindro2
    if caso==8:
        nombre="Dos cilindros extremos"
        t=t8
        masa=m_armazon+m_anillo+m_disco+m_cilindro1+m_cilindro2
    if caso==9:
        nombre="Un cilindro en el centro, un cilindro en el extremo"
        t=t9
        masa=m_armazon+m_anillo+m_disco+m_cilindro1+m_cilindro2

    a=(2*h)/(t**2)
    alpha=a/r0
    T=m_colgante*(g-a)
    omega=alpha*t
    Torque=T*r0
    L=masa*omega*(r0**2)
    I=(masa*(r0**2))*(g/a - 1)
    I_teorico=Torque/alpha

    # Incertidumbres

    # Aceleración

    dadh=2/(t**2)
    dadt=(-4*h)/(t**3)
    inc_a=np.sqrt((dadh*inc_regla)**2+(dadt*inc_t)**2)

    # Aceleración angular

    dalphada=1/r0
    dalphadr=-a/(r0**2)
    inc_alpha=np.sqrt((dalphada*inc_a)**2+(dalphadr*inc_regla)**2)

    # Tensión

    dTdm=g-a
    dTda=-masa
    inc_T=np.sqrt((dTdm*inc_m)**2+(dTda*inc_a)**2)

    # Omega

    domegadalpha=t
    domegadt=alpha
    inc_omega=np.sqrt((domegadalpha*inc_alpha)**2+(domegadt*inc_t)**2)

    # Torque

    dTorquedT=r0
    dTorquedr=T
    inc_Torque=np.sqrt((dTorquedT*inc_T)**2+(dTorquedr*inc_regla)**2)

    # Momento angular

    dLdm=omega*(r0**2)
    dLdomega=masa*(r0**2)
    dLdr=2*masa*omega*r0
    inc_L=np.sqrt((dLdm*inc_m)**2+(dLdomega*inc_omega)**2+(dLdr*inc_regla)**2)

    # Momento de Inercia

    parentesis=((g*(t**2))/(2*h) - 1)
    dIdm=(r0**2)*parentesis
    dIdr=(2*masa*r0)*parentesis
    dIdt=(g*t*masa*(r0**2))/h
    dIdh=(-masa*(r0**2)*g*(t**2))/(2*(h**2))
    inc_I=np.sqrt((dIdm*inc_m)**2+(dIdr*inc_regla)**2+(dIdt*inc_t)**2+(dIdh*inc_regla)**2)

    # Momento de inercia teórico

    dIteoricodTorque=1/alpha
    dIteoricodalpha=-Torque/(alpha**2)
    inc_Iteorico=np.sqrt((dIteoricodTorque*inc_Torque)**2+(dIteoricodalpha*inc_alpha)**2)

    fig, (ax1,ax2)=plt.subplots(2,1)

    ax1.errorbar(alpha,Torque,xerr=inc_alpha,yerr=inc_Torque)
    ax1.set(xlabel=r'$\alpha$',ylabel=r'τ',title=r'τ vs \alpha')
    ax1.legend()
    ax1.grid(True)
    ax2.errorbar(t,I_teorico,xerr=inc_t,yerr=inc_Iteorico)
    ax2.set(xlabel='t',ylabel='I',title='I vs t')
    ax2.legend()
    ax2.grid(True)
    
    plt.tight_layout()
    plt.show()



for i in range(1,10):
    incertidumbres(i)

