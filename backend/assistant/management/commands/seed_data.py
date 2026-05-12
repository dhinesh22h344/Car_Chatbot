"""
python manage.py seed_data
Seeds the database with a real-world automotive knowledge base.
"""
from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import date
from assistant.models import Car, CarIssue, MaintenanceTip, WarningLight, ServiceHistory


CARS = [
    # ── Original 4 ────────────────────────────────────────────────────────────
    {
        'car_number': 'TN09AB1234',
        'owner_name': 'Rajesh Kumar',
        'model_name': 'Swift',
        'brand': 'Maruti Suzuki',
        'fuel_type': 'petrol',
        'registration_year': 2020,
        'insurance_expiry': date(2025, 8, 15),
        'pollution_expiry': date(2025, 3, 10),
    },
    {
        'car_number': 'MH02CG5678',
        'owner_name': 'Priya Sharma',
        'model_name': 'Creta',
        'brand': 'Hyundai',
        'fuel_type': 'diesel',
        'registration_year': 2022,
        'insurance_expiry': date(2026, 1, 20),
        'pollution_expiry': date(2025, 9, 5),
    },
    {
        'car_number': 'KA03MN9012',
        'owner_name': 'Arun Nair',
        'model_name': 'Nexon EV',
        'brand': 'Tata Motors',
        'fuel_type': 'electric',
        'registration_year': 2023,
        'insurance_expiry': date(2026, 6, 30),
        'pollution_expiry': None,
    },
    {
        'car_number': 'DL04CF3344',
        'owner_name': 'Sunita Verma',
        'model_name': 'City',
        'brand': 'Honda',
        'fuel_type': 'petrol',
        'registration_year': 2019,
        'insurance_expiry': date(2024, 11, 25),
        'pollution_expiry': date(2024, 12, 1),
    },
    # ── 25 additional cars ────────────────────────────────────────────────────
    {
        'car_number': 'TN07BC2291',
        'owner_name': 'Karthik Rajan',
        'model_name': 'Baleno',
        'brand': 'Maruti Suzuki',
        'fuel_type': 'petrol',
        'registration_year': 2021,
        'insurance_expiry': date(2026, 3, 18),
        'pollution_expiry': date(2025, 11, 20),
    },
    {
        'car_number': 'AP29CD4567',
        'owner_name': 'Lakshmi Devi',
        'model_name': 'Fortuner',
        'brand': 'Toyota',
        'fuel_type': 'diesel',
        'registration_year': 2022,
        'insurance_expiry': date(2025, 7, 10),
        'pollution_expiry': date(2025, 6, 30),
    },
    {
        'car_number': 'KL10EF8823',
        'owner_name': 'Suresh Menon',
        'model_name': 'Innova Crysta',
        'brand': 'Toyota',
        'fuel_type': 'diesel',
        'registration_year': 2020,
        'insurance_expiry': date(2025, 12, 5),
        'pollution_expiry': date(2025, 8, 14),
    },
    {
        'car_number': 'GJ05GH1102',
        'owner_name': 'Meera Patel',
        'model_name': 'Brezza',
        'brand': 'Maruti Suzuki',
        'fuel_type': 'petrol',
        'registration_year': 2023,
        'insurance_expiry': date(2026, 9, 25),
        'pollution_expiry': date(2026, 1, 8),
    },
    {
        'car_number': 'RJ14IJ3340',
        'owner_name': 'Deepak Sharma',
        'model_name': 'Thar',
        'brand': 'Mahindra',
        'fuel_type': 'diesel',
        'registration_year': 2022,
        'insurance_expiry': date(2025, 5, 17),
        'pollution_expiry': date(2025, 4, 22),
    },
    {
        'car_number': 'WB20KL5509',
        'owner_name': 'Ananya Bose',
        'model_name': 'Altroz',
        'brand': 'Tata Motors',
        'fuel_type': 'petrol',
        'registration_year': 2021,
        'insurance_expiry': date(2026, 2, 11),
        'pollution_expiry': date(2025, 10, 3),
    },
    {
        'car_number': 'TS09MN6677',
        'owner_name': 'Venkat Reddy',
        'model_name': 'XUV700',
        'brand': 'Mahindra',
        'fuel_type': 'diesel',
        'registration_year': 2023,
        'insurance_expiry': date(2026, 11, 30),
        'pollution_expiry': date(2026, 5, 19),
    },
    {
        'car_number': 'PB10OP7784',
        'owner_name': 'Gurpreet Singh',
        'model_name': 'Venue',
        'brand': 'Hyundai',
        'fuel_type': 'petrol',
        'registration_year': 2021,
        'insurance_expiry': date(2025, 6, 8),
        'pollution_expiry': date(2025, 5, 2),
    },
    {
        'car_number': 'UP32QR8896',
        'owner_name': 'Rohit Mishra',
        'model_name': 'Scorpio N',
        'brand': 'Mahindra',
        'fuel_type': 'diesel',
        'registration_year': 2022,
        'insurance_expiry': date(2025, 9, 14),
        'pollution_expiry': date(2025, 7, 7),
    },
    {
        'car_number': 'HR26ST9918',
        'owner_name': 'Neha Gupta',
        'model_name': 'i20',
        'brand': 'Hyundai',
        'fuel_type': 'petrol',
        'registration_year': 2020,
        'insurance_expiry': date(2024, 10, 31),  # expired
        'pollution_expiry': date(2024, 9, 15),   # expired
    },
    {
        'car_number': 'MH12UV0023',
        'owner_name': 'Amol Joshi',
        'model_name': 'Seltos',
        'brand': 'Kia',
        'fuel_type': 'petrol',
        'registration_year': 2023,
        'insurance_expiry': date(2026, 4, 20),
        'pollution_expiry': date(2025, 12, 1),
    },
    {
        'car_number': 'TN22VW1145',
        'owner_name': 'Kavitha Sundaram',
        'model_name': 'Punch',
        'brand': 'Tata Motors',
        'fuel_type': 'petrol',
        'registration_year': 2022,
        'insurance_expiry': date(2025, 10, 9),
        'pollution_expiry': date(2025, 7, 25),
    },
    {
        'car_number': 'KA51XY2267',
        'owner_name': 'Ramesh Gowda',
        'model_name': 'Ertiga',
        'brand': 'Maruti Suzuki',
        'fuel_type': 'cng',
        'registration_year': 2021,
        'insurance_expiry': date(2026, 1, 5),
        'pollution_expiry': date(2025, 9, 18),
    },
    {
        'car_number': 'DL08ZA3389',
        'owner_name': 'Anjali Kapoor',
        'model_name': 'EV6',
        'brand': 'Kia',
        'fuel_type': 'electric',
        'registration_year': 2023,
        'insurance_expiry': date(2026, 8, 12),
        'pollution_expiry': None,
    },
    {
        'car_number': 'GJ01AB4401',
        'owner_name': 'Harsh Mehta',
        'model_name': 'Sonet',
        'brand': 'Kia',
        'fuel_type': 'diesel',
        'registration_year': 2021,
        'insurance_expiry': date(2025, 3, 28),  # expired
        'pollution_expiry': date(2025, 2, 10),  # expired
    },
    {
        'car_number': 'MP09BC5512',
        'owner_name': 'Pooja Dubey',
        'model_name': 'Nexon',
        'brand': 'Tata Motors',
        'fuel_type': 'diesel',
        'registration_year': 2020,
        'insurance_expiry': date(2025, 11, 22),
        'pollution_expiry': date(2025, 8, 9),
    },
    {
        'car_number': 'RJ06CD6623',
        'owner_name': 'Vikram Singh Rathore',
        'model_name': 'Hector',
        'brand': 'MG Motor',
        'fuel_type': 'petrol',
        'registration_year': 2022,
        'insurance_expiry': date(2026, 6, 15),
        'pollution_expiry': date(2025, 12, 20),
    },
    {
        'car_number': 'AP16EF7734',
        'owner_name': 'Srikanth Rao',
        'model_name': 'Glanza',
        'brand': 'Toyota',
        'fuel_type': 'petrol',
        'registration_year': 2023,
        'insurance_expiry': date(2026, 7, 4),
        'pollution_expiry': date(2026, 2, 28),
    },
    {
        'car_number': 'KL08GH8845',
        'owner_name': 'Divya Thomas',
        'model_name': 'Jazz',
        'brand': 'Honda',
        'fuel_type': 'petrol',
        'registration_year': 2019,
        'insurance_expiry': date(2024, 8, 20),  # expired
        'pollution_expiry': date(2024, 7, 11),  # expired
    },
    {
        'car_number': 'TN18IJ9956',
        'owner_name': 'Muthu Krishnan',
        'model_name': 'Bolero',
        'brand': 'Mahindra',
        'fuel_type': 'diesel',
        'registration_year': 2018,
        'insurance_expiry': date(2025, 4, 6),
        'pollution_expiry': date(2025, 3, 30),
    },
    {
        'car_number': 'MH04KL0067',
        'owner_name': 'Sneha Kulkarni',
        'model_name': 'WR-V',
        'brand': 'Honda',
        'fuel_type': 'petrol',
        'registration_year': 2020,
        'insurance_expiry': date(2025, 10, 18),
        'pollution_expiry': date(2025, 6, 5),
    },
    {
        'car_number': 'UP80MN1178',
        'owner_name': 'Alok Tiwari',
        'model_name': 'Dzire',
        'brand': 'Maruti Suzuki',
        'fuel_type': 'cng',
        'registration_year': 2021,
        'insurance_expiry': date(2026, 5, 22),
        'pollution_expiry': date(2025, 11, 14),
    },
    {
        'car_number': 'BR01OP2289',
        'owner_name': 'Ritu Kumari',
        'model_name': 'Amaze',
        'brand': 'Honda',
        'fuel_type': 'diesel',
        'registration_year': 2019,
        'insurance_expiry': date(2025, 2, 14),  # expired
        'pollution_expiry': date(2025, 1, 31),  # expired
    },
    {
        'car_number': 'CG04QR3390',
        'owner_name': 'Sanjay Yadav',
        'model_name': 'Grand Vitara',
        'brand': 'Maruti Suzuki',
        'fuel_type': 'hybrid',
        'registration_year': 2023,
        'insurance_expiry': date(2026, 10, 8),
        'pollution_expiry': date(2026, 4, 17),
    },
    {
        'car_number': 'TN38ST4412',
        'owner_name': 'Preethi Anand',
        'model_name': 'Harrier',
        'brand': 'Tata Motors',
        'fuel_type': 'diesel',
        'registration_year': 2022,
        'insurance_expiry': date(2025, 8, 30),
        'pollution_expiry': date(2025, 5, 12),
    },
    {
        'car_number': 'OR02UV5523',
        'owner_name': 'Bikash Panda',
        'model_name': 'Safari',
        'brand': 'Tata Motors',
        'fuel_type': 'diesel',
        'registration_year': 2023,
        'insurance_expiry': date(2026, 12, 1),
        'pollution_expiry': date(2026, 6, 20),
    },
    {
        'car_number': 'AS01VW6634',
        'owner_name': 'Bimal Hazarika',
        'model_name': 'Compass',
        'brand': 'Jeep',
        'fuel_type': 'diesel',
        'registration_year': 2021,
        'insurance_expiry': date(2025, 9, 3),
        'pollution_expiry': date(2025, 7, 19),
    },
    {
        'car_number': 'HP03XY7745',
        'owner_name': 'Manish Thakur',
        'model_name': 'Kuv100',
        'brand': 'Mahindra',
        'fuel_type': 'petrol',
        'registration_year': 2019,
        'insurance_expiry': date(2024, 6, 14),  # expired
        'pollution_expiry': date(2024, 5, 5),   # expired
    },
]

