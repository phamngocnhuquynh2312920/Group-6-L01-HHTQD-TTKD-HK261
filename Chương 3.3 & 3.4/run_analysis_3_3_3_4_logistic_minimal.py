import os, warnings, json
import numpy as np, pandas as pd
from sklearn.model_selection import StratifiedKFold, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import roc_auc_score, roc_curve
from sklearn.inspection import permutation_importance
from sklearn.base import clone
import matplotlib.pyplot as plt
warnings.filterwarnings('ignore')
DATA=os.path.join(os.path.dirname(__file__), 'HR_Attrition_Enriched.xlsx')
OUT=os.path.join(os.path.dirname(__file__), 'ket_qua_3_3_3_4')
os.makedirs(OUT,exist_ok=True)
df=pd.read_excel(DATA,sheet_name='Data_Enriched')
y=(df['Attrition'].astype(str).str.strip().str.lower()=='yes').astype(int)
DROP=['Attrition','EmployeeNumber','MonthlyIncome','AnnualSalary','RoleLevelMedianIncome','DailyRate','HourlyRate','MonthlyRate']
Xraw=df.drop(columns=DROP)
X=pd.get_dummies(Xraw,drop_first=True,dtype=float)
# handle any missing values within pipelines
models={
 'Logistic Regression':make_pipeline(SimpleImputer(strategy='median'),StandardScaler(),LogisticRegression(max_iter=4000,C=1.0,random_state=42)),
 'Random Forest':make_pipeline(SimpleImputer(strategy='median'),RandomForestClassifier(n_estimators=250,min_samples_leaf=5,class_weight='balanced_subsample',random_state=42,n_jobs=-1)),
 'Gradient Boosting':make_pipeline(SimpleImputer(strategy='median'),GradientBoostingClassifier(n_estimators=150,max_depth=3,learning_rate=0.05,subsample=0.8,random_state=42))
}
def recall_k(yv,p,k=.2):
 n=int(round(len(yv)*k)); ix=np.argsort(-np.asarray(p))[:n]
 return float(np.asarray(yv)[ix].sum()/np.asarray(yv).sum()),n,int(np.asarray(yv)[ix].sum())
def lift_k(yv,p,k=.2): return recall_k(yv,p,k)[0]/k
skf=StratifiedKFold(n_splits=5,shuffle=True,random_state=42)
oof={}; metrics=[]; paired={}
for name,model in models.items():
 pred=np.zeros(len(df));
 for tr,te in skf.split(X,y):
  m=clone(model); m.fit(X.iloc[tr],y.iloc[tr]); pred[te]=m.predict_proba(X.iloc[te])[:,1]
 oof[name]=pred
 r,n,hit=recall_k(y,pred,.2)
 metrics.append({'Mô hình':name,'AUC OOF':roc_auc_score(y,pred),'Recall@20%':r,'Lift@20%':r/.2,'N top 20%':n,'Số ca nghỉ trong top 20%':hit})
metrics=pd.DataFrame(metrics)
print('METRICS\n',metrics.to_string(index=False))
# Holdout supplementary
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,stratify=y,random_state=42)
for name,m in models.items():
 mm=clone(m).fit(Xtr,ytr); pp=mm.predict_proba(Xte)[:,1]
 metrics.loc[metrics['Mô hình']==name,'AUC test 20%']=roc_auc_score(yte,pp)
 metrics.loc[metrics['Mô hình']==name,'Recall@20% test']=recall_k(yte,pp,.2)[0]
print('METRICS FULL\n',metrics.to_string(index=False))
# fold-paired counterfactual logistic predictions
p0=np.zeros(len(df)); p_raise=np.zeros(len(df)); p_ot=np.zeros(len(df))
for tr,te in skf.split(X,y):
 m=clone(models['Logistic Regression']); m.fit(X.iloc[tr],y.iloc[tr])
 Xte=X.iloc[te].copy(); p0[te]=m.predict_proba(Xte)[:,1]
 Xr=Xte.copy(); Xr['CompaRatio']=np.maximum(Xr['CompaRatio'].astype(float),1.0)
 p_raise[te]=m.predict_proba(Xr)[:,1]
 Xo=Xte.copy()
 if 'OverTime_Yes' in Xo.columns: Xo['OverTime_Yes']=0.0
 p_ot[te]=m.predict_proba(Xo)[:,1]
