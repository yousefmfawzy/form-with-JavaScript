from django.test import TestCase

from .models import Menu


class MenuFormTests(TestCase):
    def test_valid_form_is_saved_and_answers_with_json(self):
        response = self.client.post(
            "/", {"item_name": "Pasta", "category": "Main", "description": "With tomato sauce"}
        )
        self.assertEqual(response.json(), {"message": "success"})
        self.assertEqual(Menu.objects.get().item_name, "Pasta")

    def test_incomplete_form_is_not_saved_and_the_errors_are_json(self):
        response = self.client.post("/", {"item_name": " ", "category": "Main", "description": "With tomato sauce"})
        self.assertEqual(response.status_code, 400)
        self.assertEqual(list(response.json()["errors"]), ["item_name"])
        self.assertFalse(Menu.objects.exists())
