# Import all the models, so that Base has them before being
# imported by Alembic
from app.db.base_class import Base # noqa
from app.models.user import User # noqa
from app.models.support import Category, Brand, Manufacturer # noqa
from app.models.vehicle import VehicleType, VehicleBrand, VehicleModel # noqa
from app.models.supplier import Supplier # noqa
from app.models.part import Part, PartVehicleCompatibility, SupplierPartPrice # noqa
from app.models.inventory import StockMovement # noqa
from app.models.sale import Sale, SaleItem # noqa
from app.models.audit import AuditLog # noqa