ISSUES = [
    {
        'issue_name': 'Engine Overheating',
        'symptoms': 'Temperature gauge in red zone\nSteam from hood\nBurning smell\nCoolant warning light on',
        'possible_causes': 'Low coolant level\nBroken radiator fan\nFaulty thermostat\nCoolant leak\nBlocked radiator\nBroken water pump',
        'solutions': 'Pull over safely and turn off the engine immediately\nWait 30 minutes before opening the hood\nCheck and top up coolant level\nCheck for visible coolant leaks\nDo NOT open radiator cap when hot\nCall a mechanic if problem persists',
        'keywords': 'overheat,overheating,hot,temperature,steam,coolant,radiator,boiling,smoke from hood',
    },
    {
        'issue_name': 'Car Not Starting',
        'symptoms': "Engine won't crank\nStarter clicks but engine won't start\nNo sound when turning key\nEngine cranks slowly",
        'possible_causes': 'Dead or weak battery\nLoose or corroded battery terminals\nFaulty starter motor\nEmpty fuel tank\nBad ignition switch\nFuel pump failure\nSecurity system issue',
        'solutions': 'Check battery voltage (should be 12.6V+)\nClean battery terminals\nTry jump-starting the car\nCheck if fuel gauge is showing empty\nCheck fuses\nCall a mechanic for starter or fuel pump issues',
        'keywords': 'not start,wont start,dead,crank,click,ignition,no power,not starting,engine dead',
    },
    {
        'issue_name': 'Brake Noise / Squealing',
        'symptoms': 'Squealing or squeaking when braking\nGrinding noise\nVibration when pressing brakes\nCar pulling to one side when braking\nLonger stopping distance',
        'possible_causes': 'Worn brake pads (wear indicators touching rotor)\nDust or rust on brake rotors\nWarped brake rotors\nLow brake fluid\nForeign object stuck in brakes\nFaulty brake caliper',
        'solutions': 'Get brake pads inspected immediately — squealing = warning sign\nReplace brake pads if worn\nCheck brake fluid level and top up if low\nGet rotors resurfaced or replaced if warped\nDo NOT ignore — brakes are critical safety components',
        'keywords': 'brake,brakes,squeal,grind,screech,brake noise,stopping,brake pedal,brake fluid',
    },
    {
        'issue_name': 'Car Vibrating / Shaking',
        'symptoms': 'Steering wheel shakes\nVibration in seat or floor\nShaking at high speed\nVibration when accelerating',
        'possible_causes': 'Unbalanced or flat tyres\nBent wheel rim\nLoose wheel bolts\nWorn out shock absorbers\nEngine mount failure\nBad CV joint\nMisaligned wheels',
        'solutions': 'Check tyre pressure and condition\nGet wheel balancing done\nCheck and tighten wheel bolts\nGet wheel alignment checked\nInspect shock absorbers and engine mounts\nIf CV joint is bad, repair immediately',
        'keywords': 'vibrat,shake,shaking,wobble,steering wheel shakes,bumpy,rough ride',
    },
    {
        'issue_name': 'Battery Issue / Dead Battery',
        'symptoms': 'Car not starting\nDim headlights\nElectronics not working\nBattery warning light\nSlow engine crank',
        'possible_causes': 'Old battery (typically lasts 3–5 years)\nBattery left discharged for long time\nAlternator not charging battery\nParasitic drain (something drawing power when car is off)\nLoose or corroded terminals',
        'solutions': 'Check battery age — replace if over 4 years old\nClean corroded terminals with baking soda and water\nJump-start the car and get battery tested\nGet alternator tested at service centre\nIf battery keeps dying, check for parasitic drain',
        'keywords': 'battery,dead battery,battery light,charging,alternator,jump start,battery warning',
    },
    {
        'issue_name': 'Low Engine Oil / Oil Pressure',
        'symptoms': 'Oil pressure warning light on\nEngine making ticking or knocking sound\nBurning oil smell\nBlue smoke from exhaust\nEngine overheating',
        'possible_causes': 'Oil level too low\nOil leak (from gasket, drain plug, or seals)\nOil not changed on time (degraded oil)\nOil pump failure\nHigh oil consumption (worn piston rings)',
        'solutions': 'Check oil level with dipstick — top up immediately if low\nDo NOT drive with oil pressure light on\nCheck for oil puddles under the car\nChange oil if it is dark and dirty\nGet oil leak inspected and repaired\nIf knocking sound — stop engine immediately and tow to mechanic',
        'keywords': 'oil,engine oil,oil pressure,oil light,knocking,oil leak,dipstick,oil change,low oil',
    },
    {
        'issue_name': 'Air Conditioning Not Cooling',
        'symptoms': 'AC blowing warm air\nWeak airflow from vents\nBad smell when AC is on\nAC making unusual noise',
        'possible_causes': 'Low refrigerant (gas leak)\nDirty cabin air filter\nFaulty compressor\nBlocked condenser\nElectrical issue',
        'solutions': 'Get refrigerant level checked and refilled\nReplace cabin air filter (every 15,000 km)\nGet AC serviced every 2 years\nCheck compressor belt\nAvoid running AC on max immediately after starting',
        'keywords': 'ac,air condition,cooling,not cool,warm air,ac not working,ac compressor,air conditioner',
    },
    {
        'issue_name': 'Flat Tyre / Puncture',
        'symptoms': 'Car pulling to one side\nLoud thump sound\nVibration\nTyre looks flat visually',
        'possible_causes': 'Sharp object (nail, screw) pierced the tyre\nTyre wall damage\nValve stem leak\nTyres over-inflated and burst\nAgeing tyres with cracks',
        'solutions': 'Pull over safely to the left side of road immediately\nSwitch on hazard lights\nReplace with spare tyre (ensure spare is inflated)\nCall roadside assistance if no spare\nGet puncture repaired at nearest tyre shop\nNever drive on a flat tyre — damages rim',
        'keywords': 'puncture,flat tyre,flat tire,tyre,tire,burst,blowout',
    },
]

