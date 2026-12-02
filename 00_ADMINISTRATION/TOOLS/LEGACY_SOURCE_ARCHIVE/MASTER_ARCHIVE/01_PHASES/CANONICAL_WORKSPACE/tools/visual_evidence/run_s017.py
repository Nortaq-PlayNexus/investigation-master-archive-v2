import os, json, sys
sys.path.insert(0, r"C:\Users\PlayNexus\investigations\lake-eildon-the-family\tools\visual_evidence")
from visual_evidence.s017_runner import run
summary = run(r"C:\Users\PlayNexus\investigations\lake-eildon-the-family")
print(json.dumps({k:v for k,v in summary.items() if k!='environment'}, indent=2))
