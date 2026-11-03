"""Run each sample invoice several times under each setting and score the result."""
import sys

from extract import extract_invoice

RUNS = int(sys.argv[1]) if len(sys.argv) > 1 else 2

# What a correct extraction should give for each file: (invoice_number, grand_total)
EXPECTED = {
    "sample1.txt": ("SFV-2291", 6140.0),
    "sample_messy_date.txt": ("SFV-2291", 6140.0),
    "sample_no_total.txt": ("SFV-2291", None),
    "sample_bad_math.txt": ("SFV-2292", 6140.0),
}

for think in (False, True):
    print(f"\n=== think={think} ===")
    correct = total = 0
    for filename, (want_number, want_total) in EXPECTED.items():
        text = open(f"data/invoices/{filename}").read()
        for run in range(1, RUNS + 1):
            try:
                inv = extract_invoice(text, think=think)
                got = (inv.invoice_number, inv.grand_total)
            except Exception as error:
                got = ("ERROR", str(error)[:40])
            ok = got == (want_number, want_total)
            correct += ok
            total += 1
            print(f"{'OK  ' if ok else 'FAIL'} {filename} run{run}: got {got}, want {(want_number, want_total)}")
    print(f"Score: {correct}/{total}")
