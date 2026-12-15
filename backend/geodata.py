"""Local GIS file ingestion; no network or credential dependency."""
def read_vector(path):
    import geopandas as gpd
    frame=gpd.read_file(path)
    if frame.crs is None:
        raise ValueError("Source CRS required")
    return frame.to_crs("EPSG:4326")

def sample_dem(path, locations):
    import rasterio
    from rasterio.warp import transform
    with rasterio.open(path) as src:
        if src.crs is None:
            raise ValueError("DEM CRS required")
        if not locations:
            return []
        xs,ys=transform("EPSG:4326",src.crs,[p[0] for p in locations],[p[1] for p in locations])
        return [None if v.mask[0] else float(v[0]) for v in src.sample(zip(xs,ys),masked=True)]
