from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from sqlalchemy import text
from extensions import db

bp = Blueprint('stock', __name__)


def _call_proc(proc_sql: str, params: dict):
    with db.session.begin():
        db.session.execute(text(proc_sql), params)


@bp.post('/in')
@jwt_required()
def stock_in():
    ident = get_jwt_identity()
    data = request.get_json() or {}
    _call_proc(
        'CALL sp_stock_in(:p_product_id, :p_warehouse_id, :p_quantity, :p_user_id, :p_supplier_id, :p_reason, :p_ref_document)',
        {
            'p_product_id': data.get('product_id'),
            'p_warehouse_id': data.get('warehouse_id'),
            'p_quantity': data.get('quantity'),
            'p_user_id': int(ident),
            'p_supplier_id': data.get('supplier_id'),
            'p_reason': data.get('reason'),
            'p_ref_document': data.get('ref_document'),
        },
    )
    return jsonify(message='ok')


@bp.post('/out')
@jwt_required()
def stock_out():
    ident = get_jwt_identity()
    data = request.get_json() or {}
    _call_proc(
        'CALL sp_stock_out(:p_product_id, :p_warehouse_id, :p_quantity, :p_user_id, :p_reason, :p_ref_document)',
        {
            'p_product_id': data.get('product_id'),
            'p_warehouse_id': data.get('warehouse_id'),
            'p_quantity': data.get('quantity'),
            'p_user_id': int(ident),
            'p_reason': data.get('reason'),
            'p_ref_document': data.get('ref_document'),
        },
    )
    return jsonify(message='ok')


@bp.post('/adjust')
@jwt_required()
def stock_adjust():
    ident = get_jwt_identity()
    data = request.get_json() or {}
    _call_proc(
        'CALL sp_stock_adjust_signed(:p_product_id, :p_warehouse_id, :p_signed_delta, :p_user_id, :p_reason, :p_ref_document)',
        {
            'p_product_id': data.get('product_id'),
            'p_warehouse_id': data.get('warehouse_id'),
            'p_signed_delta': data.get('signed_delta'),
            'p_user_id': int(ident),
            'p_reason': data.get('reason'),
            'p_ref_document': data.get('ref_document'),
        },
    )
    return jsonify(message='ok')
