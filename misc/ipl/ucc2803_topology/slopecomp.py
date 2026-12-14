import matplotlib.pyplot as plt
import numpy as np

n = 1.0e-9
nF = n
ns = n
u = 1.0e-6
uH = u
uA = u
m = 1.0e-3
ms = m
kHz = 1.0e3
k = kHz

kCOMP = 0.75
Pin = 7.0
vinmin = 8.0
vinmax = 373.0
vout = 10.3
vd = 0.7

Ipri = Pin/vinmin

Rsns = 475*m
Vthresh = 0.9
VthreshNOM = 1.0

Vgate = 10.3 #gate drive voltage
VdRAMP = 0.35 #Reset diode voltage 
Cramp = 10.0*nF
dVramp = 1.0
Vramp = dVramp + VdRAMP

Lm = 520*uH
Nps = 36.0/9.0
Fsw = 67.0*kHz
Tsw = 1.0/Fsw


vdg = (vout+vd)*Nps
vcg = vinmin
D = vdg/(vcg + vdg)

mc = vcg/Lm
md = vdg/Lm

mcmp = kCOMP*md

ia = Ipri/D
di = mc*D*Tsw
ipk = ia + di/2.0

icomp = ipk + mcmp*D*Tsw
vpk = ipk*Rsns
vramp = mcmp*D*Tsw*Rsns
vrcs = icomp*Rsns

icramp = Cramp*dVramp/(D*Tsw)
igate = 0.9*icramp
ics = 0.1*icramp
Rramp = (Vgate - Vramp)/igate
Rcs = Vramp/ics
Vthev = (Vgate-VdRAMP)*Rcs/(Rcs + Rramp)
Rthev = Rcs*Rramp/(Rcs+ Rramp)
tau = Cramp*Rthev
mVRamp = Vthev*np.exp(-D*Tsw/tau)/tau

mcr = mcmp/mVRamp
Ra = mcr*Rsns*Rcs/(1.0 + mcr*Rsns)
Rb = Rcs - Ra

print(f"Ipri = {Ipri:0.2f} A\nIpk = {ipk:0.2f} A\nIcomp = {icomp:0.2f} A\nVrcs = {vrcs:0.2f} V")
print(f"Vipk = {vpk:0.2f} V\nVramp = {vramp:0.2f}")
print(f"Rramp = {Rramp/1000.0:.2f} kOhm\nRcs = {Rcs/1000.0:.2f} kOhm")
print(f"Cap Slope, mRAMP = {mVRamp/k:.2f} kV/s @ Duty = {100.0*D:.2f} %")
print(f"Ra = {Ra/k:.2f} kOhm")
print(f"Rb = {Rb/k:.2f} kOhm")

#Now choose dividers
Rramp = 12.7*k
Ra = 6.18*k
Rb = 12.7*k
Rsum = Ra + Rb

Vthev = (Vgate-VdRAMP)*Rcs/(Rcs + Rramp)
Rthev = Rcs*Rramp/(Rcs+ Rramp)
tau = Cramp*Rthev
mVRamp = Vthev*np.exp(-D*Tsw/tau)/tau
mcmp = mVRamp*Ra/(Rb*Rsns)

Vpeak = VdRAMP + Vthev*(1.0 - np.exp(-D*Tsw/tau))
dVramp = Vpeak - VdRAMP

VcsPinRamp = Vpeak*Ra/(Ra + Rb)
Ipeak =  (Vthresh - VcsPinRamp)*(1.0 + Ra/Rb)/Rsns
VcsPinCheck = Ipeak*Rsns*Rb/(Ra + Rb) + VcsPinRamp

Pintake = vinmin*D*(Ipeak - di/2.0)

print(f"\nRa = {Ra/k:.2f} kOhm")
print(f"Rb = {Rb/k:.2f} kOhm")
print(f"Rramp = {Rramp/1000.0:.2f} kOhm\nRsum = {Rsum/1000.0:.2f} kOhm")

