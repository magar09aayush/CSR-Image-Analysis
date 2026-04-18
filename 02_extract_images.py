import os
import sys
import glob
import warnings
import numpy as np
import pandas as pd
import fitz                           
import cv2
from skimage.measure import shannon_entropy
from tqdm import tqdm

warnings.filterwarnings("ignore")

BASE_DIR   = os.getcwd() 

# ── Column names from metadata.csv ──────────────────
ID_COL     = "file"
YEAR_COL   = "year"
SECTOR_COL = "sector"

# ── Rendering settings ────────────────────────────────────
DPI        = 100
PAGES      = [0, 1, 2]
MAX_PDFS   = None

# ── Resume mode ───────────────────────────────────────────
RESUME     = True

# ═══════════════════════════════════════════════════════════
# Paths 
# ═══════════════════════════════════════════════════════════
PDF_DIR    = os.path.join(BASE_DIR, "data", "pdf_converted")
META_CSV   = os.path.join(BASE_DIR, "data", "metadata.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
OUTPUT_CSV = os.path.join(OUTPUT_DIR, "features.csv")

os.makedirs(OUTPUT_DIR, exist_ok=True)

# ═══════════════════════════════════════════════════════════
# Improved Feature functions
# ═══════════════════════════════════════════════════════════

def get_luminance(img: np.ndarray) -> np.ndarray:
    """Returns perceived brightness (Luminance) rather than simple gray."""
    return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

def colour_ratio(img: np.ndarray, thr: int = 30) -> float:
    """Fraction of pixels that are distinctly coloured."""
    arr  = img.astype(int) 
    diff = arr.max(axis=2) - arr.min(axis=2)
    return float(np.mean(diff > thr))

def image_density(img: np.ndarray, white_thr: int = 245) -> float:
    """Fraction of non-white pixels."""
    return float(np.mean(get_luminance(img) < white_thr))

def mean_saturation(img: np.ndarray) -> float:
    """Mean HSV saturation (0-255)."""
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    return float(hsv[:, :, 1].mean())

def colour_diversity(img: np.ndarray) -> float:
    """Entropy of the hue histogram (Palette variety)."""
    hsv  = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    mask = hsv[:, :, 1] > 30 # Only count 'colorful' pixels
    if mask.sum() < 100: return 0.0
    hist = cv2.calcHist([hsv], [0], mask.astype(np.uint8), [32], [0, 180])
    hist = hist.flatten() / (hist.sum() + 1e-9)
    return float(-np.sum(hist * np.log2(hist + 1e-9)))

# ═══════════════════════════════════════════════════════════
# Extraction Logic
# ═══════════════════════════════════════════════════════════

def extract_features(pdf_path: str) -> dict:
    report_id = os.path.splitext(os.path.basename(pdf_path))[0]
    try:
        doc = fitz.open(pdf_path)
        page_count = len(doc)
        
        # Render pages
        imgs = []
        mat = fitz.Matrix(DPI / 72.0, DPI / 72.0)
        for p in PAGES:
            if p < page_count:
                pix = doc[p].get_pixmap(matrix=mat, colorspace=fitz.csRGB)
                arr = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, 3)
                imgs.append(arr[..., ::-1]) # RGB to BGR
        doc.close()

        if not imgs: return {"report_id": report_id, "error": "empty pdf"}

        return {
            "report_id": report_id,
            "page_count": page_count,
            "colour_diversity": float(np.mean([colour_diversity(im) for im in imgs])),
            "image_density": float(np.mean([image_density(im) for im in imgs])),
            "mean_saturation": float(np.mean([mean_saturation(im) for im in imgs])),
            "error": None
        }
    except Exception as e:
        return {"report_id": report_id, "error": str(e)}

# ═══════════════════════════════════════════════════════════
# Main Pipeline
# ═══════════════════════════════════════════════════════════

def main():
    # 1. Load Metadata FIRST to ensure ID_COL is correct
    if not os.path.exists(META_CSV):
        print(f" Error: {META_CSV} missing. Run 00 first.")
        return
    
    meta = pd.read_csv(META_CSV)
    meta.columns = meta.columns.str.strip().str.lower()
    id_lower = ID_COL.lower()
    
    if id_lower not in meta.columns:
        print(f" Error: ID_COL '{ID_COL}' not in metadata. Found: {list(meta.columns)}")
        return

    # 2. Find PDFs
    pdf_files = sorted(glob.glob(os.path.join(PDF_DIR, "**", "*.pdf"), recursive=True))
    if not pdf_files:
        print(f" Error: No PDFs found in {PDF_DIR}")
        return

    # 3. Resume Mode
    already_done = set()
    if RESUME and os.path.exists(OUTPUT_CSV):
        already_done = set(pd.read_csv(OUTPUT_CSV)["report_id"].astype(str))
        pdf_files = [f for f in pdf_files if os.path.splitext(os.path.basename(f))[0] not in already_done]

    if MAX_PDFS: pdf_files = pdf_files[:MAX_PDFS]
    if not pdf_files: 
        print(" All PDFs already processed.")
        return

    # 4. Extract
    print(f" Processing {len(pdf_files)} PDFs...")
    new_results = []
    for pdf in tqdm(pdf_files, desc="Processing"):
        new_results.append(extract_features(pdf))

    # 5. Merge and Save
    df_new = pd.DataFrame(new_results)
    
    # Merge with metadata on every save to ensure CSV is always 'complete'
    meta[id_lower] = meta[id_lower].astype(str)
    df_final = df_new.merge(meta, left_on="report_id", right_on=id_lower, how="left")
    
    if os.path.exists(OUTPUT_CSV):
        df_old = pd.read_csv(OUTPUT_CSV)
        df_final = pd.concat([df_old, df_final], ignore_index=True)
    
    df_final.to_csv(OUTPUT_CSV, index=False)
    print(f" Finished! Data saved to {OUTPUT_CSV}")

if __name__ == "__main__":
    main()