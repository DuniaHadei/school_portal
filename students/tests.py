from django.test import TestCase, Client
from django.urls import reverse
from rest_framework import status
from .models import Student

class StudentAPITests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_get_students(self):
        """Test retrieving the list of students via API"""
        response = self.client.get('/api/students/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
