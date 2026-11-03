#!/usr/bin/env python3
"""Kept so old commands still work: the exporter is now build-report.py."""
import os, runpy, sys
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build-report.py"), run_name="__main__")
