# classify/views.py

'''from django.shortcuts import render
from django.core.files.storage import default_storage
from .utils import predict_class

def upload_image(request):
    if request.method == 'POST':
        image_file = request.FILES['image']
        image_path = default_storage.save(image_file.name, image_file)

        pred_class, prob_or_error = predict_class(image_path)
        
        if pred_class is None:
            context = {'error': prob_or_error}
        else:
            context = {'pred_class': pred_class, 'prob': prob_or_error}
        
        return render(request, 'classify/result.html', context)
    
    return render(request, 'classify/upload.html')'''

from django.shortcuts import render
from django.core.files.storage import default_storage
from .utils import predict_class

def upload_image(request):
    if request.method == 'POST':
        image_file = request.FILES.get('image')
        print(image_file)
        if image_file:
            with open(str(image_file), 'wb+') as destination:
                for chunk in image_file.chunks():
                    destination.write(chunk)
            pred_class, prob = predict_class(str(image_file))
            return render(request, 'classify/result.html', {'pred_class': pred_class, 'prob': prob,'is_low': prob < 50})
        else:
            return render(request, 'classify/upload.html', {'error': 'No image uploaded'})
    return render(request, 'classify/upload.html')
