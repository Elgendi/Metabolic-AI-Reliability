"""Deterministic synthetic illustration; no patients and no trained model."""
from pathlib import Path
import csv,json,platform
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1]
(R/"figures").mkdir(exist_ok=True)
cases=[3,5,8,12,16,24,32,45,55]
s=np.asarray(cases)/100
y=np.concatenate([np.r_[np.ones(k),np.zeros(100-k)] for k in cases]).astype(int)
p=np.repeat(s,100); q=1/(1+np.exp(-(np.log(p/(1-p))+np.log(2))))
def auc(v):
 d=v[y==1,None]-v[y==0][None,:]
 return float(np.mean((d>0)+.5*(d==0)))
def nb(v,t):
 a=v>=t
 return float((np.sum(a & (y==1))-np.sum(a & (y==0))*t/(1-t))/len(y))
def met(v):
 a=v>=.2
 return dict(auroc=auc(v),mean_risk=float(v.mean()),brier=round(float(np.mean((v-y)**2)),12),selected=int(a.sum()),true_positives=int(np.sum(a & (y==1))),false_positives=int(np.sum(a & (y==0))),net_benefit=nb(v,.2))
a,b=met(p),met(q)
assert auc(p)==auc(q)
assert a['selected']==400 and b['selected']==600
assert a['true_positives']==156 and b['true_positives']==184
assert np.isclose(np.mean((q-y)**2)-np.mean((p-y)**2),np.mean((q-p)**2))
with (R/'example/records.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['synthetic_id','stratum','outcome','baseline_probability','shifted_probability'])
 w.writerows((i+1,i//100+1,int(y[i]),p[i],q[i]) for i in range(len(y)))
(R/'example/metrics.json').write_text(json.dumps({'type':'deterministic synthetic construction','n':900,'events':200,'logit_shift':float(np.log(2)),'threshold':.2,'baseline':a,'shifted':b},indent=2)+'\n')
rows=[('AUROC','auroc','.4f'),('Mean predicted risk','mean_risk','.4f'),('Brier score','brier','.4f'),('Selected at threshold 0.20','selected','d'),('True positives','true_positives','d'),('False positives','false_positives','d'),('Net benefit at threshold 0.20','net_benefit','.4f')]
(R/'example/results_rows.tex').write_text(r'\begin{tabular}{lrr}\toprule Quantity & Baseline & Shifted\\ \midrule'+'\n'+'\n'.join(f'{label} & {a[k]:{fmt}} & {b[k]:{fmt}} '+r'\\' for label,k,fmt in rows)+'\n'+r'\bottomrule\end{tabular}'+'\n')

blue='#143C58';red='#AB4529'
fig,ax=plt.subplots(1,3,figsize=(12.5,4.15),layout='constrained')
plt.rcParams['pdf.fonttype']=42
for x,title in zip(ax,['A   Discrimination','B   Calibration','C   Clinical utility']):
 x.set_title(title,loc='left',weight='bold',fontsize=14,pad=12)
 x.spines[['top','right']].set_visible(False)
 x.tick_params(labelsize=11)
 x.grid(axis='y',alpha=.2)
ax[0].plot([0,1],[0,1],':',color='gray')
ax[1].plot([0,.75],[0,.75],':',color='gray')
t=np.arange(1,401)/1000
for v,c,l,ls,m in [(p,blue,'Baseline','-','o'),(q,red,'Biased','--','s')]:
 roc=np.array([((v[y==0]>=z).mean(),(v[y==1]>=z).mean()) for z in [1,*np.unique(v)[::-1]]])
 ax[0].plot(*roc.T,ls,color=c,lw=3 if l=='Baseline' else 1.6,label=l)
 ax[1].plot(v[::100],s,ls,color=c,marker=m,label=l)
 ax[2].plot(t,[nb(v,z) for z in t],ls,color=c,lw=2,label=l)
ax[0].set(xlabel='False positive rate',ylabel='True positive rate')
ax[0].text(.52,.35,f"AUROC = {auc(p):.3f}",fontsize=11)
ax[1].set(xlabel='Predicted probability',ylabel='Event proportion')
ax[2].plot(t,y.mean()-(1-y.mean())*t/(1-t),':',color='gray',label='Refer all')
ax[2].axhline(0,color='black',lw=1,label='Refer none')
ax[2].axvline(.2,color='gray',ls='--',lw=1)
ax[2].set(xlabel='Referral threshold',ylabel='Net benefit',ylim=(-.055,.235))
for x,loc in zip(ax,['lower right','upper left','upper right']):
 x.legend(loc=loc,frameon=False,fontsize=10)
 x.xaxis.label.set_size(12);x.yaxis.label.set_size(12)
fig.savefig(R/'figures/worked_example.pdf');fig.savefig(R/'figures/worked_example.png',dpi=300)
(R/'example/environment.txt').write_text(f'Python {platform.python_version()}\nnumpy {np.__version__}\nmatplotlib {matplotlib.__version__}\n')
