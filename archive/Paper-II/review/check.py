"""Read-only scope check and independent reconstruction of closing figures."""
from pathlib import Path
import csv,hashlib,sys,numpy as np
out=Path(sys.argv[1])
def digest(p):
 with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
seen={}
with open(out/'inventory.csv','w') as f:
 w=csv.writer(f);w.writerow(['inventory','entries','matched','exceptions'])
 for line in Path('Paper-II/scope.freeze').read_text().splitlines()[1:]:
    h,path=line.split(None,1);p=Path(path)
    assert digest(p)==h,path
    if p.suffix!='.sha256':continue
    base=Path('.local')/('vqc'+p.parent.name[-2:]) if p.name=='local.sha256' else Path('.')
    failures=[];entries=p.read_text().splitlines()
    for entry in entries:
        ref,name=entry.split(None,1);q=base/name
        if q not in seen:seen[q]=digest(q) if q.is_file() else 'missing'
        if seen[q]!=ref:failures.append(str(q))
    w.writerow([path,len(entries),len(entries)-len(failures),' | '.join(failures)])
    if failures:print(path,failures[:5])
print('Unique manifest paths',len(seen))
online=list(csv.DictReader(open('OND-018/online.csv')))
effects=list(csv.DictReader(open('OND-018/effects.csv')))
with open(out/'closing.csv','w') as f:
 w=csv.writer(f);w.writerow('seed policy n correct assigned accuracy assignment gain_over_frozen'.split())
 for seed in ['18001','18002']:
    with np.load('.local/ond18/'+seed+'-rotation.npz') as a:
        truth=a['truth'][:,-96:];reports=a['reports'][:,-96:]
        target=3+(a['context'][:,-96:]+1)%4
        for policy in ['never','all','selected']:
            route=a['route_'+policy][:,-96:]
            hit=np.take_along_axis(reports,route[...,None],2)[...,0]==truth
            assigned=np.take_along_axis(a['role'],route,1)==target
            if policy=='never':
                assert np.array_equal(a['pred_A5'][:,-96:]==truth,hit)
                frozen=hit.mean()
            row=next(r for r in online if (r['seed'],r['mode'],r['feedback'],r['epoch'])==(seed,'rotation',policy,'288'))
            assert float(row['accuracy'])==hit.mean() and float(row['assignment'])==assigned.mean()
            if policy=='all':
                for name,obs in [('H7_accuracy',hit.mean()-frozen),('H7_assignment',assigned.mean())]:
                    expected=next(float(r['estimate']) for r in effects if r['seed']==seed and r['hypothesis']==name)
                    assert abs(obs-expected)<1e-12
            w.writerow([seed,policy,truth.size,hit.sum(),assigned.sum(),hit.mean(),assigned.mean(),hit.mean()-frozen])
