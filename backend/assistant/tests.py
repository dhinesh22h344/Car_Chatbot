from django.test import TestCase
from rest_framework.test import APIClient
from datetime import date
from .models import Car, CarIssue, MaintenanceTip, WarningLight
from .chatbot import detect_intent, process_message


class IntentDetectionTest(TestCase):
    def test_car_number(self):
        self.assertEqual(detect_intent('TN09AB1234'), 'car_lookup')
        self.assertEqual(detect_intent('MH02CG5678'), 'car_lookup')

    def test_greeting(self):
        self.assertEqual(detect_intent('hi'), 'greeting')
        self.assertEqual(detect_intent('Hello'), 'greeting')

    def test_issue(self):
        self.assertEqual(detect_intent('my car is overheating'), 'issue_diagnosis')
        self.assertEqual(detect_intent('car not starting'), 'issue_diagnosis')
        self.assertEqual(detect_intent('brake noise'), 'issue_diagnosis')

    def test_warning_light(self):
        self.assertEqual(detect_intent('what does check engine light mean'), 'warning_light')
        self.assertEqual(detect_intent('battery light is on'), 'warning_light')

    def test_mileage(self):
        self.assertEqual(detect_intent('how to improve mileage'), 'mileage_help')
        self.assertEqual(detect_intent('my car has bad mileage'), 'mileage_help')

    def test_maintenance(self):
        self.assertEqual(detect_intent('when to change engine oil'), 'maintenance_help')
        self.assertEqual(detect_intent('tyre pressure check'), 'maintenance_help')

    def test_insurance(self):
        self.assertEqual(detect_intent('my insurance is expired'), 'insurance_help')
        self.assertEqual(detect_intent('PUC renewal'), 'insurance_help')


class CarLookupTest(TestCase):
    def setUp(self):
        self.car = Car.objects.create(
            car_number='TN09AB9999',
            owner_name='Test Owner',
            model_name='Swift',
            brand='Maruti',
            fuel_type='petrol',
            registration_year=2021,
        )

    def test_found(self):
        result = process_message('TN09AB9999')
        self.assertEqual(result['intent'], 'car_lookup')
        self.assertIsNotNone(result['data'])
        self.assertEqual(result['data']['owner_name'], 'Test Owner')

    def test_not_found(self):
        result = process_message('XX00XX0000')
        self.assertEqual(result['intent'], 'car_lookup')
        self.assertIsNone(result['data'])


class IssueDiagnosisTest(TestCase):
    def setUp(self):
        CarIssue.objects.create(
            issue_name='Engine Overheating',
            symptoms='High temperature',
            possible_causes='Low coolant\nBroken fan',
            solutions='Check coolant\nCall mechanic',
            keywords='overheat,hot,temperature',
        )

    def test_matched(self):
        result = process_message('my car is overheating')
        self.assertEqual(result['intent'], 'issue_diagnosis')
        self.assertIn('Overheating', result['reply'])

    def test_no_match_returns_fallback(self):
        result = process_message('xyzqwerty gibberish blah')
        self.assertEqual(result['intent'], 'fallback')


class WarningLightTest(TestCase):
    def setUp(self):
        WarningLight.objects.create(
            light_name='Oil Pressure Light',
            meaning='Oil pressure is critically low',
            severity='high',
            recommended_action='Stop immediately',
            keywords='oil pressure,oil light',
        )

    def test_matched(self):
        result = process_message('oil pressure light is on')
        self.assertEqual(result['intent'], 'warning_light')
        self.assertIn('Oil Pressure', result['reply'])


class ChatAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_chat_requires_message(self):
        res = self.client.post('/api/chat/', {})
        self.assertEqual(res.status_code, 400)

    def test_chat_greeting(self):
        res = self.client.post('/api/chat/', {'message': 'hello'})
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.data['intent'], 'greeting')

    def test_chat_mileage(self):
        res = self.client.post('/api/chat/', {'message': 'how to improve mileage'})
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.data['intent'], 'mileage_help')

    def test_chat_insurance(self):
        res = self.client.post('/api/chat/', {'message': 'tell me about car insurance'})
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.data['intent'], 'insurance_help')

    def test_suggestions_endpoint(self):
        res = self.client.get('/api/suggestions/')
        self.assertEqual(res.status_code, 200)
        self.assertIn('suggestions', res.data)
        self.assertGreater(len(res.data['suggestions']), 0)

    def test_cars_list(self):
        res = self.client.get('/api/cars/')
        self.assertEqual(res.status_code, 200)

    def test_tips_list(self):
        res = self.client.get('/api/tips/')
        self.assertEqual(res.status_code, 200)

    def test_warning_lights_list(self):
        res = self.client.get('/api/warning-lights/')
        self.assertEqual(res.status_code, 200)
