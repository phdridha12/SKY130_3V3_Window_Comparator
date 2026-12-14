#!/usr/bin/env python3
"""
Compilation Helper for Chipalooza 4 Proposal
Builds chipalooza4_proposal_Farah_ridha.tex into chipalooza4_proposal_Farah_ridha.pdf
"""

import os
import shutil
import subprocess
import sys

PROPOSAL_BASE = "chipalooza4_proposal_Farah_ridha"
TEX_FILE = f"{PROPOSAL_BASE}.tex"
PDF_FILE = f"{PROPOSAL_BASE}.pdf"

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    print(f"[INFO] Working directory: {script_dir}")
    print(f"[INFO] Target: {TEX_FILE} -> {PDF_FILE}")

    # Check available compilers
    latexmk = shutil.which("latexmk")
    pdflatex = shutil.which("pdflatex")
    tectonic = shutil.which("tectonic")
    docker = shutil.which("docker")

    if latexmk:
        print(f"[INFO] Found latexmk: {latexmk}")
        cmd = [latexmk, "-pdf", "-interaction=nonstopmode", TEX_FILE]
        res = subprocess.run(cmd)
        if res.returncode == 0:
            print(f"[SUCCESS] Built {PDF_FILE} successfully!")
            return 0
        else:
            print("[ERROR] latexmk compilation failed.")
            return res.returncode

    if pdflatex:
        print(f"[INFO] Found pdflatex: {pdflatex}")
        # Run 2 passes
        for pass_num in (1, 2):
            print(f"[INFO] Running pdflatex pass {pass_num}...")
            cmd = [pdflatex, "-interaction=nonstopmode", TEX_FILE]
            res = subprocess.run(cmd)
            if res.returncode != 0:
                print(f"[ERROR] pdflatex failed on pass {pass_num}.")
                return res.returncode
        print(f"[SUCCESS] Built {PDF_FILE} successfully!")
        return 0

    if tectonic:
        print(f"[INFO] Found tectonic: {tectonic}. Attempting compilation...")
        try:
            res = subprocess.run([tectonic, TEX_FILE], capture_output=True, text=True)
            if res.returncode == 0:
                print(f"[SUCCESS] Built {PDF_FILE} successfully with tectonic!")
                return 0
            else:
                print(f"[WARNING] Tectonic build not available (requires offline cache or network).")
        except Exception as e:
            print(f"[WARNING] Tectonic execution failed: {e}")

    if docker:
        print(f"[INFO] Found docker: {docker}. Checking Docker daemon...")
        try:
            check_docker = subprocess.run([docker, "info"], capture_output=True, text=True)
            if check_docker.returncode == 0:
                print("[INFO] Docker daemon active. Attempting container build...")
                cmd = [
                    docker, "run", "--rm",
                    "-v", f"{script_dir}:/work",
                    "-w", "/work",
                    "ghcr.io/theasp/docker-latex:latest",
                    "pdflatex", TEX_FILE
                ]
                res = subprocess.run(cmd)
                if res.returncode == 0:
                    subprocess.run(cmd) # Second pass
                    print(f"[SUCCESS] Built {PDF_FILE} via Docker!")
                    return 0
            else:
                print("[WARNING] Docker daemon is not active on host.")
        except Exception as e:
            print(f"[WARNING] Docker check failed: {e}")

    print("\n" + "="*70)
    print("[NOTICE] No local LaTeX engine (latexmk, pdflatex, tectonic) or Docker found on PATH.")
    print("To compile the proposal into PDF, you can:")
    print(" 1. Run inside the IIC-OSIC-TOOLS container / Linux EDA environment:")
    print(f"    pdflatex {TEX_FILE}")
    print(" 2. Use Overleaf / any LaTeX editor: upload chipalooza4_proposal.tex")
    print(" 3. Install TeX Live or MiKTeX on Windows and run: python build_proposal.py")
    print("="*70 + "\n")
    return 0

if __name__ == "__main__":
    sys.exit(main())