# data sanity
print('DATA',len(df),int(y.sum()),float(y.mean()),'features',X.shape[1], 'missing',int(X.isna().sum().sum()))
# compa groups
bins=[-np.inf,.8,1.0,1.2,np.inf]; labels=['≤0,8','0,8–1,0','1,0–1,2','>1,2']
comp=df.copy(); comp['CompaRatio_group']=pd.cut(comp.CompaRatio,bins=bins,labels=labels,right=False)
comp_tbl=comp.groupby('CompaRatio_group',observed=False).agg(N=('Attrition','size'),N_nghi=('Attrition',lambda s:(s=='Yes').sum()),Ty_le_nghi=('Attrition',lambda s:(s=='Yes').mean())).reset_index()
print('COMPA\n',comp_tbl.to_string(index=False))
# OT table
ot_tbl=df.groupby('OverTime').agg(N=('Attrition','size'),N_nghi=('Attrition',lambda s:(s=='Yes').sum()),Ty_le_nghi=('Attrition',lambda s:(s=='Yes').mean())).reset_index()
print('OT\n',ot_tbl.to_string(index=False))
# costs assumptions
salary=df['AnnualSalary'].astype(float)
replace_rates={'Thấp (25%)':.25,'Cơ sở (50%)':.50,'Cao (75%)':.75}
real_rates={'Thấp (25%)':.25,'Cơ sở (50%)':.50,'Cao (100%)':1.0}
ot_cost_rates={'Thấp (5%)':.05,'Cơ sở (10%)':.10,'Cao (15%)':.15}
raise_eligible=df['CompaRatio']<1.0
raise_cost=((df['RoleLevelMedianIncome']-df['MonthlyIncome']).clip(lower=0)*12).astype(float)
# if comp ratio <1, target monthly median difference
raise_effect=p0-p_raise
raise_rows=[]
for rn,rr in replace_rates.items():
 for realn,real in real_rates.items():
  benefit=float((raise_effect*salary*rr*real)[raise_eligible].sum())
  cost=float(raise_cost[raise_eligible].sum())
  raise_rows.append({'Tỷ lệ thay thế':rn,'Hiện thực hóa':realn,'N':int(raise_eligible.sum()),'Giảm ca nghỉ kỳ vọng':float(raise_effect[raise_eligible].sum()*real),'Lợi ích kỳ vọng':benefit,'Chi phí can thiệp':cost,'Lợi ích ròng':benefit-cost,'BCR':benefit/cost if cost else np.nan})
raise_sens=pd.DataFrame(raise_rows)
# OT full and targeted Q4 among OT
ot_eligible=df['OverTime'].eq('Yes')
# targeted 25% of OT by OOF p0
ot_idx=np.where(ot_eligible)[0]
q4_idx=ot_idx[np.argsort(-p0[ot_idx])[:int(round(len(ot_idx)*.25))]]
q4_mask=np.zeros(len(df),dtype=bool); q4_mask[q4_idx]=True
# p after for OT counterfactual, only evaluate selected eligible
ot_effect=p0-p_ot
ot_rows=[]
for group_name,mask in [('Toàn bộ nhóm OT',ot_eligible),('Q4 - 25% rủi ro cao trong nhóm OT',q4_mask)]:
 for rn,rr in replace_rates.items():
  for on,oc in ot_cost_rates.items():
   for realn,real in real_rates.items():
    benefit=float((ot_effect*salary*rr*real)[mask].sum())
    cost=float((salary*oc)[mask].sum())
    ot_rows.append({'Nhóm mục tiêu':group_name,'Tỷ lệ thay thế':rn,'Chi phí OT':on,'Hiện thực hóa':realn,'N':int(mask.sum()),'Giảm ca nghỉ kỳ vọng':float(ot_effect[mask].sum()*real),'Lợi ích kỳ vọng':benefit,'Chi phí can thiệp':cost,'Lợi ích ròng':benefit-cost,'BCR':benefit/cost if cost else np.nan})
