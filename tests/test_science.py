import pytest
def test_dem(tmp_path):
    np=pytest.importorskip("numpy")
    rasterio=pytest.importorskip("rasterio")
    from rasterio.transform import from_origin
    from backend.geodata import sample_dem
    path=tmp_path/"test.tif"
    with rasterio.open(path,"w",driver="GTiff",width=2,height=2,count=1,dtype="float32",crs="EPSG:4326",transform=from_origin(80,17,.1,.1),nodata=-9999) as dst:
        dst.write(np.array([[10,20],[30,40]],dtype="float32"),1)
    assert sample_dem(path,[(80.05,16.95)])==[10]

@pytest.mark.parametrize("kind",["random_forest","xgboost"])
def test_training(kind):
    np=pytest.importorskip("numpy")
    pytest.importorskip("sklearn")
    if kind=="xgboost": pytest.importorskip("xgboost")
    from backend.risk import train_and_evaluate,explain
    X=np.array([[i%3,i%3+0.01*(i//3)] for i in range(120)])
    y=np.array([i%3 for i in range(120)])
    model,encoder,report=train_and_evaluate(X,y,kind)
    assert report["accuracy"]>.8
    pytest.importorskip("shap")
    assert explain(model,X[:2]).values.shape[0]==2
