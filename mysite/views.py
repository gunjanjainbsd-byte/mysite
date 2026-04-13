#I have craeted this file-gunjan

# code for video:6
#from django.http import HttpResponse


#def index(request):
    
    #return HttpResponse('''Navigation bar <br> 
    #<a href="https://www.youtube.com/watch?v=lcpqpxVowU0&list=PLu0W_9lII9ah7DDtYtflgwMwpT3xmjXY9&index=12"> DjangoCodeWithHarry</a><br>
    #<a href="https://www.facebook.com/" >Facebook</a><br>
    #<a href="https://www.google.com/">Google</a><br>
    #<a href="https://www.instagram.com/?hl=en">Instagram</a><br>
    #<a href="https://www.linkedin.com/feed/">Linkedin</a><br>)''')



#def about(request):
    #return HttpResponse("About Harry Bhai")



#code for vedio 7
from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    #params = {'name' : 'harry',  'place' : 'mars'}
    #return render(request, 'index.html' , params) 
    return render(request, 'index.html') 
    

    #return HttpResponse("Home")
    
def analyze(request):
    text = request.POST.get('text')
    return HttpResponse("Working 🔥 " + text)
    
def analyze(request):
    #get the text
    djtext = request.POST.get('text','default')
    
    #chaeck checkbox values
    removepunc = request.POST.get('removepunc','off')
  
    
    fullcaps = request.POST.get('fullcaps','off')
    newlineremover = request.POST.get('newlineremover','off')
    extraspaceremover = request.POST.get('extraspaceremover','off')
    charcount = request.POST.get('charcount','off')
    
    #chaeck with chaeckbox is on
    if removepunc == "on":
        punctuations =  '''":"()S--=;'/<>$%^*!@#$%^&*><:"'''
        analyzed =""
        for char in djtext:
            if char not in punctuations:
                analyzed = analyzed + char        
        params={'purpose':'Removed punctuations', 'analyzed_text':analyzed}
        djtext = analyzed
        #analyze the text
        #return render(request, 'analyze.html', params)
    
    elif(fullcaps=="on"):
        analyzed = ""
        for char in djtext:
            analyzed = analyzed + char.upper()
        params={'purpose':'changed to Uppercase', 'analyzed_text':analyzed}
        djtext = analyzed
        #analyze the text
        #return render(request, 'analyze.html', params)
    
    elif(newlineremover=="on"):
        analyzed = ""
        for char in djtext:
            if char !="\n":
                analyzed = analyzed + char
                
        params={'purpose':'Removed Newlines', 'analyzed_text':analyzed}
        djtext = analyzed
        #analyze the text
        #return render(request, 'analyze.html', params)
    
    elif(extraspaceremover=="on"):
        analyzed = ""
        for index, char in enumerate(djtext):
            if index == len(djtext) - 1:
                 analyzed = analyzed + char
                
            elif not (djtext[index] == " " and djtext[index+1] == " "):
                 analyzed = analyzed + char
                
        
           
        params={'purpose':'changed to Uppercase', 'analyzed_text':analyzed}
        djtext = analyzed
        #analyze the text
        #return render(request, 'analyze.html', params)
    
    elif(charcount=="on"):
        count = 0
        for char in djtext:
            count=count +1
            
        return HttpResponse(f"Total Characters: {count}")    
        params={'purpose':'Character Counting', 'analyzed_text':analyzed}
        #analyze the text
        return render(request, 'analyze.html', params)

    else:
        return HttpResponse("Please select any operation and try again")
    
    return render(request, 'analyze.html', params)
    

#def capfirst(request):
    #return HttpResponse("capitalizefirst")


#def newlineramove(request):
    #return HttpResponse("newlineramove")


#def spaceremove(request):
    #return HttpResponse("spaceremove")


#def charcount(request):
    #return HttpResponse("charcount")

