from fastapi import FastAPI

from database import Base, engine

from models.Warehouse  import WarehouseModel
from models.Truck import TruckModel
from models.Package import PackageModel
from models.Waybill import WaybillModel


app = FastAPI()

Base.metadata.create_all(bind=engine)


