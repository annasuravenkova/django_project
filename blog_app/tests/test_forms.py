from django.test import TestCase
from blog_app.models import Category
from blog_app.forms import PostForm


class PostFormTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(title='Тестовая категория', slug='testovaya-categoria')

    def test_form_with_valid_data(self):
        form_data = {
            'title': 'Боинг 737',
            'slug': 'boeing-737',
            'content': 'Боинг 737 производится корпорацией Boeing',
            'category': self.category.pk
        }

        form = PostForm(data=form_data)
        self.assertTrue(form.is_valid())

    def test_form_invalid_with_empty_title(self):
        form_data = {
            'title': '',
            'slug': 'boeing-7',
            'content': 'Боинг 737 производится корпорацией Boeing',
            'category': self.category.pk
        }

        form = PostForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('title', form.errors)

    def test_form_invalid_with_empty_content(self):
        form_data = {
            'title': 'Боинг 737',
            'slug': 'boeing-73',
            'content': '',
            'category': self.category.pk
        }

        form = PostForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('content', form.errors)
