# GIS data contract
Coordinates use longitude, latitude in EPSG:4326; elevations are metres. The drainage kernel connects each sample to the steepest lower neighbour within a configurable radius. Strictly decreasing elevations prevent cycles. It does not establish actual pipes, capacities or hydraulic connectivity. Input DEM sampling and OSM ingestion remain pending.

Map configuration: copy .env.example to .env.local in the frontend working directory when available. Use restricted public client tokens only. ArcGIS remains a separate integration requirement; Cesium is supplementary. Never commit tokens.
