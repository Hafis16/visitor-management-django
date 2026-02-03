from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from .models import Visitor
from django.utils import timezone
from datetime import timedelta

class VisitorApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.checkin_url = '/api/visitors/'
        self.active_url = '/api/visitors/active/'
    
    def test_checkin_visitor(self):
        data = {'name': 'John Doe', 'phone': '1234567890', 'purpose': 'Meeting'}
        response = self.client.post(self.checkin_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Visitor.objects.count(), 1)

    def test_duplicate_active_checkin(self):
        data = {'name': 'John Doe', 'phone': '1234567890', 'purpose': 'Meeting'}
        self.client.post(self.checkin_url, data)
        # Try checking in again
        response = self.client.post(self.checkin_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_checkout_visitor(self):
        data = {'name': 'John Doe', 'phone': '1234567890', 'purpose': 'Meeting'}
        create_response = self.client.post(self.checkin_url, data)
        visit_id = create_response.data['id']
        
        checkout_url = f'/api/visitors/{visit_id}/checkout/'
        response = self.client.post(checkout_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        visitor = Visitor.objects.get(id=visit_id)
        self.assertIsNotNone(visitor.check_out_time)

    def test_list_active_visitors(self):
        # Create one active and one checked out
        self.client.post(self.checkin_url, {'name': 'Active', 'phone': '111', 'purpose': 'A'})
        
        create_res = self.client.post(self.checkin_url, {'name': 'Inactive', 'phone': '222', 'purpose': 'B'})
        visit_id = create_res.data['id']
        self.client.post(f'/api/visitors/{visit_id}/checkout/')

        response = self.client.get(self.active_url)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['phone'], '111')

    def test_search_visitors(self):
        self.client.post(self.checkin_url, {'name': 'Alice', 'phone': '999', 'purpose': 'A'})
        response = self.client.get(f'{self.checkin_url}?search=Alice')
        self.assertEqual(len(response.data), 1)
        
        response = self.client.get(f'{self.checkin_url}?search=Bob')
        self.assertEqual(len(response.data), 0)

    def test_root_redirect(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, status.HTTP_302_FOUND)
        self.assertEqual(response.url, '/api/visitors/')
