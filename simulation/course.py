"""把课程操作限定在 simulation 内。默认只读。"""
import os
from pathlib import Path
import subprocess
import sys
import json
root=Path(__file__).resolve().parent
os.chdir(root)
os.environ['PYTHONUTF8']='1'
driver=root.parent/'.claude/skills/curriculum-builder/driver.py'
if not driver.is_file():
    raise SystemExit('请按 README 的换机步骤恢复 curriculum-builder')
args=sys.argv[1:] or ['status']
if args[0]=='advance':
    if len(args)!=3 or args[1]!='--lesson' or args[2] not in ['1.'+str(i) for i in range(1,6)]:
        raise SystemExit('用法 advance --lesson 1.1，当前仅开放第一阶段')
    report=json.loads(subprocess.check_output([sys.executable,str(driver),'checklist',*args[1:]]).decode('utf-8'))
    if not report['ready']: raise SystemExit(report)
    subprocess.run([sys.executable,'check.py',args[2][-1]],check=True)
sys.exit(subprocess.call([sys.executable,str(driver),*args]))

