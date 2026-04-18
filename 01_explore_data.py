import os
import glob
import pandas as pd
import fitz   # PyMuPDF

BASE_DIR = os.getcwd() 

ID_COL     = "file"
YEAR_COL   = "year"
SECTOR_COL = "sector"

PDF_DIR  = os.path.join(BASE_DIR, "data", "pdf_converted")
META_CSV = os.path.join(BASE_DIR, "data", "metadata.csv")

# ── Path Check ──────
print(f"Checking project paths in: {BASE_DIR}\n")

for path, label in [(PDF_DIR, "PDF folder"), (META_CSV, "Metadata CSV")]:
    if not os.path.exists(path):
        print(f"✗ MISSING: {label} at {path}")
    else:
        print(f"✓ Found: {label}")

# ── 2. PDF & Metadata Alignment ───────────────────────────
pdf_files = glob.glob(os.path.join(PDF_DIR, "**", "*.pdf"), recursive=True)
pdf_stems = {os.path.splitext(os.path.basename(f))[0] for f in pdf_files}

if os.path.exists(META_CSV):
    meta = pd.read_csv(META_CSV)
    meta.columns = meta.columns.str.strip().str.lower()
    
    if ID_COL.lower() in meta.columns:
        meta_ids = set(meta[ID_COL.lower()].astype(str))
        matched  = pdf_stems & meta_ids
        
        print("\n" + "="*40)
        print(f"DATA SUMMARY")
        print("="*40)
        print(f"Total PDFs found:      {len(pdf_files):,}")
        print(f"Metadata rows:         {len(meta):,}")
        print(f"Matched (Ready):       {len(matched):,}")
        print(f"PDFs with no metadata: {len(pdf_stems - meta_ids):,}")
        print("="*40)
        
        if len(matched) == 0:
            print("\n ERROR: Zero matches! Your PDF filenames do not match the ID column.")
            print(f"Sample PDF filename: '{list(pdf_stems)[0]}'")
            print(f"Sample Metadata ID:  '{list(meta_ids)[0]}'")
    else:
        print(f"\n ERROR: Column '{ID_COL}' not found in metadata. Found: {list(meta.columns)}")

print("\n✓ If 'Matched' count looks correct, proceed to 02_extract_images.py")