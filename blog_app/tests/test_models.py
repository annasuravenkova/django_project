from django.test import TestCase
from django.contrib.auth.models import User

from blog_app.models import Category, Post


class PostModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='anna', password='QWerty123')
        self.category = Category.objects.create(title='Тестовая категория', slug='testovaya-categoriia')
        self.post = Post.objects.create(
            title='Тестовый заголовок',
            slug='testovy-zagolovok',
            content='Тестовый текст',
            published=True,
            author=self.user,
            category=self.category
        )

    def test_post_fields_creation(self):
        self.assertEqual(self.post.title, 'Тестовый заголовок')
        self.assertEqual(self.post.slug,'testovy-zagolovok')
        self.assertEqual(self.post.content,'Тестовый текст')
        self.assertEqual(self.post.author, self.user)
        self.assertEqual(self.post.category, self.category)
        self.assertTrue(self.post.published)

    def test_post_published_default_value(self):
        draft_post = Post.objects.create(
            title='Авиакатастрофы',
            slug='aviacatastrofy',
            content='Авиакатастрофы происходят редко',
            author=self.user,
            category=self.category
        )
        self.assertFalse(draft_post.published)
