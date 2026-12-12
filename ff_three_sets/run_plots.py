"""Compatibility entry point for the final standalone plot script."""
from pathlib import Path
import subprocess,sys
subprocess.run([sys.executable,str(Path(__file__).with_name('plot_new.py'))],check=True)
