#!/usr/bin/env python3
"""Replot approved stored-result aggregates. Does not launch a simulation or access devices."""
from pathlib import Path
import argparse,hashlib,json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from importlib.util import spec_from_file_location,module_from_spec
ROOT=Path(__file__).resolve().parents[1]
spec=spec_from_file_location('verification',ROOT/'scripts/check-research-data.py');verification=module_from_spec(spec);spec.loader.exec_module(verification)
d,traces=verification.verify()
args=argparse.ArgumentParser();args.add_argument('--out',type=Path,required=True);a=args.parse_args();OUT=a.out;OUT.mkdir(parents=True,exist_ok=True)
rows=d['episode_metrics'];ok=[r for r in rows if r['status']=='ok'];no=[r for r in rows if r['status']=='no_grasp'];counts=d['counts'];median=np.asarray(d['joint_rms_median_deg']);maximum=np.asarray(d['joint_rms_max_deg']);release=[r for r in ok if r.get('release_xy') is not None];xy=np.asarray([r['release_xy'] for r in release]);s={'goal':{'inner_xy':d['model_inner_xy'],'actual_center_xy':d['release_reference_xy_m']}}
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.titlesize':13,'axes.labelsize':10,'figure.facecolor':'#f6f4ee','axes.facecolor':'#f6f4ee','text.color':'#202a29','axes.labelcolor':'#202a29','xtick.color':'#35423f','ytick.color':'#35423f','axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#75847e','grid.color':'#d9dfd5','grid.linewidth':.6,'svg.fonttype':'none','savefig.dpi':180,'path.simplify':False,'svg.hashsalt':'jcheng-replay-v1'})
TEAL='#1d5b68';RUST='#9b442c';INK='#202a29';files=[]
def save(fig,name,caption):
 fig.savefig(OUT/(name+'.svg'),bbox_inches='tight',metadata={'Date':None,'Creator':'Offline evidence plotting script'});fig.savefig(OUT/(name+'.png'),bbox_inches='tight',metadata={'Software':'Offline evidence plotting script'});plt.close(fig)
 for p in [OUT/(name+'.svg'),OUT/(name+'.png')]:files.append({'file':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size,'caption_en':caption})
fig,axs=plt.subplots(1,2,figsize=(10,4.5),layout='constrained');coverage=[len(rows),len(ok),len(no)];labels=['Registered','Replayed','No grasp segment']
for ax,lab,vals,title in [(axs[0],labels,coverage,'Record coverage'),(axs[1],['Picked','Placed','Dropped'],[counts[k] for k in ['picked','placed','dropped']],'Outcome flags / 50 registered')]:
 bars=ax.barh(lab,vals,color=TEAL,height=.55);ax.set_xlim(0,55);ax.set_xlabel('Number of registered episodes');ax.invert_yaxis();ax.set_title(title,loc='left',pad=16);ax.grid(axis='x');ax.set_axisbelow(True)
 for b,v in zip(bars,vals):ax.text(v+1,b.get_y()+b.get_height()/2,str(v),va='center',fontweight='bold')
fig.suptitle('Historical demonstration-driven MuJoCo replay',x=.025,ha='left',fontsize=15);fig.text(.02,-.035,'Outcome flags are not mutually exclusive. Picked 42/50 (84%); placed 36/50 (72%). Zero dropped is not a safety claim.',fontsize=9)
save(fig,'replay-coverage','Stored simulation records:50 registered,48 replayed,2 no-grasp; independent picked/placed/dropped flags use registered denominator50.')
fig,ax=plt.subplots(figsize=(9,4.5),layout='constrained');x=np.arange(6);b1=ax.bar(x-.19,median,.36,color=TEAL,label='Median of episode RMS');b2=ax.bar(x+.19,maximum,.36,facecolor='none',edgecolor=RUST,hatch='///',linewidth=1.1,label='Maximum episode RMS')
for bars in [b1,b2]:
 for b in bars:ax.text(b.get_x()+b.get_width()/2,b.get_height()+.06,f'{b.get_height():.2f}',ha='center',fontsize=9)
