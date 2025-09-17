import random
from django.shortcuts import render
from .models import Source, Quote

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