TIPS = [
    {
        'topic': 'Engine Oil Change',
        'answer': (
            "**When to change engine oil:**\n"
            "• Mineral oil — every 5,000 km or 6 months\n"
            "• Semi-synthetic — every 7,500 km or 9 months\n"
            "• Full synthetic — every 10,000–15,000 km or 1 year\n\n"
            "**How to check oil level:**\n"
            "1. Park on level ground, engine off for 5 minutes\n"
            "2. Pull out the dipstick, wipe clean, reinsert fully\n"
            "3. Remove again and read level — should be between MIN and MAX\n"
            "4. Oil should be amber/brown, NOT black or gritty\n\n"
            "**Tips:**\n"
            "• Always use the grade specified in your owner's manual\n"
            "• Never mix different oil grades\n"
            "• Dark black oil = overdue for change"
        ),
        'keywords': 'oil,engine oil,oil change,motor oil,oil level,dipstick',
    },
    {
        'topic': 'Tyre Pressure & Maintenance',
        'answer': (
            "**Correct tyre pressure:**\n"
            "• Most cars: 30–35 PSI (check sticker on driver door or manual)\n"
            "• Check pressure when tyres are cold (before driving)\n"
            "• Inflate to the recommended level — not max pressure on tyre sidewall\n\n"
            "**Tyre maintenance schedule:**\n"
            "• Check pressure: every 2 weeks\n"
            "• Rotation: every 10,000 km\n"
            "• Wheel balancing: every 10,000 km or when vibrating\n"
            "• Wheel alignment: every 20,000 km or after hitting a pothole\n"
            "• Replace tyres: when tread depth < 2mm, or every 4–5 years\n\n"
            "**Signs of bad tyres:**\n"
            "• Cracks on sidewalls\n"
            "• Uneven tread wear\n"
            "• Bulges or blisters"
        ),
        'keywords': 'tyre,tire,tyre pressure,inflation,wheel,rotation,alignment,balancing,tread',
    },
    {
        'topic': 'Mileage Improvement Tips',
        'answer': (
            "**Top ways to improve your car's fuel efficiency:**\n\n"
            "**Driving Habits:**\n"
            "1. Accelerate and brake smoothly — avoid sudden inputs\n"
            "2. Maintain steady speed (60–80 km/h on highway)\n"
            "3. Use engine braking instead of brakes where possible\n"
            "4. Avoid idling for more than 1–2 minutes — turn off engine\n"
            "5. Plan routes to avoid traffic jams\n\n"
            "**Vehicle Maintenance:**\n"
            "6. Keep tyre pressure at recommended level\n"
            "7. Change air filter regularly (dirty filter = more fuel)\n"
            "8. Use the correct engine oil grade\n"
            "9. Service spark plugs on time\n"
            "10. Keep AC usage minimal in city\n\n"
            "**Other Tips:**\n"
            "11. Remove unnecessary weight from boot\n"
            "12. Remove roof racks when not in use\n"
            "13. Park in shade to reduce AC load\n"
            "14. Use cruise control on highways"
        ),
        'keywords': 'mileage,fuel,efficiency,kmpl,fuel economy,petrol saving,diesel saving,improve mileage,consume more fuel',
    },
    {
        'topic': 'Battery Maintenance',
        'answer': (
            "**Car Battery Tips:**\n\n"
            "**Battery Lifespan:** 3–5 years typically\n\n"
            "**Maintenance:**\n"
            "• Keep terminals clean — wipe with dry cloth regularly\n"
            "• Check for white powder (corrosion) on terminals\n"
            "• Clean corrosion with baking soda + warm water + old brush\n"
            "• Ensure terminals are tightly connected\n\n"
            "**Signs your battery is dying:**\n"
            "• Slow engine crank when starting\n"
            "• Dim headlights and interior lights\n"
            "• Battery warning light on dashboard\n"
            "• Electrical accessories acting up\n\n"
            "**How to extend battery life:**\n"
            "• Drive the car regularly — sitting unused drains the battery\n"
            "• Don't leave accessories on with engine off\n"
            "• Get battery tested every year after 3 years"
        ),
        'keywords': 'battery,car battery,battery maintenance,dead battery,battery life,terminal,corrosion',
    },
    {
        'topic': 'General Car Servicing Schedule',
        'answer': (
            "**Recommended Car Service Intervals:**\n\n"
            "**Every 5,000–10,000 km:**\n"
            "• Engine oil & filter change\n"
            "• Check tyre pressure and condition\n"
            "• Check all fluid levels (brake, coolant, washer)\n\n"
            "**Every 20,000–30,000 km:**\n"
            "• Air filter replacement\n"
            "• Cabin (AC) filter replacement\n"
            "• Brake inspection\n"
            "• Spark plug inspection\n\n"
            "**Every 40,000–60,000 km:**\n"
            "• Spark plug replacement\n"
            "• Timing belt inspection\n"
            "• Coolant flush\n"
            "• Transmission fluid check\n\n"
            "**Every 1 year:**\n"
            "• Full car inspection at authorized service centre\n"
            "• Battery health check\n\n"
            "💡 *Always follow your car manufacturer's service manual for exact intervals.*"
        ),
        'keywords': 'service,servicing,maintenance schedule,service interval,full service,when to service',
    },
    {
        'topic': 'Coolant / Radiator Maintenance',
        'answer': (
            "**Coolant (Antifreeze) Tips:**\n\n"
            "**What coolant does:**\n"
            "Keeps engine at optimal temperature. Prevents overheating in summer and freezing in winter.\n\n"
            "**How to check:**\n"
            "• Check the coolant reservoir (translucent tank near radiator)\n"
            "• Level should be between MIN and MAX lines\n"
            "• Coolant should be green, blue, or orange — NOT rusty or milky\n"
            "• NEVER open radiator cap when engine is hot\n\n"
            "**Service interval:**\n"
            "• Top up as needed\n"
            "• Full coolant flush: every 2 years or 40,000 km\n\n"
            "**Warning signs:**\n"
            "• Temperature gauge rising\n"
            "• Sweet smell from engine\n"
            "• White smoke from exhaust\n"
            "• Milky oil (head gasket failure)"
        ),
        'keywords': 'coolant,radiator,antifreeze,temperature,overheating,water pump,flush',
    },
]

