from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required
from models import Warehouse, Supplier, Product

bp = Blueprint('catalog', __name__)


@bp.get('/warehouses')
@jwt_required()
def warehouses():
    items = Warehouse.query.order_by(Warehouse.code.asc()).all()
    return jsonify(items=[{
        'id': w.id,
        'code': w.code,
        'name': w.name,
        'location': w.location,
        'status': w.status,
    } for w in items])


@bp.get('/suppliers')
@jwt_required()
def suppliers():
    items = Supplier.query.order_by(Supplier.name.asc()).all()
    return jsonify(items=[{
        'id': s.id,
        'name': s.name,
        'contact': s.contact,
        'phone': s.phone,
    } for s in items])


@bp.get('/products-min')
@jwt_required()
def products_min():
    items = Product.query.order_by(Product.sku.asc()).all()
    return jsonify(items=[{
        'id': p.id,
        'sku': p.sku,
        'name': p.name,
        'unit': p.unit,
    } for p in items])
