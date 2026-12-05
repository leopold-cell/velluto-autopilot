import json,hashlib,sys,glob
src=json.load(open('chromo_src.json'))
T={}
for f in sorted(glob.glob('ctr_*.txt')):
    loc=None
    for line in open(f):
        line=line.rstrip('\n')
        if not line: continue
        if line.startswith('@'): loc=line[1:]; T[loc]={}; continue
        k,v=line.split('|',1); assert k in src,(loc,k); T[loc][k]=v
skip={'box_one','cmp_price','colour','intro_reg','look_eyebrow','look_h2','var_cta2','det_eyebrow','cmp_h2b','m3_v','cmp_r2','use_gravel'}
need=[k for k in src if k not in skip]
for loc,d in T.items():
    miss=[k for k in need if k not in d]
    if miss: print(loc,'MISSING',miss,file=sys.stderr)
    for k,v in d.items():
        if src[k].count('{{')!=v.count('{{'): print(loc,k,'PLACEHOLDER',file=sys.stderr)
if len(sys.argv)>1:
    loc=sys.argv[1]
    out=[{'locale':loc,'key':'velluto.chromo.'+k,'translatableContentDigest':hashlib.sha256(src[k].encode()).hexdigest(),'value':v} for k,v in T[loc].items()]
    print(json.dumps({'x':out},ensure_ascii=False,separators=(',',':')))
