from django.test import TestCase
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.exceptions import ValidationError
from .models import Card

class CardModelTest(TestCase):
    def setUp(self):
        # Create dummy image files for testing
        image_file_1 = SimpleUploadedFile("test_image.jpg", b"file_content", content_type="image/jpeg")
        image_file_2 = SimpleUploadedFile("test_image2.jpg", b"file_content", content_type="image/jpeg")

        # Positive test data
        Card.objects.create(
            name="Special Day",
            card_type="Anniversary",
            price=10.00,
            image=image_file_1
        )
        Card.objects.create(
            name="Best Wishes",
            card_type="Anniversary",
            price=12.50,
            image=image_file_2
        )

    # Positive test: Check number of cards
    def test_card_count(self):
        count = Card.objects.count()
        self.assertEqual(count, 2)

    # Positive test: Check attributes
    def test_card_attributes(self):
        card = Card.objects.get(name="Special Day")
        self.assertEqual(card.card_type, "Anniversary")
        self.assertEqual(float(card.price), 10.00)
        self.assertTrue(card.image.name.endswith(".jpg"))

    # Negative test: Missing name
    def test_create_card_without_name(self):
        card = Card(name="", card_type="Birthday", price=5.00)
        with self.assertRaises(ValidationError):
            card.full_clean()  # Trigger validation

    # Negative test: Invalid price (e.g., negative)
    def test_invalid_price(self):
        card = Card(name="Birthday", card_type="Occasion", price=-5.00)
        with self.assertRaises(ValidationError):
            card.full_clean()  # Trigger validation
