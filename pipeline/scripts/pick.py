#!/usr/bin/env python3
"""Moved to pipeline/steps/step01_intake/pick.py. This stub only forwards to it."""
import os, runpy, sys
sys.argv[0] = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", 'steps/step01_intake/pick.py')
runpy.run_path(sys.argv[0], run_name="__main__")
