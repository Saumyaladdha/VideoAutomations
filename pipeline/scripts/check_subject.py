#!/usr/bin/env python3
"""Moved to pipeline/tools/check_subject.py. This stub only forwards to it."""
import os, runpy, sys
sys.argv[0] = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", 'tools/check_subject.py')
runpy.run_path(sys.argv[0], run_name="__main__")
