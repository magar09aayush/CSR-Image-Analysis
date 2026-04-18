import os
import sys

BASE_DIR = os.getcwd()

DATA_DIR  = os.path.join(BASE_DIR, "data")
RDS_PATH  = os.path.join(DATA_DIR, "DAV_assignment.rds")
CSV_PATH  = os.path.join(DATA_DIR, "metadata.csv")

if not os.path.exists(RDS_PATH):
    print(f"\n ERROR: Cannot find: {RDS_PATH}")
    print("Please make sure DAV_assignment.rds is inside your 'data/' folder.")
    sys.exit(1)

# ── Convert RDS to CSV ─────────────────────────────────
try:
    import pyreadr
except ImportError:
    print(" ERROR: pyreadr not installed. Run: pip install pyreadr")
    sys.exit(1)

print(f" Reading R data from: {RDS_PATH}")
result = pyreadr.read_r(RDS_PATH)

df = result[None]

df.columns = df.columns.str.strip().str.lower()

print(f"\n Success! Loaded {len(df):,} rows.")
print("\n--- Column names found (and cleaned) ---")
for col in df.columns:
    print(f"  · {col:<20} ({df[col].dtype})")

# ── Save ────
os.makedirs(DATA_DIR, exist_ok=True)

df.to_csv(CSV_PATH, index=False)
print(f"\n Saved metadata to: {CSV_PATH}")
