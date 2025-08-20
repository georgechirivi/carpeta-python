from multiprocessing import context
from django.views.generic import View
from django.shortcuts import render

import blog
import portafolio
import newsletters

class HomeView(View):
    def get(self, request, *args, **kwargs):
        context = {

        }
        return render(request, 'blog/index.html', context)