WARNING_LIGHTS = [
    {
        'light_name': 'Check Engine Light (MIL)',
        'meaning': (
            'The Engine Management System has detected a fault. '
            'This could be anything from a loose fuel cap to a serious engine issue. '
            'The ECU stores a fault code that can be read with an OBD2 scanner.'
        ),
        'severity': 'medium',
        'recommended_action': (
            'First, check if the fuel cap is loose and tighten it. '
            'If the light is steady (not flashing), drive to a mechanic soon but not urgently. '
            'If the light is FLASHING, pull over and stop driving — serious misfiring can damage the catalytic converter. '
            'Get the car scanned with an OBD2 tool to read the fault code.'
        ),
        'keywords': 'check engine,engine light,engine warning,mil,malfunction indicator,engine fault,ecu,obd',
    },
    {
        'light_name': 'Battery Warning Light',
        'meaning': (
            'The electrical charging system is not working properly. '
            'Either the battery is not charging, or there is an alternator fault. '
            'You are running on battery power only — it will drain soon.'
        ),
        'severity': 'high',
        'recommended_action': (
            'Turn off all non-essential electrical loads (AC, music, rear defogger). '
            'Drive directly to the nearest service centre — do not make detours. '
            'The car may stall in 15–30 minutes if the alternator has failed. '
            'Get the alternator and battery checked immediately.'
        ),
        'keywords': 'battery light,battery warning,charging,alternator,battery,electrical',
    },
    {
        'light_name': 'Oil Pressure Warning Light',
        'meaning': (
            'Engine oil pressure is critically low. '
            'This is one of the most serious warning lights. '
            'Driving with this light on can destroy your engine within minutes.'
        ),
        'severity': 'high',
        'recommended_action': (
            'STOP the car safely and immediately — pull to the side of the road. '
            'Turn off the engine. '
            'Check oil level with the dipstick. '
            'If oil is low, top up and see if the light goes off. '
            'If oil is fine but light stays on, do NOT restart the engine. '
            'Call a tow truck — oil pump or pressure sensor may be faulty.'
        ),
        'keywords': 'oil pressure,oil light,oil warning,engine oil,low oil,oil pump',
    },
    {
        'light_name': 'Temperature Warning Light (Engine Hot)',
        'meaning': (
            'Engine coolant temperature is too high. '
            'The engine is overheating, which can cause severe damage including warped cylinder head or blown head gasket.'
        ),
        'severity': 'high',
        'recommended_action': (
            'Pull over immediately and turn off the engine. '
            'Do NOT open the radiator cap — you will be scalded. '
            'Wait at least 30 minutes for the engine to cool. '
            'Check coolant level in the reservoir tank (not the radiator). '
            'If coolant is low, top up with water as a temporary measure. '
            'Get the cooling system inspected before driving further.'
        ),
        'keywords': 'temperature,overheat,overheating,coolant,hot engine,temperature light,red temperature',
    },
    {
        'light_name': 'ABS Warning Light',
        'meaning': (
            'Anti-lock Braking System has a fault. '
            'Normal braking still works, but the ABS (which prevents wheel lock during emergency braking) is disabled.'
        ),
        'severity': 'medium',
        'recommended_action': (
            'Normal braking still works — you can drive but be extra careful in wet conditions. '
            'Avoid hard emergency braking. '
            'Get the ABS system scanned at a service centre soon. '
            'Common causes: faulty wheel speed sensor, low brake fluid, or ABS module fault.'
        ),
        'keywords': 'abs,abs light,anti lock,brake system,abs warning',
    },
    {
        'light_name': 'Tyre Pressure Warning (TPMS)',
        'meaning': (
            'One or more tyres have significantly low or high air pressure. '
            'Low pressure increases risk of tyre failure and reduces fuel efficiency.'
        ),
        'severity': 'medium',
        'recommended_action': (
            'Stop at the nearest petrol station and check tyre pressure on all four tyres. '
            'Inflate to the recommended pressure (found on the sticker inside the driver door or owner manual). '
            'Inspect tyres visually for puncture or damage. '
            'If a tyre looks flat, replace with spare immediately.'
        ),
        'keywords': 'tyre pressure,tpms,tyre warning,low tyre,flat tyre,tyre light,tire pressure',
    },
    {
        'light_name': 'Airbag / SRS Warning Light',
        'meaning': (
            'The airbag or Supplemental Restraint System (SRS) has a fault. '
            'Airbags may not deploy in an accident, or could accidentally deploy.'
        ),
        'severity': 'medium',
        'recommended_action': (
            'Get the SRS system scanned at an authorized service centre. '
            'Common causes: faulty clock spring, loose seat belt pretensioner, or sensor fault. '
            'This is a safety-critical system — do not delay getting it fixed.'
        ),
        'keywords': 'airbag,srs,airbag light,airbag warning,supplemental restraint',
    },
    {
        'light_name': 'Service Due / Maintenance Light',
        'meaning': (
            'Your car is due for a scheduled service. '
            'This is a reminder based on distance driven or time since last service — it is not a fault warning.'
        ),
        'severity': 'low',
        'recommended_action': (
            'Book a service appointment at your authorized service centre within the next 1–2 weeks. '
            'The light will be reset by the mechanic after servicing. '
            'Do not ignore it indefinitely — regular servicing extends engine life.'
        ),
        'keywords': 'service due,service light,maintenance light,service reminder,service required',
    },
]


