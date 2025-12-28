from flask import Blueprint, request, jsonify
from .models import db, Hero, Power, HeroPower

routes_bp = Blueprint('routes', __name__)

# -------------------- HERO ROUTES --------------------
@routes_bp.route('/heroes', methods=['GET'])
def get_heroes():
    heroes = Hero.query.all()
    return jsonify([hero.to_dict() for hero in heroes])

@routes_bp.route('/heroes/<int:id>', methods=['GET'])
def get_hero(id):
    hero = Hero.query.get(id)
    if not hero:
        return jsonify({'error': 'Hero not found'}), 404
    
    hero_data = {
        'id': hero.id,
        'name': hero.name,
        'super_name': hero.super_name,
        'hero_powers': []
    }
    
    for hero_power in hero.hero_powers:
        hero_data['hero_powers'].append({
            'id': hero_power.id,
            'hero_id': hero_power.hero_id,
            'power_id': hero_power.power_id,
            'strength': hero_power.strength,
            'power': {
                'id': hero_power.power.id,
                'name': hero_power.power.name,
                'description': hero_power.power.description
            }
        })
    
    return jsonify(hero_data)

# -------------------- POWER ROUTES --------------------
@routes_bp.route('/powers', methods=['GET'])
def get_powers():
    powers = Power.query.all()
    return jsonify([power.to_dict() for power in powers])

@routes_bp.route('/powers/<int:id>', methods=['GET'])
def get_power(id):
    power = Power.query.get(id)
    if not power:
        return jsonify({'error': 'Power not found'}), 404
    return jsonify(power.to_dict())

@routes_bp.route('/powers/<int:id>', methods=['PATCH'])
def update_power(id):
    power = Power.query.get(id)
    if not power:
        return jsonify({'error': 'Power not found'}), 404
    
    data = request.get_json()
    if not data or 'description' not in data:
        return jsonify({'errors': ['Description is required']}), 400
    
    try:
        # Update and validate
        power.description = data['description']
        db.session.commit()
        return jsonify(power.to_dict())
    except ValueError as e:
        db.session.rollback()
        return jsonify({'errors': [str(e)]}), 400

# -------------------- HERO_POWER ROUTES --------------------
@routes_bp.route('/hero_powers', methods=['POST'])
def create_hero_power():
    data = request.get_json()
    
    # Check if request body exists
    if not data:
        return jsonify({'errors': ['Request body is required']}), 400
    
    # Check required fields
    required_fields = ['strength', 'power_id', 'hero_id']
    for field in required_fields:
        if field not in data:
            return jsonify({'errors': [f'{field} is required']}), 400
    
    # Check if hero and power exist
    hero = Hero.query.get(data['hero_id'])
    power = Power.query.get(data['power_id'])
    
    if not hero:
        return jsonify({'errors': ['Hero not found']}), 400
    if not power:
        return jsonify({'errors': ['Power not found']}), 400
    
    try:
        hero_power = HeroPower(
            strength=data['strength'],
            hero_id=data['hero_id'],
            power_id=data['power_id']
        )
        
        db.session.add(hero_power)
        db.session.commit()
        
        return jsonify({
            'id': hero_power.id,
            'hero_id': hero_power.hero_id,
            'power_id': hero_power.power_id,
            'strength': hero_power.strength,
            'hero': {
                'id': hero_power.hero.id,
                'name': hero_power.hero.name,
                'super_name': hero_power.hero.super_name
            },
            'power': {
                'id': hero_power.power.id,
                'name': hero_power.power.name,
                'description': hero_power.power.description
            }
        }), 201
        
    except ValueError as e:
        db.session.rollback()
        return jsonify({'errors': [str(e)]}), 400