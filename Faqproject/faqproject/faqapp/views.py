from django.shortcuts import render, redirect, get_object_or_404
from .models import FAQ


# PAGE 1
def home(request):

    faqs = FAQ.objects.all().order_by('-id')

    return render(
        request,
        'faqapp/home.html',
        {'faqs': faqs}
    )


# PAGE 2
def manage_faq(request):

    faqs = FAQ.objects.all().order_by('-id')

    return render(
        request,
        'faqapp/manage.html',
        {'faqs': faqs}
    )


# PAGE 3
def faq_form(request):

    if request.method == "POST":

        faq_id = request.POST.get("faq_id")

        if faq_id:

            faq = FAQ.objects.get(id=faq_id)

            faq.question = request.POST.get("question")
            faq.answer = request.POST.get("answer")

            faq.save()

        else:

            FAQ.objects.create(
                question=request.POST.get("question"),
                answer=request.POST.get("answer")
            )

        return redirect('/')

    return render(
        request,
        'faqapp/form.html'
    )


def edit_faq(request, id):

    faq = get_object_or_404(FAQ, id=id)

    if request.method == "POST":

        faq.question = request.POST.get("question")
        faq.answer = request.POST.get("answer")

        faq.save()

        return redirect('/')

    return render(
        request,
        'faqapp/form.html',
        {'faq': faq}
    )


def delete_faq(request, id):

    faq = get_object_or_404(FAQ, id=id)

    faq.delete()

    return redirect('/manage/')