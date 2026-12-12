import matplotlib.pyplot as plt
import numpy as np

p = 1e-12
n = 1e-9
u = 1e-6
m = 1e-3
k = 1e3
M = 1e6

vref = 2.5
ru = 130.0*k
rd = 57.6*k

vb = vref*(1.0 + ru/rd)
vb2 = vb

fsw = 67.0*k
tsw = 1.0/fsw
tON = 0.85*u
dON = tON/tsw
rd = 332.0*k
rc = 2.49*k/dON #equivalent charging resistance
ct = 0.65*10.0*u
tauC = ct*rd*rc/(rd + rc)
tauD = ct*rd
vthev = vb*rd/(rd + rc)
aC = np.exp(-tsw/tauC)
bC = 1.0 - aC
aD = np.exp(-tsw/tauD)
bD = 1.0 - aD

vgs = 2.6
ra = 475.0
rb = 34.0*k
gab = rb/(ra + rb)
gba = 1.0/gab

vcref = 4.0 # UCC2803 REF pin voltage
Rfb = 1.5*M 
Rpu = 100.0*k
Rhys = 430.0*k

vthl = vcref*Rfb/(Rfb + Rhys)
vthu = vcref
vhyst = vthu - vthl

vgl = vthl*gba + vgs
vgh = vthu*gba + vgs
dvg = vgh - vgl

print(f"vb = {vb:.2f} V +10V_BIAS")
print(f"vthl = {vthl:.2f} V UVLO lower threshold")
print(f"vthu = {vthu:.2f} V UVLO upper threshold")
print(f"vhyst = {vhyst:.2f} V UVLO hysteresis")

print(f"vgl = {vgl:.2f} V Timer peak")
print(f"vgh = {vgh:.2f} V Timer valley")
print(f"dvg = {dvg:.2f} V Timer nominal delta")

print(f"aC, aD = {aC:0.6f},{aD:0.6f} Exponential decay IIR coefficients") 

vcn = 0.0
vgn = vb
vcmpn = (vgn - vgs)*gab
tn = 0.0
t0 = 0.0
Tatk = 0.0
Trls = 0.0
Trep = 0.0
vgt = []
vct = []
tt = []
vbt = []

trlsn = []
tatkn = []
trepn = []
Dn = []
vb2n = []
cycn = []

for c in range(10):

    t0 = tn
    while vgn > vgl:        
        vcn = bC*vthev + aC*vcn
        vgn = vb2 - vcn
        vcmpn = (vgn - vgs)*gab
        tn = tn + tsw
        vgt.append(vgn)
        vct.append(vcmpn) 
        tt.append(tn)
        vbt.append(vb2)
    Tatk = (tn - t0)
    print(f"Tatk = {Tatk:.2f} ms")
    t0 = tn
    while vgn < vgh:
        vcn = aD*vcn
        vgn = vb - vcn
        vcmpn = (vgn - vgs)*gab
        tn = tn + tsw
        vgt.append(vgn)
        vct.append(vcmpn) 
        vbt.append(vb)
        tt.append(tn)
    Trls = (tn - t0)
    Trep = (Tatk + Trls)
    Duty = 100.0*Tatk/Trep
    print(f"Trls = {Trls:.2f} ms")
    print(f"Trep = {Trep:.2f} ms")
    print(f"Duty = {Duty:.2f} %, at vb2 = {vb2:0.2f}\n\n")
    t0 = tn
    
    trlsn.append(Trls)
    tatkn.append(Tatk)
    trepn.append(Trep)
    Dn.append(Duty)
    vb2n.append(vb2)
    cycn.append(c)
    
    if c > 0:
        vb2 = vb2 + 0.5
    
# Generate plot
fig, [ax1, ax2] = plt.subplots(nrows=2, ncols=1, constrained_layout=True)
fig.set_size_inches(16, 8)

ax1.plot(tt, vgt, "b")
ax1.plot(tt, vct, "g")
ax1.plot(tt, vbt, "r")

ax1.set(xlabel='Time (s)', ylabel='Volts',
       title='Timer voltage')
ax1.grid()

ax2.plot(cycn, trlsn)
ax2.plot(cycn, tatkn)
ax2.plot(cycn, trepn)
ax2.plot(cycn, Dn)

ax2.set(xlabel='Time (s)', ylabel='Volts',
       title='Comparator input voltage')
ax2.grid()


plt.show()


