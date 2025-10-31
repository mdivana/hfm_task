from django.shortcuts import render
from django.http import JsonResponse
from .forms import SubscriptionForm


subscription_database = {}
submission_counter = 0


def subscription_form_view(request):
    global submission_counter

    if request.method == 'POST':
        form = SubscriptionForm(request.POST)

        if form.is_valid():
            cleaned_data = form.cleaned_data

            submission_counter += 1

            submission_id = f"SUB_{submission_counter:05d}"
            subscription_database[submission_id] = {
                'id': submission_id,
                'first_name': cleaned_data['first_name'],
                'last_name': cleaned_data['last_name'],
                'email': cleaned_data['email'],
                'country': cleaned_data['country'],
                'country_code': cleaned_data.get('country_code', ''),
                'phone': cleaned_data['phone'],
                'experience': cleaned_data['experience'],
                'terms_accepted': cleaned_data['terms_accepted'],
            }

            print("\n" + "="*60)
            print("SUBSCRIPTION DATABASE CONTENTS")
            print("="*60)
            for sub_id, sub_data in subscription_database.items():
                print(f"\nSubmission ID: {sub_id}")
                for key, value in sub_data.items():
                    print(f"  {key}: {value}")
            print("="*60 + "\n")

            return JsonResponse({
                'success': True,
                'submission_id': submission_id,
                'user_name': f"{cleaned_data['first_name']} {cleaned_data['last_name']}"
            })

        else:
            return render(request, 'subscription_form.html', {
                'form': form,
                'form_data': request.POST,
            })

    else:
        form = SubscriptionForm()
        return render(request, 'subscription_form.html', {
            'form': form,
            'form_data': {},
        })
