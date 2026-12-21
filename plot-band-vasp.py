from matplotlib import pyplot as plt
from matplotlib.ticker import (MultipleLocator, FormatStrFormatter,\
                               AutoMinorLocator)
import numpy as np
import re
filename = 'BAND.dat'
data = np.loadtxt(filename)

#filename2='PBAND_Mg.dat'
#data2=np.loadtxt(filename2)
#filename3='PBAND_C.dat'
#data3=np.loadtxt(filename3)

xindex=[]
klabel=[]
fi=open("KLABELS","r")
#next(fi)
data1=fi.readlines()[1:-3]
#data1=fi.readlines()
fi.close()
values=[]
a=[]
b=[]

for line in data1:
    values.append(line.split())
    print(values)
    a=line.split()[1]
    b=line.split()[0]
    xindex.append(float(a))#5
    klabel.append(b)

print(xindex)
print(klabel)
#words = [word.replace('GAMMA','"$Gamma$"') for word in klabel]

a, b = 'GAMMA', '$\Gamma$'
for i, v in enumerate(klabel):
    if a in v:
        klabel[i] = v.replace(a, b)

print(klabel)

#print(re.findall(r'"\s*([^"]*?)\s*"', klabel))
fig=plt.figure(figsize=(15,5))
ax=fig.add_subplot(1, 1, 1)

#plt.scatter(data[:,0],data[:,1],c='brown',linewidths=10)
#plt.plot(data[:,0],data[:,1],lw=6,c='black',label='G')
plt.scatter(data[:,0],data[:,1], marker='o', c='black')
#plt.plot(data4[:,0],data4[:,1],lw=6,c='brown',label='G-PO4')
#plt.scatter(data2[:,0],data2[:,1],s=data2[:,11]*100,marker='o',c='red',linewidths=10)
#plt.scatter(data3[:,0],data3[:,1],s=data3[:,11]*100,marker='^',c='blue',linewidths=10)

plt.rcParams["font.family"]='serif'
plt.rcParams["font.serif"] = ['Times New Roman']+plt.rcParams["font.serif"]

plt.xlim(0, 1.34)
plt.ylim(-5,5)

plt.ylabel( 'Energy [eV]',fontsize=30)

plt.xticks(xindex,klabel,size=30)
plt.yticks(size = 30)
plt.hlines(0,0,5.469243,colors='red')
kpath=xindex
for i in kpath:
    plt.vlines(i, -5, 5, colors='grey',linestyles="dashed")

### tick
ax.tick_params('both', length=10, width=3, which='major')
ax.tick_params('both', length=10, width=3, which='minor')

ax.spines['top'].set_color('black')
ax.spines['right'].set_color('black')
bwith=3
ax.spines['bottom'].set_linewidth(bwith)
ax.spines['left'].set_linewidth(bwith)
ax.spines['top'].set_linewidth(bwith)
ax.spines['right'].set_linewidth(bwith)
#leg=ax.legend(loc='best',fontsize=20)
#leg.get_frame().set_linewidth(2)
#leg.get_frame().set_edgecolor('black')

#plt.gca().set_aspect(2, adjustable='box')
#plt.show()
plt.savefig('band-plot-vasp.png',format='png')
