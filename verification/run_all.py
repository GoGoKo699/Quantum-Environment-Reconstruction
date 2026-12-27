"""Run the exact and numerical checks with assertions enabled."""
import subprocess
import sys
from pathlib import Path

if __name__ == '__main__':
    root = Path(__file__).resolve().parent
    for name in ('check_relative', 'check_global', 'check_simulator', 'check_finite'):
        print(f'-- {name} --', flush=True)
        subprocess.run([sys.executable, '-I', str(root / (name + '.py'))], check=True)
    print('All four checks passed.')
