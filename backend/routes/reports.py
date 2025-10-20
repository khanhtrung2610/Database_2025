from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from extensions import db

bp = Blueprint('reports', __name__)


@bp.get('/current-stock')
@jwt_required()
def current_stock():
    rows = db.session.execute(db.text('SELECT * FROM v_current_stock')).mappings().all()
    return jsonify(items=[dict(r) for r in rows])


@bp.get('/low-stock')
@jwt_required()
def low_stock():
    rows = db.session.execute(db.text('SELECT * FROM v_low_stock')).mappings().all()
    return jsonify(items=[dict(r) for r in rows])


@bp.get('/monthly-in-out')
@jwt_required()
def monthly_in_out():
    rows = db.session.execute(db.text('SELECT * FROM v_monthly_in_out ORDER BY ym DESC'))
    return jsonify(items=[dict(r) for r in rows.mappings().all()])


@bp.get('/top-moving')
@jwt_required()
def top_moving():
    rows = db.session.execute(db.text('SELECT * FROM v_top_moving_products')).mappings().all()
    return jsonify(items=[dict(r) for r in rows])


@bp.get('/weekly-in-out')
@jwt_required()
def weekly_in_out():
    # Aggregate by ISO week using created_at; label as YYYY-WW (ISO year-week)
    sql = db.text(
        """
        SELECT
          DATE_FORMAT(created_at, '%x-%v') AS yw,
          product_id,
          warehouse_id,
          SUM(CASE WHEN txn_type = 'IN' THEN quantity ELSE 0 END) AS qty_in,
          SUM(CASE WHEN txn_type = 'OUT' THEN quantity ELSE 0 END) AS qty_out,
          COUNT(*) AS txn_count
        FROM inventory_transactions
        GROUP BY yw, product_id, warehouse_id
        ORDER BY yw DESC
        """
    )
    rows = db.session.execute(sql).mappings().all()
    return jsonify(items=[dict(r) for r in rows])


@bp.get('/daily-in-out')
@jwt_required()
def daily_in_out():
    sql = db.text(
        """
        SELECT
          DATE(created_at) AS yd,
          product_id,
          warehouse_id,
          SUM(CASE WHEN txn_type = 'IN' THEN quantity ELSE 0 END) AS qty_in,
          SUM(CASE WHEN txn_type = 'OUT' THEN quantity ELSE 0 END) AS qty_out,
          COUNT(*) AS txn_count
        FROM inventory_transactions
        GROUP BY yd, product_id, warehouse_id
        ORDER BY yd DESC
        """
    )
    rows = db.session.execute(sql).mappings().all()
    return jsonify(items=[dict(r) for r in rows])
