# SeedInstantTester_Advanced (Instant Seed Testing)

## Features
- Upload a photo (smartphone) of seeds spread on white paper.
- Watershed-based segmentation to count seeds.
- Lightweight seed classification (MobileNetV2 wrapper with heuristic fallback).
- Physical Purity % computed using:
  - `Purity % = Area(Healthy) / Area(Total) * 100`
- Advanced frontend with charts/graphs and downloadable PDF report.
- Synthetic dataset generator (starter) included.

## Folder structure
- `backend/` Flask + OpenCV
- `frontend/` Vite + React
- `dataset_generation/` synthetic dataset generator

## Requirements (Backend)
- Python 3.10+ recommended

## Run (Dev)
1) Backend
- `cd backend`
- `pip install -r requirements.txt`
- `python app.py`

2) Frontend
- `cd frontend`
- `npm install`
- `npm run dev`

Frontend expects backend at `http://localhost:5000`.

## Notes
This project is designed to run from scratch with heuristic classification even if no MobileNetV2 weights are provided.

