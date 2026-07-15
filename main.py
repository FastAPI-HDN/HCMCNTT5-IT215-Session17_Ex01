from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine, Base, get_db
import services

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Supply Chain Management API")

@app.post("/init-db")
def initialize_database(db: Session = Depends(get_db)):
    return services.init_mock_data(db)

@app.get("/warehouses")
def read_warehouses(db: Session = Depends(get_db)):
    warehouses = services.get_all_warehouses(db)
    return [
        {
            "id": wh.id,
            "name": wh.warehouse_name,
            "location": wh.location,
            "packages": [
                {
                    "id": pkg.id,
                    "code": pkg.package_code,
                    "weight": pkg.weight,
                    "waybill": {
                        "tracking_number": pkg.waybill.tracking_number,
                        "status": pkg.waybill.shipping_status
                    } if pkg.waybill else None
                } for pkg in wh.packages
            ]
        } for wh in warehouses
    ]

@app.delete("/packages/{package_id}")
def delete_package(package_id: int, db: Session = Depends(get_db)):
    success = services.delete_package_by_id(db, package_id)
    if not success:
        raise HTTPException(status_code=404, detail="Package not found")
    return {"message": f"Package {package_id} and its associated Waybill deleted successfully"}