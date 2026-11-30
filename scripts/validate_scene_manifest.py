#!/usr/bin/env python3
"""Structural preflight for GroundedMotion scene manifests. No third-party dependencies."""
import argparse, json, math, os, sys
from pathlib import Path


def err(out, code, msg): out.append({"severity":"BLOCKER", "code":code, "message":msg})
def warn(out, code, msg): out.append({"severity":"WARNING", "code":code, "message":msg})

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('manifest', help='Path to SCENE_MANIFEST.json')
    ap.add_argument('--report', help='Write JSON report to this path')
    args=ap.parse_args()
    p=Path(args.manifest).resolve(); root=p.parent
    try: data=json.loads(p.read_text(encoding='utf-8'))
    except Exception as e:
        print(f'FAIL: cannot read manifest: {e}'); return 2
    issues=[]; project=data.get('project',{}); scenes=data.get('scenes')
    if not isinstance(scenes,list) or not scenes: err(issues,'NO_SCENES','Manifest must contain a non-empty scenes array.')
    w=project.get('width'); h=project.get('height'); fps=project.get('fps'); duration=project.get('duration_seconds')
    for k,v in [('width',w),('height',h),('fps',fps),('duration_seconds',duration)]:
        if not isinstance(v,(int,float)) or v<=0: err(issues,'BAD_PROJECT_'+k.upper(),f'project.{k} must be a positive number.')
    if project.get('coordinate_space')!='normalized_0_to_1': warn(issues,'COORD_SPACE','Validator expects normalized_0_to_1 coordinates; confirm coordinate conversion manually.')
    seen_scene=set(); seen_objects=set()
    for si,s in enumerate(scenes or []):
        sid=s.get('id',f'index_{si}')
        if sid in seen_scene: err(issues,'DUPLICATE_SCENE_ID',f'Duplicate scene id: {sid}')
        seen_scene.add(sid)
        start=s.get('start'); end=s.get('end')
        if not isinstance(start,(int,float)) or not isinstance(end,(int,float)) or end<=start:
            err(issues,'BAD_SCENE_TIMING',f'{sid}: start/end invalid or end <= start.')
        elif isinstance(duration,(int,float)) and end>duration+0.05:
            err(issues,'SCENE_AFTER_DURATION',f'{sid}: ends at {end}s beyond project duration {duration}s.')
        if not s.get('narration'): warn(issues,'MISSING_NARRATION',f'{sid}: no narration phrase linked to this scene.')
        if not s.get('visual_intent'): err(issues,'MISSING_VISUAL_INTENT',f'{sid}: visual_intent is required.')
        objs=s.get('objects',[])
        if not isinstance(objs,list) or not objs: err(issues,'EMPTY_SCENE',f'{sid}: scene has no objects. If intentional, document a deliberate empty/typographic scene.')
        local=set()
        for o in objs if isinstance(objs,list) else []:
            oid=o.get('id')
            if not oid: err(issues,'OBJECT_NO_ID',f'{sid}: object missing id.'); continue
            if oid in local: err(issues,'DUPLICATE_OBJECT_ID_IN_SCENE',f'{sid}: duplicate object id {oid}.')
            local.add(oid)
            key=(sid,oid)
            if key in seen_objects: err(issues,'DUPLICATE_OBJECT',f'{sid}: duplicate object {oid}.')
            seen_objects.add(key)
            pos=o.get('position'); size=o.get('size')
            if not (isinstance(pos,list) and len(pos)==2 and all(isinstance(x,(int,float)) and math.isfinite(x) for x in pos)):
                err(issues,'BAD_POSITION',f'{sid}/{oid}: position must be [x,y] finite normalized values.')
            if not (isinstance(size,list) and len(size)==2 and all(isinstance(x,(int,float)) and x>0 and math.isfinite(x) for x in size)):
                err(issues,'BAD_SIZE',f'{sid}/{oid}: size must be positive [width,height].')
            if isinstance(pos,list) and len(pos)==2 and isinstance(size,list) and len(size)==2:
                x,y=pos; sw,sh=size
                if min(x-sw/2,y-sh/2)<-0.001 or max(x+sw/2,y+sh/2)>1.001:
                    if not o.get('allowed_crop',False): err(issues,'OBJECT_OUT_OF_FRAME',f'{sid}/{oid}: estimated bounds exceed frame; fix placement/scale or explicitly allow crop.')
                    else: warn(issues,'INTENTIONAL_CROP',f'{sid}/{oid}: crop is allowed; verify it is intentional in preview.')
            rot=o.get('rotation_degrees',0)
            if not isinstance(rot,(int,float)) or not math.isfinite(rot): err(issues,'BAD_ROTATION',f'{sid}/{oid}: rotation_degrees must be finite.')
            asset=o.get('asset')
            if asset:
                apath=(root/asset).resolve()
                if not apath.exists(): err(issues,'MISSING_ASSET',f'{sid}/{oid}: asset not found: {asset}')
            elif not o.get('procedural_source'):
                err(issues,'NO_ASSET_SOURCE',f'{sid}/{oid}: provide asset or procedural_source.')
            if o.get('critical') and not o.get('orientation_note'):
                warn(issues,'NO_ORIENTATION_NOTE',f'{sid}/{oid}: critical object lacks orientation_note; verify front/up direction.')
            g=o.get('geometry_3d')
            if g:
                dims=g.get('expected_dimensions')
                if not (isinstance(dims,list) and len(dims)==3 and all(isinstance(x,(int,float)) and x>0 for x in dims)):
                    err(issues,'BAD_3D_DIMENSIONS',f'{sid}/{oid}: geometry_3d.expected_dimensions must be 3 positive values.')
                if not g.get('units'): err(issues,'MISSING_3D_UNITS',f'{sid}/{oid}: geometry_3d.units is required.')
                if g.get('up_axis') not in ('X','Y','Z','-X','-Y','-Z'): err(issues,'BAD_UP_AXIS',f'{sid}/{oid}: invalid geometry_3d.up_axis.')
                if g.get('front_axis') not in ('X','Y','Z','-X','-Y','-Z'): err(issues,'BAD_FRONT_AXIS',f'{sid}/{oid}: invalid geometry_3d.front_axis.')
                if g.get('up_axis') and g.get('front_axis') and g.get('up_axis').lstrip('-')==g.get('front_axis').lstrip('-'):
                    err(issues,'AXIS_CONFLICT',f'{sid}/{oid}: front_axis and up_axis cannot use the same axis.')
            motion=o.get('motion')
            if motion:
                a=motion.get('start'); b=motion.get('end')
                if not isinstance(a,(int,float)) or not isinstance(b,(int,float)) or b<a:
                    err(issues,'BAD_MOTION_TIMING',f'{sid}/{oid}: motion start/end invalid.')
                elif isinstance(start,(int,float)) and isinstance(end,(int,float)) and (a<start-0.01 or b>end+0.01):
                    warn(issues,'MOTION_OUTSIDE_SCENE',f'{sid}/{oid}: motion timing extends beyond scene bounds.')
        for required in s.get('must_show',[]):
            if required not in local: err(issues,'MUST_SHOW_MISSING',f'{sid}: must_show references missing object {required}.')
        cam=s.get('camera',{})
        target=cam.get('target') if isinstance(cam,dict) else None
        if target is not None and (not isinstance(target,list) or len(target)!=2 or any(not isinstance(v,(int,float)) or v<0 or v>1 for v in target)):
            err(issues,'BAD_CAMERA_TARGET',f'{sid}: camera.target must be normalized [x,y].')
    blockers=sum(x['severity']=='BLOCKER' for x in issues)
    report={"manifest":str(p),"status":"FAIL" if blockers else "PASS_WITH_WARNINGS" if issues else "PASS","blocker_count":blockers,"issue_count":len(issues),"issues":issues,
            "disclaimer":"Structural checks do not prove visual, physical, scientific or semantic correctness. Render and inspect every scene preview."}
    out=json.dumps(report,indent=2,ensure_ascii=False)
    if args.report: Path(args.report).write_text(out+'\n',encoding='utf-8')
    print(out)
    return 1 if blockers else 0
if __name__=='__main__': sys.exit(main())
