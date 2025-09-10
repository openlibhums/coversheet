from django.shortcuts import render, get_object_or_404, redirect, reverse
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from submission import models, forms, decorators
from core import files
from plugins.coversheet.models import Coversheet
from security.decorators import article_is_not_submitted, article_edit_user_required, submission_authorised


def manager(request):
    form = forms.DummyManagerForm()

    template = 'coversheet/manager.html'
    context = {
        'form': form,
    }

    return render(request, template, context)


@login_required
@decorators.submission_is_enabled
@article_is_not_submitted
@article_edit_user_required
@submission_authorised
def coversheet_upload(request, article_id):
    article = get_object_or_404(
        models.Article,
        id=article_id,
        journal=request.journal,
    )
    if "coversheet" in request.POST:
        coversheet_form = forms.FileDetails(request.POST)
        uploaded_file = request.FILES.get("file")
        if coversheet_form.is_valid():
            new_file = files.save_file_to_article(
                uploaded_file,
                article,
                request.user,
            )
            new_file.label = coversheet_form.cleaned_data["label"]
            new_file.description = coversheet_form.cleaned_data["description"]
            new_file.save()
            Coversheet.objects.create(
                article=article,
                file=new_file,
            )

        else:
            for field, errors in coversheet_form.errors.items():
                for error in errors:
                    messages.error(
                        request,
                        f"{field}: {error}",
                    )

    else:
        messages.error(
            request,
            "No file selected for upload.",
        )

    return redirect(
        reverse("submit_files", kwargs={"article_id": article_id}),
    )