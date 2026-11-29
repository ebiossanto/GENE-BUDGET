"""Verifica o ambiente de desenvolvimento do GENE-BUDGET."""

import importlib
import shutil
import sys

TOOLS = ["git", "gh", "lean", "lake", "pdflatex", "python"]

def check_tools():
    for t in TOOLS:
        path = shutil.which(t)
        print(f"{t:12} -> {'OK  ' + path if path else 'MISSING'}")

def check_python():
    print(f"python       -> {sys.version}")
    for mod in ["numpy", "scipy", "matplotlib", "pytest", "statsmodels", "sklearn"]:
        try:
            m = importlib.import_module(mod)
            print(f"{mod:12} -> OK {getattr(m, '__version__', '')}")
        except Exception as e:
            print(f"{mod:12} -> MISSING ({e})")

if __name__ == "__main__":
    print("=== Ferramentas ===")
    check_tools()
    print("=== Python ===")
    check_python()
