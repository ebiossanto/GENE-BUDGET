"""Verifica o ambiente de desenvolvimento do GENE-BUDGET."""

import importlib
import os
import shutil
import sys

TOOLS = ["git", "gh", "lean", "lake", "pdflatex", "python"]
EXTRA_PATHS = {
    "pdflatex": [r"C:\TinyTeX\TinyTeX\bin\windows", r"C:\Program Files\MiKTeX\miktex\bin\x64"],
}


def find_tool(t):
    p = shutil.which(t)
    if p:
        return p
    for d in EXTRA_PATHS.get(t, []):
        cand = os.path.join(d, t + (".exe" if os.name == "nt" else ""))
        if os.path.exists(cand):
            return cand
    return None


def check_tools():
    for t in TOOLS:
        path = find_tool(t)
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
