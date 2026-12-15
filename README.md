# Multi-Hazard Digital Twin
Vijayawada academic research prototype. Not an official disaster warning or navigation service.

## Run locally
Python 3.11 and Node 22 recommended.
```sh
pip install -r requirements.txt
python -m uvicorn backend.main:app --reload
```
In another terminal:
```sh
cd frontend
npm install
npm run dev
```
Copy frontend/.env.example to frontend/.env.local and supply a restricted public Mapbox token. Open http://localhost:5173 and API docs at http://localhost:8000/docs.
```sh
python -m pytest -q
python scripts/acquire_osm.py
```
OSM acquisition requires internet and is opt-in. See docs/data-sources.md.
## Deployment
Render blueprint at root, Vercel project root frontend. Set ALLOWED_ORIGINS to the exact frontend HTTPS origin, and VITE_API_URL to the deployed backend HTTPS origin. No cloud deployment is provisioned yet.
## Limitations
Synthetic drainage and demonstration routes are not surveyed infrastructure or verified safe routes. SWMM and ML adapters require optional dependencies, real inputs and independent validation. Cesium, ArcGIS, live alert ingestion and full browser testing are not yet implemented. No credentials belong in source control.