ax.set_xticks(x,[f'J{i}' for i in range(1,7)]);ax.set_ylim(0,3.2);ax.set_ylabel('Joint angle RMS (degrees)');ax.set_title('Per-episode joint following error · 48 replayed episodes',loc='left',pad=16);ax.legend(frameon=False,loc='upper left',ncol=2);ax.grid(axis='y');ax.set_axisbelow(True);fig.text(.02,-.035,'Same recorded frame indices; no temporal shift or latency removal. Gripper distance is excluded from these angular statistics.',fontsize=9)
save(fig,'joint-rms','Median/maximum of48 per-episode angular RMS values in degrees; gripper error remains separate in millimetres.')
fig,ax=plt.subplots(figsize=(7,6),layout='constrained');goal=s['goal'];xmin,xmax,ymin,ymax=goal['inner_xy'];center=np.asarray(goal['actual_center_xy']);ax.add_patch(Rectangle((xmin,ymin),xmax-xmin,ymax-ymin,fill=False,edgecolor='#75847e',linestyle='--',label='Model inner boundary'))
for placed,marker,color,label in [(True,'o',TEAL,'Placed flag true'),(False,'x',RUST,'Placed flag false')]:
 a=np.asarray([r['release_xy'] for r in release if r['placed']==placed]);ax.scatter(a[:,0],a[:,1],s=38,marker=marker,c=color,label=label,alpha=.85)
ax.scatter(*center,s=140,marker='+',c=INK,linewidths=1.8,label='Model inner centre');ax.scatter(*xy.mean(0),s=100,marker='D',facecolor='none',edgecolor=INK,label='Mean reconstructed point');ax.set_aspect('equal');ax.set_xlabel('Simulation-frame x (m)');ax.set_ylabel('Simulation-frame y (m)');ax.set_title('Reconstructed release points · 47 records',loc='left',pad=18);ax.legend(frameon=False,fontsize=9,loc='lower left');ax.grid();fig.text(.02,-.035,'Derived from recorded joint/gripper geometry, not independently measured object pose or physical calibration.',fontsize=9)
save(fig,'release-points','47 reconstructed release points in the simulation coordinate frame; model boundary/reference are not physical metrology.')
fig,axs=plt.subplots(1,2,figsize=(10,4.5),layout='constrained');trace_rows=[]
for ep,color,style,flag in [(8,TEAL,'-','placed=true'),(0,RUST,'--','placed=false')]:
 trace=[r for r in traces if int(r['episode'])==ep];xyz=np.asarray([[float(r[k]) for k in ['model_box_x_m','model_box_y_m','model_box_z_m']] for r in trace]);n=len(xyz);t=np.asarray([float(r['presentation_time_s']) for r in trace]);assert n==next(r['frames'] for r in rows if r['episode']==ep)
 axs[0].plot(xyz[:,0],xyz[:,1],style,color=color,label=f'ep{ep:02d} · {flag}');axs[0].scatter(xyz[0,0],xyz[0,1],marker='s',s=35,c=color);axs[0].scatter(xyz[-1,0],xyz[-1,1],marker='X' if ep==0 else 'o',s=65,c=color);axs[1].plot(t,xyz[:,2],style,color=color,label=f'ep{ep:02d} · {n} frames')
axs[0].add_patch(Rectangle((xmin,ymin),xmax-xmin,ymax-ymin,fill=False,edgecolor='#75847e',linestyle=':'));axs[0].set_aspect('equal', adjustable='datalim');axs[0].set_xlabel('Simulation-frame x (m)');axs[0].set_ylabel('Simulation-frame y (m)');axs[0].set_title('Complete model-box paths',loc='left');axs[1].set_xlabel('Recorded presentation time (s)');axs[1].set_ylabel('Simulation-frame box z (m)');axs[1].set_title('Height over each complete record',loc='left')
for ax in axs:ax.grid();ax.legend(frameon=False,fontsize=9)
fig.text(.02,-.035,'Recorded-model coordinates; lines join stored samples. Presentation clock is 30fps; original physics used 33×1ms/frame. No paired causal claim.',fontsize=9)
save(fig,'success-failure-trajectories','Two complete stored model-box trajectories,692 vs970 frames; unequal record lengths retained, no invented end-effector FK.')
print('Rebuilt four SVG/PNG figures from approved stored inputs; no experiment run.')
