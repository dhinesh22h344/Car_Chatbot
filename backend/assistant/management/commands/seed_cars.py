"""
python manage.py seed_cars
Generates 500+ realistic Indian car registrations with full details and service history.
"""

import random
from datetime import date, timedelta
from django.core.management.base import BaseCommand
from assistant.models import Car, ServiceHistory


# ── Indian state/district codes ───────────────────────────────────────────────
STATE_DISTRICTS = {
    'TN': list(range(1, 40)),   # Tamil Nadu
    'MH': list(range(1, 50)),   # Maharashtra
    'KA': list(range(1, 70)),   # Karnataka
    'DL': list(range(1, 12)),   # Delhi
    'KL': list(range(1, 25)),   # Kerala
    'GJ': list(range(1, 35)),   # Gujarat
    'RJ': list(range(1, 30)),   # Rajasthan
    'UP': list(range(1, 95)),   # Uttar Pradesh
    'AP': list(range(1, 40)),   # Andhra Pradesh
    'TS': list(range(1, 20)),   # Telangana
    'WB': list(range(1, 30)),   # West Bengal
    'PB': list(range(1, 25)),   # Punjab
    'HR': list(range(1, 30)),   # Haryana
    'BR': list(range(1, 40)),   # Bihar
    'MP': list(range(1, 55)),   # Madhya Pradesh
    'OR': list(range(1, 30)),   # Odisha
    'AS': list(range(1, 30)),   # Assam
    'CG': list(range(1, 20)),   # Chhattisgarh
    'HP': list(range(1, 15)),   # Himachal Pradesh
    'UK': list(range(1, 20)),   # Uttarakhand
    'JH': list(range(1, 25)),   # Jharkhand
    'GA': [1, 2, 3],            # Goa
}

ALPHA_CHARS = 'ABCDEFGHJKLMNPQRSTUVWXYZ'  # skip I and O (look like 1/0)


def _random_car_number(used: set) -> str:
    for _ in range(100):
        state = random.choice(list(STATE_DISTRICTS.keys()))
        dist  = random.choice(STATE_DISTRICTS[state])
        alpha = ''.join(random.choices(ALPHA_CHARS, k=2))
        num   = random.randint(1, 9999)
        cn    = f'{state}{dist:02d}{alpha}{num:04d}'
        if cn not in used:
            used.add(cn)
            return cn
    raise RuntimeError('Could not generate unique car number')


# ── Names ─────────────────────────────────────────────────────────────────────
FIRST_NAMES = [
    # Tamil
    'Arun', 'Karthik', 'Priya', 'Deepa', 'Muthu', 'Kavitha', 'Suresh', 'Preethi',
    'Dhinesh', 'Vijay', 'Lakshmi', 'Santhosh', 'Divya', 'Balaji', 'Meena', 'Manoj',
    'Saranya', 'Naveen', 'Archana', 'Selvam', 'Geetha', 'Ramesh', 'Anbu', 'Senthil',
    'Keerthana', 'Bharath', 'Sudha', 'Malar', 'Vinoth', 'Nithya', 'Logesh', 'Vignesh',
    'Pavithra', 'Surya', 'Kalai', 'Dharani', 'Kumaran', 'Abinaya', 'Siva', 'Uma',
    # Telugu
    'Venkat', 'Srinivas', 'Padma', 'Sunitha', 'Krishna', 'Swathi', 'Naga', 'Chandu',
    'Anitha', 'Sridhar', 'Hema', 'Ravi', 'Geetha', 'Prasad', 'Vidya', 'Rajesh',
    'Rekha', 'Aditya', 'Mounika', 'Srikanth', 'Lavanya', 'Mahesh', 'Sirisha',
    # Hindi / North Indian
    'Rahul', 'Amit', 'Anjali', 'Rohit', 'Neha', 'Vikas', 'Pooja', 'Sanjay', 'Anita',
    'Alok', 'Ritu', 'Gaurav', 'Shweta', 'Nikhil', 'Aarti', 'Deepak', 'Sunita',
    'Vikram', 'Pallavi', 'Rajiv', 'Meenakshi', 'Ashish', 'Kaveri', 'Manish', 'Poonam',
    'Aakash', 'Priyanka', 'Kunal', 'Sakshi', 'Rohan', 'Divya', 'Arjun', 'Simran',
    'Harsh', 'Sneha', 'Yash', 'Naina', 'Akash', 'Tanya', 'Siddharth', 'Riya',
    # Kannada
    'Gowda', 'Nagesh', 'Girish', 'Suma', 'Kaveri', 'Shashi', 'Usha', 'Prakash',
    'Jayalakshmi', 'Basavaraj', 'Savitha', 'Manjunath', 'Pushpa', 'Nagaraj', 'Shruthi',
    # Malayalam
    'Menon', 'Thomas', 'Nair', 'Anoop', 'Latha', 'Sujith', 'Jaya', 'Biju',
    'Anjali', 'Vinod', 'Reshma', 'Anil', 'Bindhu', 'Sabu', 'Nimisha', 'Jithin',
    # Bengali / East Indian
    'Bimal', 'Ananya', 'Bikash', 'Rupa', 'Sougata', 'Moitreyi', 'Debashis',
    'Puja', 'Arnab', 'Sonali', 'Subhash', 'Mitali', 'Somnath', 'Debasree',
    # Punjabi
    'Gurpreet', 'Harpreet', 'Simranjit', 'Gurjot', 'Manpreet', 'Satinder',
    'Amrit', 'Balvinder', 'Jaspreet', 'Parminder',
    # Marathi
    'Amol', 'Sneha', 'Milind', 'Gauri', 'Saurabh', 'Shruti', 'Vivek', 'Rashmi',
    'Nitin', 'Madhura', 'Omkar', 'Rutuja', 'Abhijit', 'Pranali',
    # Gujarati
    'Harsh', 'Meera', 'Dhruv', 'Riddhi', 'Neel', 'Krupa', 'Parth', 'Janvi',
    'Chirag', 'Prachi', 'Dev', 'Poonam', 'Hetavi', 'Rajan',
]

