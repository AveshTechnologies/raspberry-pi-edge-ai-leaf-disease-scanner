# Raspberry Pi AIoT Plant Leaf Disease & Chlorophyll Detection Scanner

Starter Python edge-vision pipeline combining **controlled dark-chamber leaf macro imaging** (Raspberry Pi 4 + Pi Camera), **HSV/ExG chlorophyll greenness index estimation**, and a **drop-in MobileNetV2 TFLite blight/rust classifier hook**.

- **Full Hardware Kit & Pre-Flashed TFLite OS Card:** https://aveshtech.in/projects/aiot-plant-leaf-disease-chlorophyll-scanner/
- **Kit Options:** Complete DIY Kit (₹15,499) or Fully Assembled & Bench-Tested (+₹899 → ₹16,398)

---

## Verified Bill of Materials (BOM)

| Qty | Component | Specification |
| :---: | :--- | :--- |
| 1 | Raspberry Pi 4 Model B (2GB/4GB) + Cooling Case | Offline Linux Edge-AI SBC |
| 1 | Pi Camera Module + 3D Macro Dark Chamber | Anti-glare uniform white LED inspection hood |
| 1 | TCS3200 Spectral Color Ratio Sensor | Complementary green/red chlorophyll reflectance cross-check |
| 1 | 32GB Pre-Flashed Botanical AI MicroSD + 5V 3A PSU | Ready-to-run OpenCV + TFLite stack |

## Run Locally on Any Leaf Image

```bash
pip install -r requirements.txt
python3 src/leaf_chlorophyll_and_disease_analyzer.py --image sample_leaf.jpg
```

---

## About Avesh Technologies

Engineered and bench-tested at **Avesh Technologies** (Mohali / Chandigarh, India) — maker workshop & R&D electronics lab crafting optical 3D shadow projection lamps, custom 3D printed functional enclosures & decor, and 173+ ESP32, Arduino, ESP8266 & Raspberry Pi IoT project kits.

- **Official Store:** https://aveshtech.in
- **173+ IoT & AIoT Projects Hub:** https://aveshtech.in/projects/
- **Custom 3D Printing Quote Engine:** https://aveshtech.in/custom-3d-printing
- **YouTube Bench Tests & Lamp Demos:** https://www.youtube.com/@AveshTechnologies
- **LinkedIn:** https://www.linkedin.com/company/aveshtech-in/
- **Instagram:** https://www.instagram.com/aveshtech.in_/
- **Engineering Support:** support@aveshtech.in | WhatsApp: https://wa.me/917988456595
