from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Q
from .models import Article, Category, Tag, Comment, Contex, NewsLetter, Contact


def article_list_view(request):
    """
    Bosh sahifa (index.html) uchun view:
    - Barcha chop etilgan maqolalarni chiqarish
    - Qidiruv (search) va filterlarni qayta ishlash
    - Yon panel uchun Kategoriyalar va Teglarni uzatish
    """
    # Chop etilgan barcha maqolalarni saralab olish (eng yangilari birinchi)
    articles = Article.objects.filter(published=True).order_by('-created_at')
    categories = Category.objects.all()
    tags = Tag.objects.all()

    # 1. Qidiruv funksiyasi (?q=soz)
    search_query = request.GET.get('q')
    if search_query:
        articles = articles.filter(
            Q(title__icontains=search_query) | Q(intro__icontains=search_query)
        )

    # 2. Kategoriya bo'yicha filter (?category=id)
    category_id = request.GET.get('category')
    if category_id:
        articles = articles.filter(categories__id=category_id)

    # 3. Teg bo'yicha filter (?tag=id)
    tag_id = request.GET.get('tag')
    if tag_id:
        articles = articles.filter(tags__id=tag_id)

    context = {
        'articles': articles,  # Templateda: articles.first, slice:"1:5" kabi ishlatiladi
        'categories': categories,  # Kategoriyalar ro'yxati
        'tags': tags,  # Teglar ro'yxati
    }
    return render(request, 'index.html', context)


def article_detail_view(request, pk):
    """
    Bitta maqolaning batafsil sahifasi (detail-page.html)
    """
    article = get_object_or_404(Article, pk=pk, published=True)

    # Ko'rishlar sonini oshirish
    article.views += 1
    article.save(update_fields=['views'])

    # Maqolaga tegishli context ob'ektlari (qo'shimcha rasmlar va matnlar)
    article_contexts = Contex.objects.filter(article_id=article)

    # Yon panel va tavsiyalar uchun ma'lumotlar
    popular_categories = Category.objects.all()[:6]
    popular_news = Article.objects.filter(published=True).order_by('-views')[:4]
    related_articles = Article.objects.filter(published=True, categories__in=article.categories.all()).exclude(pk=article.pk).distinct()[:2]
    all_tags = Tag.objects.all()

    # Izoh qoldirish bo'limi (POST)
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        if full_name and email and message:
            comment = Comment.objects.create(
                full_name=full_name,
                email=email,
                message=message,
                published=True
            )
            article.comments = comment
            article.save()
            messages.success(request, "Izohingiz qabul qilindi!")
            return redirect('article_detail', pk=article.pk)

    context = {
        'article': article,
        'article_contexts': article_contexts,
        'popular_categories': popular_categories,
        'popular_news': popular_news,
        'related_articles': related_articles,
        'all_tags': all_tags,
    }
    return render(request, 'detail-page.html', context)

    context = {
        'article': article,
        'article_contexts': article_contexts,
    }
    return render(request, 'detail-page.html', context)


def newsletter_subscribe_view(request):
    """
    Templatedagi Newsletter (Obuna bo'lish) formasini qabul qiluvchi view
    """
    if request.method == 'POST':
        email = request.POST.get('email')
        if email:
            if not NewsLetter.objects.filter(email=email).exists():
                NewsLetter.objects.create(email=email)
                messages.success(request, "Muvaffaqiyatli obuna bo'ldingiz!")
            else:
                messages.info(request, "Siz allaqachon obuna bo'lgansiz.")

    # So'rov kelgan sahifaga qaytaradi (Referer)
    return redirect(request.META.get('HTTP_REFERER', 'article_list'))


def contact_view(request):
    """
    Aloqa (Contact) sahifasi
    """
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number', '')
        subject = request.POST.get('subject', '')
        text = request.POST.get('text')

        if full_name and email and text:
            Contact.objects.create(
                full_name=full_name,
                email=email,
                phone_number=phone_number,
                subject=subject,
                text=text
            )
            messages.success(request, "Xabaringiz yuborildi!")
            return redirect('contact')

    return render(request, 'contact.html')