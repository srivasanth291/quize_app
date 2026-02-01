from django.shortcuts import render,get_object_or_404,redirect
from .models import Quiz,Question,Choice,QuizeAttemt

# Create your views here.
def quize_list(request):
    quizzes = Quiz.objects.filter(is_active=True)
    return render(request,'quize/quizz_list.html',{'quizzes':quizzes})

def quize_detail(request,id):
    quize=get_object_or_404(Quiz,id=id,is_active=True)
    return render(request,'quize/quize_detail.html',{'quize':quize})

def quize_start(request,id):
    quize=get_object_or_404(Quiz,id=id,is_active=True)
    question=Question.objects.filter(quiz=quize).prefetch_related('choice_set')

    if request.method=='POST':
        total=question.count()
        score=0
        for quest in question:
            select=request.POST.get(f'question_{quest.id}')
            print(select)
            if select:
                select_choice=Choice.objects.get(id=select)
                if select_choice.is_correct:
                    score+=1
        QuizeAttemt.objects.create(
            user=request.user,
            quize=quize,
            score=score,
            total=total
        )
        return render(request,'quize/result.html',{
            'quize':quize,
            'total':total,
            'score':score
        })

    return render(request,"quize/question.html",
                  
                {
                    'quize':quize,
                    'questions':question

                })