LAST_NAMES = [
    # Tamil
    'Kumar', 'Krishnan', 'Rajan', 'Sundaram', 'Murugan', 'Pillai', 'Nair',
    'Iyer', 'Iyengar', 'Subramanian', 'Natarajan', 'Annamalai', 'Pandian',
    'Vel', 'Chidambaram', 'Palanisamy', 'Ramasamy', 'Selvaraj', 'Arumugam',
    # Telugu
    'Rao', 'Reddy', 'Naidu', 'Varma', 'Prasad', 'Raju', 'Babu', 'Chowdary',
    'Goud', 'Murthy', 'Sharma', 'Gupta',
    # Hindi / North
    'Sharma', 'Verma', 'Gupta', 'Singh', 'Mishra', 'Tiwari', 'Yadav', 'Dubey',
    'Srivastava', 'Chauhan', 'Pandey', 'Joshi', 'Agarwal', 'Saxena', 'Mehta',
    'Kapoor', 'Khanna', 'Malhotra', 'Bhatia', 'Chawla', 'Anand',
    # South / West
    'Gowda', 'Hegde', 'Kamath', 'Shetty', 'Patel', 'Shah', 'Desai', 'Modi',
    'Kulkarni', 'Joshi', 'Deshpande', 'Patil', 'Pawar', 'Shinde', 'Wagh',
    # East / NE
    'Das', 'Bose', 'Roy', 'Chatterjee', 'Banerjee', 'Ghosh', 'Panda', 'Hazarika',
    'Borah', 'Kalita', 'Deka', 'Barua',
    # Punjab / NW
    'Gill', 'Dhaliwal', 'Sidhu', 'Brar', 'Grewal', 'Sandhu', 'Virk',
    # Others
    'Nair', 'Menon', 'Thomas', 'George', 'Mathew', 'Philip', 'Rathore', 'Thakur',
]


def _random_name() -> str:
    return f'{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}'