class Command(BaseCommand):
    help = 'Seed database with automotive knowledge base data'

    def handle(self, *args, **kwargs):
        import random
        service_notes = [
            'Full service — oil change, air filter, brake check, tyre rotation.',
            'Oil and filter change. Topped up coolant and brake fluid.',
            'Periodic service — spark plugs replaced, wheel alignment done.',
            'AC service, oil change, battery terminal cleaning.',
            'Major service — timing belt, all filters, brake pads replaced.',
            'Oil change only. Next major service in 10,000 km.',
        ]
        service_dates = [
            date(2024, 3, 10), date(2024, 6, 5), date(2024, 9, 20),
            date(2024, 11, 15), date(2025, 1, 8), date(2025, 3, 22),
        ]
        next_dues = [
            date(2025, 3, 10), date(2025, 6, 5), date(2025, 9, 20),
            date(2025, 11, 15), date(2026, 1, 8), date(2026, 3, 22),
        ]

        self.stdout.write('Seeding Cars...')
        for data in CARS:
            car, created = Car.objects.get_or_create(
                car_number=data['car_number'], defaults=data
            )
            if created:
                idx = random.randint(0, len(service_dates) - 1)
                ServiceHistory.objects.create(
                    car=car,
                    service_date=service_dates[idx],
                    odometer_reading=random.randint(8000, 75000),
                    notes=random.choice(service_notes),
                    next_service_due=next_dues[idx],
                )
                self.stdout.write(f'  + {car}')

        self.stdout.write('Seeding Car Issues...')
        for data in ISSUES:
            obj, created = CarIssue.objects.get_or_create(
                issue_name=data['issue_name'], defaults=data
            )
            if created:
                self.stdout.write(f'  + {obj}')

        self.stdout.write('Seeding Maintenance Tips...')
        for data in TIPS:
            obj, created = MaintenanceTip.objects.get_or_create(
                topic=data['topic'], defaults=data
            )
            if created:
                self.stdout.write(f'  + {obj}')

        self.stdout.write('Seeding Warning Lights...')
        for data in WARNING_LIGHTS:
            obj, created = WarningLight.objects.get_or_create(
                light_name=data['light_name'], defaults=data
            )
            if created:
                self.stdout.write(f'  + {obj}')

        self.stdout.write(self.style.SUCCESS('\nDatabase seeded successfully!'))
