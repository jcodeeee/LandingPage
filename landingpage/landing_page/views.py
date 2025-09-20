from django.shortcuts import render

def landing_page(request):
    movies = [
        {"title": "DEMON SLAYER", "image": "demon_slayer.jpg"},
        {"title": "Hunter X Hunter", "image": "hunter_hunter.jpg"},
        {"title": "THE CONJURING", "image": "the_conjuring.jpg"},
        {"title": "SKETCH", "image": "sketch.jpg"},
        {"title": "JUJUTSU KAISEN", "image": "jujutsu.jpg"},
        {"title": "Spy X Family", "image": "spyxfamily.jpg"},
        {"title": "Hunter X Hunter", "image": "hunter_hunter.jpg"},
        {"title": "THE CONJURING", "image": "the_conjuring.jpg"},
        
        
    ]
    return render(request, 'landing_page/index.html', {'movies': movies})