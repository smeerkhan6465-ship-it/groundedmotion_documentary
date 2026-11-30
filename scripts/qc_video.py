#!/usr/bin/env python3
"""Basic final-video QC using ffprobe/ffmpeg when available; never substitutes for playback review."""
import argparse, json, shutil, subprocess, sys
from pathlib import Path

def run(cmd):
    try: return subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,check=True).stdout
    except Exception as e: return None

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('video'); ap.add_argument('--report'); args=ap.parse_args()
    p=Path(args.video)
    if not p.exists(): print('FAIL: video file not found'); return 2
    ffprobe=shutil.which('ffprobe'); ffmpeg=shutil.which('ffmpeg')
    report={'file':str(p),'bytes':p.stat().st_size,'ffprobe_available':bool(ffprobe),'ffmpeg_available':bool(ffmpeg),'issues':[],
            'status':'UNVERIFIED','note':'Automated metadata and sampled-frame checks cannot certify the full video. Play the exported file end-to-end.'}
    if ffprobe:
        raw=run([ffprobe,'-v','error','-show_streams','-show_format','-of','json',str(p)])
        if raw:
            d=json.loads(raw); report['format']=d.get('format',{})
            report['streams']=[{k:s.get(k) for k in ('codec_type','codec_name','width','height','r_frame_rate','avg_frame_rate','sample_rate','channels','duration')} for s in d.get('streams',[])]
            vs=[s for s in report['streams'] if s.get('codec_type')=='video']; aud=[s for s in report['streams'] if s.get('codec_type')=='audio']
            if not vs: report['issues'].append('BLOCKER: no video stream')
            if not aud: report['issues'].append('WARNING: no audio stream')
            if vs and vs[0].get('width') and vs[0].get('height') and vs[0]['width']*16 != vs[0]['height']*9:
                report['issues'].append('WARNING: video is not exact 9:16 aspect ratio')
        else: report['issues'].append('WARNING: ffprobe could not read metadata')
    else: report['issues'].append('UNVERIFIED: ffprobe unavailable; metadata not checked')
    if ffmpeg:
        # Detect black-frame intervals; threshold is intentionally conservative.
        # ffmpeg writes diagnostics to stderr; capture it for black-frame intervals.
        try:
            r=subprocess.run([ffmpeg,'-hide_banner','-i',str(p),'-vf','blackdetect=d=0.08:pix_th=0.08','-an','-f','null','-'],stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
            hits=[line.strip() for line in r.stderr.splitlines() if 'black_start:' in line]
            report['black_frame_intervals']=hits
            if hits: report['issues'].append('WARNING: possible black-frame interval(s); inspect timestamps')
        except Exception: report['issues'].append('UNVERIFIED: black-frame scan failed')
    report['status']='FAIL' if any(x.startswith('BLOCKER') for x in report['issues']) else 'PASS_WITH_WARNINGS' if report['issues'] else 'PASS_METADATA_ONLY'
    txt=json.dumps(report,indent=2,ensure_ascii=False)
    if args.report: Path(args.report).write_text(txt+'\n',encoding='utf-8')
    print(txt)
    return 1 if report['status']=='FAIL' else 0
if __name__=='__main__': sys.exit(main())
