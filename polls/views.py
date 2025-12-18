from django.shortcuts import render,get_object_or_404
from django.http import HttpResponseRedirect
from .models import Questions,Choice
from django.urls import reverse
from.forms import QuestionForm,ChoiceForm

def index(request):
    quest_list = Questions.objects.all()
    #out = [f"<li><b>{q.question_text}</b></li>" for q in quest_list]
    context = {'questions':quest_list}
    return render(request,"polls/index.html",context)

def upvote(request, question_id, choice_id):
    question = get_object_or_404(Questions, pk = question_id)
    ch = question.choice_set.get(pk=choice_id)
    ch.votes +=1
    ch.save()
    return HttpResponseRedirect(reverse('polls:index'))
 
def downvote(request, question_id, choice_id):
    question = get_object_or_404(Questions, pk = question_id)
    ch = question.choice_set.get(pk=choice_id)
    ch.votes -=1
    ch.save()
    return HttpResponseRedirect(reverse('polls:index'))

def add_question(request):
    if request.method == 'POST':
        question = QuestionForm(request.POST)
        if question.is_valid():
            qtext = request.POST.get('question_text')
            pdate = request.POST.get('pub_date')
            question = Questions(question_text = qtext, pub_date=pdate)
            question.save()
            return HttpResponseRedirect(reverse('polls:index'))
        else:
            return HttpResponseRedirect(reverse('polls:add_question'))
    else:
        question = QuestionForm()
        return render(request, 'polls/add_question.html', {'question':question})
 

def add_choice(request, question_id):
    question = get_object_or_404(Questions, pk = question_id)
    if request.method == 'POST':
        choice = ChoiceForm(request.POST)
        ch_text = request.POST.get('choice_text')
        vts = request.POST.get('votes', 0)
        question.choice_set.create(choice_text=ch_text, votes = vts)
        return HttpResponseRedirect(reverse('polls:index'))
    else:
        choice = ChoiceForm()
        return render(request, 'polls/add_choice.html', {'choice':choice, 'question':question})
 
def choice_delete(rewuest,question_id,choice_id):
    question = get_object_or_404(Questions, pk = question_id)
    ch = question.choice_set.get(pk = choice_id)
    ch.delete()
    return HttpResponseRedirect(reverse('polls:index'))

def delete_question(request,question_id):
   question = get_object_or_404(Questions, pk = question_id) 
   question.delete()
   return HttpResponseRedirect(reverse('polls:index'))

def edit_question(request,question_id):
    edit_quest = get_object_or_404(Questions, pk = question_id)
    quest = edit_quest.question_text
    if request.method == "POST":
        question = QuestionForm(request.POST)
        qtext = request.POST.get('question_text')
        pdate = request.POST.get('pub_date')
        print(qtext,pdate)
        #question = Questions(question_text = qtext, pub_date=pdate)
        edit_quest.question_text = qtext
        edit_quest.pub_date = pdate
        edit_quest.save()
        return HttpResponseRedirect(reverse('polls:index'))
    else:
        question = QuestionForm()
        return render(request, 'polls/edit_question.html', {'question':question,'prev_quest':quest})