# ── Cars catalogue ────────────────────────────────────────────────────────────
CARS_CATALOGUE = [
    # (brand, model, fuel_type, weight)
    ('Maruti Suzuki', 'Swift',          'petrol',   10),
    ('Maruti Suzuki', 'Baleno',         'petrol',   9),
    ('Maruti Suzuki', 'Dzire',          'petrol',   8),
    ('Maruti Suzuki', 'Dzire',          'cng',      5),
    ('Maruti Suzuki', 'Alto K10',       'petrol',   7),
    ('Maruti Suzuki', 'WagonR',         'cng',      6),
    ('Maruti Suzuki', 'WagonR',         'petrol',   5),
    ('Maruti Suzuki', 'Brezza',         'petrol',   8),
    ('Maruti Suzuki', 'Ertiga',         'cng',      5),
    ('Maruti Suzuki', 'Ertiga',         'petrol',   4),
    ('Maruti Suzuki', 'Grand Vitara',   'hybrid',   4),
    ('Maruti Suzuki', 'Fronx',          'petrol',   5),
    ('Maruti Suzuki', 'Celerio',        'cng',      4),
    ('Maruti Suzuki', 'S-Presso',       'cng',      3),
    ('Hyundai',       'Creta',          'petrol',   9),
    ('Hyundai',       'Creta',          'diesel',   7),
    ('Hyundai',       'i20',            'petrol',   8),
    ('Hyundai',       'Venue',          'petrol',   7),
    ('Hyundai',       'Verna',          'petrol',   6),
    ('Hyundai',       'Grand i10 Nios', 'petrol',   5),
    ('Hyundai',       'Alcazar',        'petrol',   4),
    ('Hyundai',       'Tucson',         'diesel',   3),
    ('Tata Motors',   'Nexon',          'petrol',   8),
    ('Tata Motors',   'Nexon',          'diesel',   5),
    ('Tata Motors',   'Nexon EV',       'electric', 6),
    ('Tata Motors',   'Punch',          'petrol',   8),
    ('Tata Motors',   'Punch EV',       'electric', 4),
    ('Tata Motors',   'Altroz',         'petrol',   7),
    ('Tata Motors',   'Harrier',        'diesel',   5),
    ('Tata Motors',   'Safari',         'diesel',   5),
    ('Tata Motors',   'Tiago',          'petrol',   5),
    ('Tata Motors',   'Tiago EV',       'electric', 4),
    ('Tata Motors',   'Tigor',          'cng',      3),
    ('Mahindra',      'Thar',           'diesel',   6),
    ('Mahindra',      'Scorpio N',      'diesel',   6),
    ('Mahindra',      'XUV700',         'diesel',   6),
    ('Mahindra',      'XUV300',         'petrol',   5),
    ('Mahindra',      'Bolero',         'diesel',   5),
    ('Mahindra',      'KUV100',         'petrol',   4),
    ('Mahindra',      'XUV400 EV',      'electric', 4),
    ('Toyota',        'Fortuner',       'diesel',   5),
    ('Toyota',        'Innova Crysta',  'diesel',   6),
    ('Toyota',        'Innova HyCross', 'hybrid',   5),
    ('Toyota',        'Glanza',         'petrol',   5),
    ('Toyota',        'Urban Cruiser',  'petrol',   4),
    ('Toyota',        'Camry',          'hybrid',   3),
    ('Honda',         'City',           'petrol',   6),
    ('Honda',         'Amaze',          'petrol',   5),
    ('Honda',         'Amaze',          'diesel',   3),
    ('Honda',         'Elevate',        'petrol',   5),
    ('Honda',         'WR-V',           'petrol',   4),
    ('Kia',           'Seltos',         'petrol',   7),
    ('Kia',           'Seltos',         'diesel',   5),
    ('Kia',           'Sonet',          'diesel',   6),
    ('Kia',           'Sonet',          'petrol',   5),
    ('Kia',           'Carens',         'diesel',   5),
    ('Kia',           'EV6',            'electric', 3),
    ('MG Motor',      'Hector',         'petrol',   5),
    ('MG Motor',      'Astor',          'petrol',   4),
    ('MG Motor',      'ZS EV',          'electric', 4),
    ('MG Motor',      'Comet EV',       'electric', 3),
    ('MG Motor',      'Gloster',        'diesel',   3),
    ('Jeep',          'Compass',        'diesel',   4),
    ('Jeep',          'Meridian',       'diesel',   3),
    ('Renault',       'Kiger',          'petrol',   4),
    ('Renault',       'Triber',         'petrol',   4),
    ('Renault',       'Kwid',           'petrol',   3),
    ('Nissan',        'Magnite',        'petrol',   4),
    ('Skoda',         'Slavia',         'petrol',   3),
    ('Skoda',         'Kushaq',         'petrol',   4),
    ('Skoda',         'Octavia',        'petrol',   2),
    ('Volkswagen',    'Taigun',         'petrol',   4),
    ('Volkswagen',    'Virtus',         'petrol',   3),
    ('BMW',           '3 Series',       'petrol',   2),
    ('BMW',           'X1',             'petrol',   2),
    ('BMW',           'X3',             'diesel',   2),
    ('Mercedes-Benz', 'C-Class',        'petrol',   2),
    ('Mercedes-Benz', 'GLC',            'petrol',   2),
    ('Audi',          'A4',             'petrol',   2),
    ('Audi',          'Q5',             'petrol',   2),
]

