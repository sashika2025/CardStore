from django.test import TestCase
from django.urls import reverse
from cards.models import Card

class CardListViewTest(TestCase):
    def setUp(self):
        Card.objects.create(name="Special Day", card_type="Anniversary", price=12.50, image="test_image.jpg")
        Card.objects.create(name="Best Wishes", card_type="Anniversary", price=10.00, image="test_image2.jpg")

    def test_cards_list_page_status_code(self):
        url = reverse('cards_list')  
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_cards_list_contains_card_names(self):
        url = reverse('cards_list')
        response = self.client.get(url)
        self.assertContains(response, "Special Day")
        self.assertContains(response, "QBest Wishes")
    def test_invalid_url_returns_404(self):
        response = self.client.get('/invalid-url/')
        self.assertEqual(response.status_code, 404)

    def test_cards_list_when_no_cards_exist(self):
        Card.objects.all().delete()  # Remove all cards
        url = reverse('cards_list')
        response = self.client.get(url)
        self.assertNotContains(response, "Special Day")
        self.assertNotContains(response, "Best Wishes")
        self.assertContains(response, "No cards available") 
