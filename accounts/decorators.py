from django.contrib.auth.decorators import user_passes_test


def admin_required(view_func):

    def check_admin(user):
        return user.is_authenticated and user.role and user.role.name == 'Admin'

    decorated_view = user_passes_test(
        check_admin,
        login_url='/',
        redirect_field_name=None
    )(view_func)

    return decorated_view