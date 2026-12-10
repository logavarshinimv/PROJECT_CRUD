from django.test import TestCase
from django.urls import reverse

from .models import Student


class StudentCrudTests(TestCase):
    def test_home_displays_students(self):
        student = Student.objects.create(
            name="Ada Lovelace",
            email="ada@example.com",
        )

        response = self.client.get(reverse("students:home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, student.name)
        self.assertContains(response, student.email)

    def test_create_update_and_delete_student(self):
        add_response = self.client.post(
            reverse("students:add"),
            {"name": "Grace Hopper", "email": "grace@example.com"},
        )

        self.assertRedirects(add_response, reverse("students:home"))
        student = Student.objects.get(email="grace@example.com")

        update_response = self.client.post(
            reverse("students:update", args=[student.pk]),
            {"name": "Grace Brewster Hopper", "email": "grace@example.com"},
        )
        self.assertRedirects(update_response, reverse("students:home"))
        student.refresh_from_db()
        self.assertEqual(student.name, "Grace Brewster Hopper")

        delete_response = self.client.post(
            reverse("students:delete", args=[student.pk])
        )
        self.assertRedirects(delete_response, reverse("students:home"))
        self.assertFalse(Student.objects.filter(pk=student.pk).exists())

    def test_delete_requires_post(self):
        student = Student.objects.create(
            name="Katherine Johnson",
            email="katherine@example.com",
        )

        response = self.client.get(
            reverse("students:delete", args=[student.pk])
        )

        self.assertEqual(response.status_code, 405)
        self.assertTrue(Student.objects.filter(pk=student.pk).exists())