_BRANDS   = [c[0] for c in CARS_CATALOGUE]
_MODELS   = [c[1] for c in CARS_CATALOGUE]
_FUELS    = [c[2] for c in CARS_CATALOGUE]
_WEIGHTS  = [c[3] for c in CARS_CATALOGUE]


def _random_car_spec():
    pick = random.choices(CARS_CATALOGUE, weights=_WEIGHTS, k=1)[0]
    return pick[0], pick[1], pick[2]   # brand, model, fuel


# ── Dates ─────────────────────────────────────────────────────────────────────
def _random_date(start: date, end: date) -> date:
    delta = (end - start).days
    return start + timedelta(days=random.randint(0, delta))


def _insurance_expiry(reg_year: int) -> date | None:
    base = date(reg_year + 1, 1, 1)
    # 20% chance already expired
    if random.random() < 0.20:
        return _random_date(date(2023, 1, 1), date(2025, 4, 30))
    return _random_date(date(2025, 5, 1), date(2027, 12, 31))


def _pollution_expiry(fuel: str) -> date | None:
    if fuel == 'electric':
        return None
    if random.random() < 0.18:
        return _random_date(date(2023, 6, 1), date(2025, 4, 30))
    return _random_date(date(2025, 5, 1), date(2026, 12, 31))


# ── Service data ──────────────────────────────────────────────────────────────
SERVICE_NOTES = [
    'Full service — oil change, air filter, brake check, tyre rotation.',
    'Periodic service — oil & filter replaced, coolant topped up.',
    'Major service — spark plugs, air filter, brake pads, wheel alignment.',
    'AC service, refrigerant refill, cabin filter replaced.',
    'Oil change only. All fluids checked and topped up.',
    'Brake overhaul — pads and discs replaced front and rear.',
    'Tyre rotation + balancing. Alignment adjusted.',
    'Battery replaced. Alternator tested — OK.',
    'Engine tune-up — spark plugs, injector cleaning, throttle body cleaning.',
    'Pre-monsoon service — wipers, seals, undercoating checked.',
    'Annual service — all filters, belts, and fluid flush done.',
    'Clutch plates replaced. Gearbox oil changed.',
]


class Command(BaseCommand):
    help = 'Seed 500 random Indian car records with full details'

    def add_arguments(self, parser):
        parser.add_argument('--count', type=int, default=500,
                            help='Number of car records to generate (default 500)')
        parser.add_argument('--clear', action='store_true',
                            help='Clear all existing Car records before seeding')

    def handle(self, *args, **options):
        count = options['count']

        if options['clear']:
            deleted, _ = Car.objects.all().delete()
            self.stdout.write(self.style.WARNING(f'Cleared {deleted} existing car records.'))

        # Collect numbers already in DB so we don't duplicate
        used_numbers: set = set(Car.objects.values_list('car_number', flat=True))
        created_count = 0

        self.stdout.write(f'Generating {count} car records...')

        for i in range(count):
            brand, model, fuel = _random_car_spec()
            reg_year = random.randint(2015, 2024)

            try:
                car_number = _random_car_number(used_numbers)
            except RuntimeError:
                self.stdout.write(self.style.WARNING('Could not generate more unique numbers — stopping.'))
                break

            car = Car.objects.create(
                car_number=car_number,
                owner_name=_random_name(),
                brand=brand,
                model_name=model,
                fuel_type=fuel,
                registration_year=reg_year,
                insurance_expiry=_insurance_expiry(reg_year),
                pollution_expiry=_pollution_expiry(fuel),
            )

            # Service history — 1 or 2 entries per car
            num_services = random.randint(1, 2)
            base_service = date(reg_year + 1, random.randint(1, 12), random.randint(1, 28))
            for s in range(num_services):
                svc_date = base_service + timedelta(days=s * random.randint(180, 365))
                if svc_date > date.today():
                    svc_date = date.today() - timedelta(days=random.randint(30, 90))
                next_due = svc_date + timedelta(days=random.randint(180, 365))
                ServiceHistory.objects.create(
                    car=car,
                    service_date=svc_date,
                    odometer_reading=random.randint(5000 + s * 10000, 20000 + s * 20000),
                    notes=random.choice(SERVICE_NOTES),
                    next_service_due=next_due,
                )

            created_count += 1
            if (i + 1) % 50 == 0:
                self.stdout.write(f'  {i + 1} records created...')

        total = Car.objects.count()
        self.stdout.write(self.style.SUCCESS(
            f'\nDone! Created {created_count} new cars. Total cars in DB: {total}'
        ))
