from sqlalchemy.orm import Session
from models import Warehouse, Package, Waybill, Truck

def init_mock_data(db: Session):
    wh_hn = Warehouse(warehouse_name="Kho Hà Nội Tổng", location="Giải Phóng, Hà Nội")
    wh_hcm = Warehouse(warehouse_name="Kho Sài Gòn Đông", location="Quận 9, TP. HCM")
    db.add_all([wh_hn, wh_hcm])
    db.commit()

    truck_a = Truck(license_plate="29C-12345")
    truck_b = Truck(license_plate="51D-67890")
    db.add_all([truck_a, truck_b])
    db.commit()

    pkg_1 = Package(package_code="PKG-001", weight=15.5, warehouse_id=wh_hn.id)
    pkg_2 = Package(package_code="PKG-002", weight=42.0, warehouse_id=wh_hn.id)
    pkg_3 = Package(package_code="PKG-003", weight=8.2, warehouse_id=wh_hcm.id)
    db.add_all([pkg_1, pkg_2, pkg_3])
    db.commit()

    waybill_1 = Waybill(tracking_number="TRACK-101", shipping_status="Đang giao", package_id=pkg_1.id)
    waybill_2 = Waybill(tracking_number="TRACK-102", shipping_status="Đã nhận", package_id=pkg_2.id)
    waybill_3 = Waybill(tracking_number="TRACK-103", shipping_status="Chờ xử lý", package_id=pkg_3.id)
    db.add_all([waybill_1, waybill_2, waybill_3])

    truck_a.packages.append(pkg_1)
    truck_a.packages.append(pkg_2)
    truck_b.packages.append(pkg_2)
    truck_b.packages.append(pkg_3)

    db.commit()
    return {"message": "Database initialized successfully"}

def get_all_warehouses(db: Session):
    return db.query(Warehouse).all()

def delete_package_by_id(db: Session, package_id: int):
    pkg = db.query(Package).filter(Package.id == package_id).first()
    if pkg:
        db.delete(pkg)
        db.commit()
        return True
    return False