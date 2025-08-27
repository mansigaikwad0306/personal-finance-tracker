from flask import Blueprint, jsonify, request
from .models import db, User, Transaction
from .cache import cache

api = Blueprint('api', __name__)

@api.route('/users', methods=['GET'])
@cache.cached(timeout=60)
def get_users():
    users = User.query.all()
    return jsonify([user.to_dict() for user in users])

@api.route('/transactions', methods=['POST'])
def create_transaction():
    data = request.get_json()
    new_transaction = Transaction(amount=data['amount'], description=data['description'], user_id=data['user_id'])
    db.session.add(new_transaction)
    db.session.commit()
    return jsonify(new_transaction.to_dict()), 201

@api.route('/transactions/<int:transaction_id>', methods=['DELETE'])
def delete_transaction(transaction_id):
    transaction = Transaction.query.get_or_404(transaction_id)
    db.session.delete(transaction)
    db.session.commit()
    return jsonify({'message': 'Transaction deleted'}), 204

@api.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy'}), 200