#!/usr/bin/env python3
"""Check the approved, sanitized research inputs using the standard library only."""
import csv
import hashlib
import json
import math
import statistics
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT/'docs/portfolio-g2-1-1/research'

def verify():
    d=json.loads((DATA/'replay-summary.json').read_text())
    rows=d['episode_metrics'];ok=[r for r in rows if r['status']=='ok'];checks=[]
    def check(name, condition):
        assert condition, name
        checks.append(name)
    media=json.loads((ROOT/'data/media.json').read_text())['success-failure-trajectories']
    expected=next(x['sha256'] for x in media['source_inputs'] if x['alias']=='approved-model-trajectory-csv')
    check('approved trajectory input hash',hashlib.sha256((DATA/'replay-trajectories.csv').read_bytes()).hexdigest()==expected)
    check('registered episode identities', sorted(r['episode'] for r in rows)==list(range(d['registered'])))
    check('coverage', len(ok)==d['replayed'] and len(rows)-len(ok)==d['no_grasp'])
    check('outcome denominator', d['outcome_denominator']==len(rows))
    for flag in ['picked','placed','dropped']:
        check(flag+' count',sum(bool(r.get(flag)) for r in rows)==d['counts'][flag])
    for j in range(6):
        values=[r['joint_rms_deg'][j] for r in ok]
        check('J'+str(j+1)+' median',math.isclose(statistics.median(values),d['joint_rms_median_deg'][j],abs_tol=1e-12))
        check('J'+str(j+1)+' maximum',math.isclose(max(values),d['joint_rms_max_deg'][j],abs_tol=1e-12))
    release=[r['release_xy'] for r in ok if r.get('release_xy') is not None]
    check('terminal placed conditions',all(bool(r['placed'])==(not bool(r['final_any_finger_contact']) and bool(r['final_in_inner']) and bool(r['final_flat'])) for r in ok))
    check('release denominator',len(release)==d['release_n'])
    for j in range(2):
        v=[r[j] for r in release]
        check('release mean '+str(j),math.isclose(statistics.mean(v),d['release_mean_xy_m'][j],abs_tol=1e-12))
        check('release population std '+str(j),math.isclose(statistics.pstdev(v),d['release_std_population_xy_m'][j],abs_tol=1e-12))
    traces=list(csv.DictReader((DATA/'replay-trajectories.csv').open()))
    for ep in [0,8]:
        trace=[r for r in traces if int(r['episode'])==ep];record=next(r for r in ok if r['episode']==ep)
        check('complete stored trajectory '+str(ep),len(trace)==record['frames'])
        indices=[int(r['source_frame_index']) for r in trace]
        check('source frame continuity '+str(ep),all(b-a==1 for a,b in zip(indices,indices[1:])))
        check('presentation clock '+str(ep),all(math.isclose(float(r['presentation_time_s']),i/30,abs_tol=1e-12) for i,r in enumerate(trace)))
        check('finite model coordinates '+str(ep),all(math.isfinite(float(r[k])) for r in trace for k in ['model_box_x_m','model_box_y_m','model_box_z_m']))
    print(f'{len(checks)} research data checks passed; existing simulation records only.')
    return d, traces

if __name__=='__main__':
    verify()
