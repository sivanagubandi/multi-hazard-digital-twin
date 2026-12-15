# Requirements traceability
Academic decision-support prototype, not an official warning system.
| PPT phase | Acceptance criteria | Status |
|---|---|---|
| GIS | OSM GeoJSON, DEM GeoTIFF, EPSG:4326, downhill synthetic drainage | Pending |
| Physics | PySWMM benchmark and Gaussian plume | Partial: plume kernel |
| ML | XGBoost, Random Forest, SHAP, held-out validation | Pending |
| Routing | NetworkX Dijkstra/A*, blocked edges, no-route handling | Initial implementation |
| Visualization | React, Mapbox, ArcGIS subsurface | Pending |
| Public portal | Verified advisories separated from simulations | Pending |
| QA | Unit, integration, browser, security and benchmark tests | Initial tests |
| Deployment | Free-tier documented deployment | Pending |
Never publish synthetic data as official warnings or guarantee route safety.
