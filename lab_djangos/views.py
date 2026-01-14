from django.shortcuts import render
from .models import Topic
# Create your views here.
def index(request):
    """"Pagina  principal do lab_djangos"""
    return render(request,'lab_djangos/index.html' )

def topics(request):
    """Exibe todos os tópicos."""
    
    topics = Topic.objects.order_by('date_added')
    context = {'topics': topics} 

    return render(request, 'lab_djangos/topics.html',context)

def topic(request, topic_id):
    """Exibe um unico topico e todas as suas entradas."""
    topic = Topic.objects.get(id=topic_id)
    entries = topic.entr_set.order_by('-date_added')
    context = {'topic': topic, 'entries': entries}
    return render(request, 'lab_djangos/topic.html', context)