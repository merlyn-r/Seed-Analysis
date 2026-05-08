# TODO - SeedInstantTester_Advanced

## Step 1: Create project scaffolding
- [ ] Create backend structure (Flask + OpenCV + seed analyzer modules)
- [ ] Create frontend structure (Vite + React + advanced dashboard)

## Step 2: Backend implementation
- [ ] Implement watershed segmentation (`seed_analyzer/segmentation.py`)
- [ ] Implement analyzer pipeline (`seed_analyzer/analyzer.py`)
- [ ] Implement MobileNetV2 classifier wrapper with graceful fallback (`seed_analyzer/classifier.py`)
- [ ] Implement PDF reporting (`backend/reporting/pdf_report.py`)
- [ ] Implement Flask API endpoints (`backend/app.py`)

## Step 3: Frontend implementation
- [ ] Implement React UI (upload, metrics cards, charts, overlay visualization)
- [ ] Implement API calls and state management
- [ ] Implement PDF download button

## Step 4: Synthetic dataset
- [ ] Create dataset generator script and seed image renderer
- [ ] Generate a small starter dataset + crops
- [ ] (Optional) Provide training script skeleton for MobileNetV2

## Step 5: Integration & run
- [ ] Add root README with setup/run instructions
- [ ] Add `run_dev.bat` (or equivalent) to start backend + frontend
- [ ] Smoke test backend `/api/health` and `/api/analyze`
- [ ] Smoke test frontend end-to-end

