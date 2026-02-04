def user_status(request):
    context = {}

    if request.user.is_authenticated:
        context['user_is_admin'] = (
                request.user.role and
                request.user.role.name == 'Admin'
        )
    else:
        context['user_is_admin'] = False

    return context