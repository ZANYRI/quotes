import random
from django.shortcuts import redirect, render
from quote.serializers import QuoteSerializer
from quote.forms import QuoteForm, SourceForm
from .models import Quote
from rest_framework.views import APIView
from rest_framework.response import Response

def quote_list(request):

    quote = Quote.objects.all()

    sum_weight = 0
    accum = 0

    for q in quote:
        sum_weight += q.weight
    
    target = random.randint(1, sum_weight)

    for q in quote:
        accum += q.weight
        if accum >= target:
            q.views += 1
            q.save()

            return render(request, "quote_list.html", {"quote": q})

class QuoteVoteAPIView(APIView):
    def post(self, request):
        action = request.data.get('action')
        quote_id = request.data.get('id')

        quote = Quote.objects.get(pk=quote_id)
        if action == 'like':
            quote.likes += 1
        elif action == 'dislike':
            quote.dislikes += 1
        quote.save()

        serializer = QuoteSerializer(quote)
        return Response(serializer.data)
    
from django.shortcuts import render, redirect
from .forms import QuoteForm, SourceForm

def add_quote(request):
    formQ = QuoteForm()
    formS = SourceForm()

    if request.method == "POST":
        if "save_quote" in request.POST:
            formQ = QuoteForm(request.POST)
            if formQ.is_valid():
                formQ.save()
                return redirect('quote_list')

        elif "save_source" in request.POST:
            formS = SourceForm(request.POST)
            if formS.is_valid():
                formS.save()
                return redirect('quote_list')

    return render(request, "add_quote.html", {"formQ": formQ, "formS": formS})



def top_quotes(request):
    sort = request.GET.get('sort', 'likes')  

    if sort == 'likes':
        quotes = Quote.objects.order_by('-likes')[:10]
    elif sort == 'dislikes':
        quotes = Quote.objects.order_by('-dislikes')[:10]
    elif sort == 'views':
        quotes = Quote.objects.order_by('-views')[:10]
    elif sort == 'rating':
        quotes = sorted(Quote.objects.all(), key=lambda q: q.likes - q.dislikes, reverse=True)[:10]
    else:
        quotes = Quote.objects.order_by('-likes')[:10]

    return render(request, "top_quotes.html", {"quotes": quotes, "sort": sort})