ot_sens=pd.DataFrame(ot_rows)
print('RAISE BASE\n',raise_sens[(raise_sens['Tỷ lệ thay thế']=='Cơ sở (50%)')&(raise_sens['Hiện thực hóa']=='Cơ sở (50%)')].to_string(index=False))
print('OT BASE FULL\n',ot_sens[(ot_sens['Nhóm mục tiêu']=='Toàn bộ nhóm OT')&(ot_sens['Tỷ lệ thay thế']=='Cơ sở (50%)')&(ot_sens['Chi phí OT']=='Cơ sở (10%)')&(ot_sens['Hiện thực hóa']=='Cơ sở (50%)')].to_string(index=False))
print('OT BASE Q4\n',ot_sens[(ot_sens['Nhóm mục tiêu'].str.startswith('Q4'))&(ot_sens['Tỷ lệ thay thế']=='Cơ sở (50%)')&(ot_sens['Chi phí OT']=='Cơ sở (10%)')&(ot_sens['Hiện thực hóa']=='Cơ sở (50%)')].to_string(index=False))
print('Q4 risk',p0[q4_mask].mean(),p_ot[q4_mask].mean(),'real attr',y[q4_mask].mean(),'N',q4_mask.sum())
# figures
plt.figure(figsize=(8,6))
for name,p in oof.items():
 f,t,_=roc_curve(y,p); plt.plot(f,t,label=f'{name} (AUC={roc_auc_score(y,p):.3f})')
plt.plot([0,1],[0,1],'k--',lw=1); plt.xlabel('False Positive Rate'); plt.ylabel('True Positive Rate'); plt.title('Đường ROC – dự đoán out-of-fold (5-fold CV)'); plt.legend(); plt.tight_layout(); plt.savefig(OUT+'/fig_roc.png',dpi=200); plt.close()
ks=np.linspace(.01,1,100); plt.figure(figsize=(8,6))
for name,p in oof.items(): plt.plot(ks*100,[recall_k(y,p,k)[0]*100 for k in ks],label=name)
plt.plot([0,100],[0,100],'k--',label='Ngẫu nhiên'); plt.axvline(20,color='grey',ls=':'); plt.xlabel('Tỷ lệ nhân viên được ưu tiên (%)'); plt.ylabel('Tỷ lệ ca nghỉ việc được nhận diện (%)'); plt.title('Đường Gains / Recall@K'); plt.legend(); plt.tight_layout(); plt.savefig(OUT+'/fig_gains.png',dpi=200); plt.close()
# SHAP Logistic Regression full fit
import shap
logit_full=clone(models['Logistic Regression']).fit(X,y)
X_scaled=logit_full[:-1].transform(X)
logit_model=logit_full[-1]
expl=shap.LinearExplainer(logit_model,X_scaled)
sv=expl.shap_values(X_scaled)
plt.figure(); shap.summary_plot(sv,X_scaled,feature_names=X.columns,show=False,max_display=15); plt.tight_layout(); plt.savefig(OUT+'/fig_shap.png',dpi=200,bbox_inches='tight'); plt.close()
# Permutation importance on held-out set, not training
Xtr2,Xte2,ytr2,yte2=train_test_split(X,y,test_size=.2,stratify=y,random_state=42)
logit_hold=clone(models['Logistic Regression']).fit(Xtr2,ytr2)
pi=permutation_importance(logit_hold,Xte2,yte2,scoring='roc_auc',n_repeats=20,random_state=42,n_jobs=-1)
pi_tbl=pd.DataFrame({'Biến':X.columns,'Mức giảm AUC trung bình':pi.importances_mean,'Độ lệch chuẩn':pi.importances_std}).sort_values('Mức giảm AUC trung bình',ascending=False)
plt.figure(figsize=(9,6)); t=pi_tbl.head(15).sort_values('Mức giảm AUC trung bình'); plt.barh(t['Biến'],t['Mức giảm AUC trung bình']); plt.xlabel('Mức giảm AUC trung bình khi hoán vị'); plt.title('Độ quan trọng hoán vị – Hồi quy Logistic (tập kiểm định 20%)'); plt.tight_layout(); plt.savefig(OUT+'/fig_perm_importance.png',dpi=200); plt.close()
# overtime evidence
plt.figure(figsize=(7,5)); plt.bar(ot_tbl['OverTime'],ot_tbl['Ty_le_nghi']*100); plt.ylabel('Tỷ lệ nghỉ việc (%)'); plt.title('Tỷ lệ nghỉ việc theo tình trạng làm thêm giờ'); plt.tight_layout(); plt.savefig(OUT+'/fig_overtime.png',dpi=200); plt.close()
# compa evidence
plt.figure(figsize=(8,5)); plt.bar(comp_tbl['CompaRatio_group'].astype(str),comp_tbl['Ty_le_nghi']*100); plt.ylabel('Tỷ lệ nghỉ việc (%)'); plt.xlabel('Nhóm CompaRatio'); plt.title('Tỷ lệ nghỉ việc theo nhóm CompaRatio'); plt.tight_layout(); plt.savefig(OUT+'/fig_compa.png',dpi=200); plt.close()
# cost chart base
base_raise=raise_sens[(raise_sens['Tỷ lệ thay thế']=='Cơ sở (50%)')&(raise_sens['Hiện thực hóa']=='Cơ sở (50%)')].iloc[0]
base_ot_full=ot_sens[(ot_sens['Nhóm mục tiêu']=='Toàn bộ nhóm OT')&(ot_sens['Tỷ lệ thay thế']=='Cơ sở (50%)')&(ot_sens['Chi phí OT']=='Cơ sở (10%)')&(ot_sens['Hiện thực hóa']=='Cơ sở (50%)')].iloc[0]
base_ot_q4=ot_sens[(ot_sens['Nhóm mục tiêu'].str.startswith('Q4'))&(ot_sens['Tỷ lệ thay thế']=='Cơ sở (50%)')&(ot_sens['Chi phí OT']=='Cơ sở (10%)')&(ot_sens['Hiện thực hóa']=='Cơ sở (50%)')].iloc[0]
fig,axs=plt.subplots(1,3,figsize=(13,4))
for ax,row,title in zip(axs,[base_raise,base_ot_full,base_ot_q4],['Điều chỉnh CompaRatio','Giảm OT toàn bộ','Giảm OT nhóm Q4']):
 ax.bar(['Lợi ích','Chi phí'],[row['Lợi ích kỳ vọng'],row['Chi phí can thiệp']]); ax.set_title(title); ax.ticklabel_format(axis='y',style='plain'); ax.tick_params(axis='x',rotation=20)
