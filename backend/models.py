from datetime import datetime
from sqlalchemy import Enum, ForeignKey
from sqlalchemy.orm import relationship, Mapped, mapped_column
from extensions import db


class Role(db.Model):
    __tablename__ = 'roles'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(db.String(50), unique=True, nullable=False)
    description: Mapped[str | None] = mapped_column(db.String(255))


class User(db.Model):
    __tablename__ = 'users'
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(db.String(100), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(db.String(255), nullable=False)
    full_name: Mapped[str] = mapped_column(db.String(150), nullable=False)
    role_id: Mapped[int] = mapped_column(ForeignKey('roles.id'), nullable=False)
    status: Mapped[str] = mapped_column(Enum('active', 'inactive', name='user_status'), default='active', nullable=False)
    created_at: Mapped[datetime] = mapped_column(db.TIMESTAMP, default=datetime.utcnow, nullable=False)

    role: Mapped[Role] = relationship('Role')


class Warehouse(db.Model):
    __tablename__ = 'warehouses'
    id: Mapped[int] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(db.String(50), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(db.String(150), nullable=False)
    location: Mapped[str | None] = mapped_column(db.String(255))
    status: Mapped[str] = mapped_column(Enum('active', 'inactive', name='warehouse_status'), default='active', nullable=False)
    created_at: Mapped[datetime] = mapped_column(db.TIMESTAMP, default=datetime.utcnow, nullable=False)


class Supplier(db.Model):
    __tablename__ = 'suppliers'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(db.String(150), unique=True, nullable=False)
    contact: Mapped[str | None] = mapped_column(db.String(150))
    phone: Mapped[str | None] = mapped_column(db.String(50))
    email: Mapped[str | None] = mapped_column(db.String(150))
    address: Mapped[str | None] = mapped_column(db.String(255))
    status: Mapped[str] = mapped_column(Enum('active', 'inactive', name='supplier_status'), default='active', nullable=False)


class Product(db.Model):
    __tablename__ = 'products'
    id: Mapped[int] = mapped_column(primary_key=True)
    sku: Mapped[str] = mapped_column(db.String(100), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(db.String(200), nullable=False)
    category: Mapped[str | None] = mapped_column(db.String(100))
    unit: Mapped[str] = mapped_column(db.String(50), default='pcs', nullable=False)
    reorder_level: Mapped[int] = mapped_column(db.Integer, default=0, nullable=False)
    status: Mapped[str] = mapped_column(Enum('active', 'inactive', name='product_status'), default='active', nullable=False)
    created_at: Mapped[datetime] = mapped_column(db.TIMESTAMP, default=datetime.utcnow, nullable=False)


class CurrentStock(db.Model):
    __tablename__ = 'current_stock'
    product_id: Mapped[int] = mapped_column(ForeignKey('products.id'), primary_key=True)
    warehouse_id: Mapped[int] = mapped_column(ForeignKey('warehouses.id'), primary_key=True)
    qty_on_hand: Mapped[int] = mapped_column(db.BigInteger, default=0, nullable=False)
    last_updated: Mapped[datetime] = mapped_column(db.TIMESTAMP, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    product: Mapped[Product] = relationship('Product')
    warehouse: Mapped[Warehouse] = relationship('Warehouse')


class InventoryTransaction(db.Model):
    __tablename__ = 'inventory_transactions'
    id: Mapped[int] = mapped_column(primary_key=True)
    txn_code: Mapped[str] = mapped_column(db.String(50), unique=True, nullable=False)
    product_id: Mapped[int] = mapped_column(ForeignKey('products.id'), nullable=False)
    warehouse_id: Mapped[int] = mapped_column(ForeignKey('warehouses.id'), nullable=False)
    quantity: Mapped[int] = mapped_column(db.BigInteger, nullable=False)
    txn_type: Mapped[str] = mapped_column(Enum('IN', 'OUT', 'ADJUST', name='txn_type'), nullable=False)
    reason: Mapped[str | None] = mapped_column(db.String(255))
    ref_document: Mapped[str | None] = mapped_column(db.String(100))
    supplier_id: Mapped[int | None] = mapped_column(ForeignKey('suppliers.id'))
    created_by: Mapped[int] = mapped_column(ForeignKey('users.id'), nullable=False)
    created_at: Mapped[datetime] = mapped_column(db.TIMESTAMP, default=datetime.utcnow, nullable=False)

    product: Mapped[Product] = relationship('Product')
    warehouse: Mapped[Warehouse] = relationship('Warehouse')
    supplier: Mapped[Supplier | None] = relationship('Supplier')
    user: Mapped[User] = relationship('User')


class AuditLog(db.Model):
    __tablename__ = 'audit_logs'
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int | None] = mapped_column(ForeignKey('users.id'))
    action: Mapped[str] = mapped_column(db.String(50), nullable=False)
    table_name: Mapped[str] = mapped_column(db.String(100), nullable=False)
    record_id: Mapped[int | None] = mapped_column(db.BigInteger)
    details: Mapped[str | None] = mapped_column(db.JSON)
    created_at: Mapped[datetime] = mapped_column(db.TIMESTAMP, default=datetime.utcnow, nullable=False)

    user: Mapped[User | None] = relationship('User')
