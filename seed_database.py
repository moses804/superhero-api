import sys
import os

# Get the current directory
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

# Now import
from app import create_app
from app.models import db, Hero, Power, HeroPower

app = create_app()

def seed_data():
    with app.app_context():
        print("🔄 Clearing database...")
        db.drop_all()
        db.create_all()
        
        print("�� Adding heroes...")
        heroes = [
            Hero(name='Kamala Khan', super_name='Ms. Marvel'),
            Hero(name='Doreen Green', super_name='Squirrel Girl'),
            Hero(name='Gwen Stacy', super_name='Spider-Gwen'),
            Hero(name='Janet Van Dyne', super_name='The Wasp'),
            Hero(name='Wanda Maximoff', super_name='Scarlet Witch'),
            Hero(name='Carol Danvers', super_name='Captain Marvel'),
            Hero(name='Jean Grey', super_name='Dark Phoenix'),
            Hero(name='Ororo Munroe', super_name='Storm'),
            Hero(name='Kitty Pryde', super_name='Shadowcat'),
            Hero(name='Elektra Natchios', super_name='Elektra')
        ]
        db.session.add_all(heroes)
        db.session.commit()
        print(f"✅ Added {len(heroes)} heroes")
        
        print("⚡ Adding powers...")
        powers = [
            Power(name='super strength', description='gives the wielder super-human strengths and abilities'),
            Power(name='flight', description='gives the wielder the ability to fly through the skies at supersonic speed'),
            Power(name='super human senses', description='allows the wielder to use her senses at a super-human level'),
            Power(name='elasticity', description='can stretch the human body to extreme lengths and flexibility')
        ]
        db.session.add_all(powers)
        db.session.commit()
        print(f"✅ Added {len(powers)} powers")
        
        print("🔗 Adding hero-power relationships...")
        hero_powers = [
            HeroPower(hero_id=1, power_id=2, strength='Strong'),
            HeroPower(hero_id=2, power_id=1, strength='Average'),
            HeroPower(hero_id=3, power_id=3, strength='Weak'),
            HeroPower(hero_id=4, power_id=4, strength='Average'),
        ]
        db.session.add_all(hero_powers)
        db.session.commit()
        print(f"✅ Added {len(hero_powers)} relationships")
        
        print("\n🎉 Database seeded successfully!")
        print(f"📊 Totals: {Hero.query.count()} heroes, {Power.query.count()} powers, {HeroPower.query.count()} relationships")

if __name__ == '__main__':
    seed_data()
