from django.test import TestCase
from django.contrib.auth.models import User
from blog_app.models import Category, Post
from django.urls import reverse


class PostViewTest(TestCase):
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

    def test_homepage_status_code(self):
        response = self.client.get(reverse('blog:index_page'))
        self.assertEqual(response.status_code, 200)

    def test_homepage_correct_template(self):
        response = self.client.get(reverse('blog:index_page'))
        self.assertTemplateUsed(response, 'blog/index.html')

    def test_homepage_shows_published_post(self):
        response = self.client.get(reverse('blog:index_page'))
        self.assertContains(response, self.post.title)

    def test_homepage_hides_draft_posts(self):
        Post.objects.create(
            title='Системы вооружения летательных аппаратов',
            slug='sistemy-vooruzhenya-letatelnyh-apparatov',
            content='Системы вооружения можно изучить на кафедрах МАИ',
            author=self.user,
            category=self.category
        )
        response = self.client.get(reverse('blog:index_page'))
        self.assertContains(response, self.post.title)
        self.assertNotContains(response, 'Системы вооружения летательных аппаратов')

    def test_post_detail_page_status_code(self):
        response = self.client.get(reverse('blog:posts_detail', kwargs={'post_slug': self.post.slug}))
        self.assertEqual(response.status_code, 200)

    def test_post_detail_page_context(self):
        response = self.client.get(reverse('blog:posts_detail', kwargs={'post_slug': self.post.slug}))
        self.assertEqual(response.context['post'], self.post)

    def test_post_detail_returns_404(self):
        response = self.client.get(reverse('blog:posts_detail', kwargs={'post_slug': 'invalid_slug'}))
        self.assertEqual(response.status_code, 404)
