"""Christmas Has a Perimeter Problem: one-line entry for make.fun.

The program writes exactly one line - the robot ran a security test on the last mince pie and found a perimeter problem - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 133 UTF-8 characters, inside the 1-160 gate.
"""
import os

LINE = "Security test, 6:47: if the last mince pie can vanish while everyone's in pyjamas, Christmas has a perimeter problem. You're welcome."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
