"""Regenerate a complete CAD set under variants/NNpct with one travel setting."""
import argparse,os,sys,subprocess
from pathlib import Path
def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('rise',type=int,help='whole percent from 40 to 100')
    p=cli.parse_args().rise
    if not 40<=p<=100:cli.error('rise must be between 40 and 100')
    src=Path(__file__).resolve().parent
    where=src.parent/'variants'/f'{p}pct'
    for name in ['cad/profiles','cad/parts','build']:(where/name).mkdir(exist_ok=True,parents=True)
    with (where/'cad/verification.txt').open('w') as report:
        for script in ['model','core','shop','check','bench']:
            print('Generating',script,flush=True)
            subprocess.run([sys.executable,'-u',str(src/(script+'.py'))],cwd=where,env=dict(os.environ,ORI_RISE_PERCENT=str(p)),check=True,stdout=report)
    print(where/'cad')
if __name__=='__main__':main()
