#!/usr/bin/env python3
"""
Edge-AI Plant Leaf Greenness (Chlorophyll Proxy) & Lesion Spot Analyzer
Open-Source Starter by Avesh Technologies (https://aveshtech.in)
Hardware Kit: https://aveshtech.in/projects/aiot-plant-leaf-disease-chlorophyll-scanner/
"""

import argparse
import cv2
import numpy as np


def analyze_leaf(image_path: str) -> dict:
    bgr = cv2.imread(image_path)
    if bgr is None:
        raise FileNotFoundError(f"Could not read image: {image_path}")

    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    # Segment leaf pixels against matte dark/neutral chamber background
    leaf_mask = cv2.inRange(hsv, (10, 35, 35), (95, 255, 255))
    leaf_pixels = bgr[leaf_mask > 0]
    if len(leaf_pixels) == 0:
        return {"status": "NO_LEAF_DETECTED"}

    b, g, r = leaf_pixels[:, 0].astype(float), leaf_pixels[:, 1].astype(float), leaf_pixels[:, 2].astype(float)
    total = np.maximum(r + g + b, 1.0)
    # Normalized Excess Green Index (ExG) correlates with leaf chlorophyll/nitrogen density
    exg = float(np.mean((2.0 * g - r - b) / total))

    # Yellow/brown necrotic lesion ratio inside leaf area
    lesion_mask = cv2.inRange(hsv, (10, 50, 35), (30, 255, 230))
    lesion_pct = (np.count_nonzero(lesion_mask) / max(np.count_nonzero(leaf_mask), 1)) * 100.0

    health = "HEALTHY" if lesion_pct < 8.0 and exg > 0.12 else (
        "MILD CHLOROSIS / EARLY STRESS" if lesion_pct < 20.0 else "PROBABLE BLIGHT / RUST LESIONS"
    )
    return {
        "excess_green_index": round(exg, 3),
        "lesion_area_pct": round(lesion_pct, 2),
        "diagnosis_summary": health,
    }


def main():
    parser = argparse.ArgumentParser(description="Analyze leaf chlorophyll index and lesion area.")
    parser.add_argument("--image", required=True, help="Path to captured leaf photo")
    args = parser.parse_args()
    result = analyze_leaf(args.image)
    print("=== Avesh Technologies AIoT Leaf Diagnostics ===")
    for k, v in result.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