plt.tight_layout(); plt.savefig(OUT+'/fig_cost_benefit.png',dpi=200); plt.close()
# save tables
with pd.ExcelWriter(OUT+'/tables_and_metrics.xlsx',engine='openpyxl') as w:
 metrics.to_excel(w,sheet_name='Model_metrics',index=False); comp_tbl.to_excel(w,sheet_name='CompaRatio',index=False); ot_tbl.to_excel(w,sheet_name='OverTime',index=False); raise_sens.to_excel(w,sheet_name='Compa_cost_sensitivity',index=False); ot_sens.to_excel(w,sheet_name='OT_cost_sensitivity',index=False); pi_tbl.to_excel(w,sheet_name='Permutation_importance',index=False)
# Heatmap độ nhạy cho nhóm Q4: chi phí thay thế 50%, thay đổi chi phí OT và mức hiện thực hóa
sens_q4 = ot_sens[(ot_sens['Nhóm mục tiêu'].str.startswith('Q4')) & (ot_sens['Tỷ lệ thay thế']=='Cơ sở (50%)')]
sens_pivot = sens_q4.pivot(index='Chi phí OT', columns='Hiện thực hóa', values='Lợi ích ròng')
sens_pivot = sens_pivot.reindex(index=['Thấp (5%)','Cơ sở (10%)','Cao (15%)'], columns=['Thấp (25%)','Cơ sở (50%)','Cao (100%)'])
fig, ax = plt.subplots(figsize=(7,4.4))
arr = sens_pivot.values
lim = max(abs(np.nanmin(arr)), abs(np.nanmax(arr)))
im = ax.imshow(arr, cmap='RdYlGn', vmin=-lim, vmax=lim, aspect='auto')
ax.set_xticks(range(3), ['25%','50%','100%'])
ax.set_yticks(range(3), ['5%','10%','15%'])
ax.set_xlabel('Mức hiện thực hóa tác động what-if')
ax.set_ylabel('Chi phí giảm OT (% lương năm)')
ax.set_title('Độ nhạy lợi ích ròng – nhóm Q4, chi phí thay thế 50%')
for i in range(3):
    for j in range(3):
        ax.text(j, i, f'{arr[i,j]:,.0f}', ha='center', va='center', fontsize=9)
fig.colorbar(im, ax=ax, label='Lợi ích ròng (đơn vị quy ước)')
fig.tight_layout(); fig.savefig(OUT+'/fig_sensitivity_heatmap.png', dpi=200); plt.close(fig)
print('FILES',OUT)
