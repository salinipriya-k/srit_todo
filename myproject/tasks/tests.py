from django.test import TestCase

from django.urls import reverse

from .models import Task


class TaskDashboardTests(TestCase):
    def test_dashboard_renders_empty_state(self):
        response = self.client.get(reverse("task_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Your list is a blank canvas.")

    def test_create_update_toggle_and_delete_task(self):
        create_response = self.client.post(
            reverse("create_task"),
            {"title": "Plan a walk", "description": "Take the river path"},
        )
        task = Task.objects.get()
        self.assertRedirects(create_response, reverse("task_list"))
        self.assertEqual(task.title, "Plan a walk")
        self.assertEqual(task.description, "Take the river path")

        update_response = self.client.post(
            reverse("update_task", args=[task.pk]),
            {"title": "Walk by the river", "description": ""},
        )
        task.refresh_from_db()
        self.assertRedirects(update_response, reverse("task_list"))
        self.assertEqual(task.title, "Walk by the river")
        self.assertEqual(task.description, "")

        toggle_response = self.client.post(reverse("toggle_task", args=[task.pk]))
        task.refresh_from_db()
        self.assertRedirects(toggle_response, reverse("task_list"))
        self.assertTrue(task.completed)

        delete_response = self.client.post(reverse("delete_task", args=[task.pk]))
        self.assertRedirects(delete_response, reverse("task_list"))
        self.assertFalse(Task.objects.exists())

    def test_invalid_create_keeps_form_errors_on_dashboard(self):
        response = self.client.post(reverse("create_task"), {"title": "", "description": ""})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "This field is required.")
        self.assertFalse(Task.objects.exists())

    def test_delete_requires_post(self):
        task = Task.objects.create(title="Keep this", description="")

        response = self.client.get(reverse("delete_task", args=[task.pk]))

        self.assertEqual(response.status_code, 405)
        self.assertTrue(Task.objects.filter(pk=task.pk).exists())