print(f"\nCap Slope, mRAMP = {mVRamp/k:.2f} kV/s @ Duty = {100.0*D:.2f} %")
print(f"Vpeak = {Vpeak:.2f} V, dV = {dVramp:.2f}")
print(f"mcmp = {mcmp/k:.2f} kA/s (target mcmp = {kCOMP*md/k:.2f} kA/s; md = {md/k:.2f} kA/s; Effective kCOMP = {(mcmp/md):.2f})")

print(f"Ipeak = {Ipeak:.2f} A")
print(f"Check = {VcsPinCheck:.2f} V")
print(f"Pintake = {Pintake:.2f} W\n\n")

plimIPL = 6.5
plimIPLhl = 6.5
iLL = plimIPL/vinmin
iHL = plimIPLhl/vinmax
ipkLL = iLL/D + di/2.0
ipkHL = np.sqrt(2.0*plimIPLhl*Tsw/Lm)

print(f"Ipk(LL) = {ipkLL:.2f}\nIpk(HL) = {ipkHL:.2f}\nPcheck: {(ipkLL**2 - (ipkLL-di)**2)*Lm*Fsw/2.0:.2f} W, LL; {0.5*Lm*Fsw*ipkHL**2:.2f} W, HL")

TonLL = D*Tsw
TonHL = ipkHL*Lm/vinmax

VrampLL = VdRAMP + Vthev*(1.0 - np.exp(-TonLL/tau))
VrampHL = VdRAMP + Vthev*(1.0 - np.exp(-TonHL/tau))

print(f"\nVrampLL = {VrampLL:.2f} V")
print(f"VrampHL = {VrampHL:.2f} V")

VcsLL = ipkLL*Rsns*Rb/(Ra+Rb) + VrampLL*Ra/(Rb+Ra)
VcsHL = ipkHL*Rsns*Rb/(Ra+Rb) + VrampHL*Ra/(Rb+Ra)

print(f"\nVcsLL = {VcsLL:.2f} V")
print(f"VcsHL = {VcsHL:.2f} V")

VoffsetCS = 0.45
gcs = 1.65
Vdcs = 0.7
Vbecs = 0.6
VssLL = VcsLL*gcs + Vdcs - Vbecs
VssHL = (VcsHL+VoffsetCS)*gcs + Vdcs - Vbecs

print(f"\nVssLL = {VssLL:.2f} V")
print(f"VssHL = {VssHL:.2f} V")

VrefLL = 4.0
VrefHL = 4.0
Icomp = 500.0*uA
beta = 250.0
Ipu0 = Icomp/beta
Rpu = 250*k
Rpd = 1*k

ipuLL = Ipu0 + (VrefLL - VssLL)/Rpu
ipdLL = VssLL/Rpd

ipuHL = Ipu0 + (VrefHL - VssHL)/Rpu
ipdHL = VssHL/Rpd

QLL = Tsw*ipuLL
QHL = Tsw*ipuHL

ToverLL = QLL/ipdLL
ToverHL = QHL/ipdHL

diLL = (vinmin/Lm)*ToverLL
diHL = (vinmax/Lm)*ToverHL

print(f"ToverLL = {ToverLL/ns:.2f} ns")
print(f"ToverHL = {ToverHL/ns:.2f} ns")
print(f"diLL = {diLL/m:.2f} mA")
print(f"diHL = {diHL/m:.2f} mA")

ipkLL0 = ipkLL + diLL
ipkHL0 = ipkHL + diHL

print(f"\nIpk(LL) = {ipkLL0:.2f}\nIpk(HL) = {ipkHL0:.2f}\nPcheck: {(ipkLL0**2 - (ipkLL0-di)**2)*Lm*Fsw/2.0:.2f} W, LL; {0.5*Lm*Fsw*ipkHL0**2:.2f} W, HL")




