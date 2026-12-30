from django.test import TestCase
from django.urls import reverse


class PageRoutesTests(TestCase):
    def test_core_pages_render(self):
        pages = [
            'home',
            'about',
            'activities',
            'contact',
            'offers',
            'pricing',
            'holidays',
            'travels',
            'reviews',
            'blogs',
            'login',
            'register',
            'chats',
        ]

        for page_name in pages:
            with self.subTest(page=page_name):
                response = self.client.get(reverse(page_name))
                self.assertEqual(response.status_code, 200)
