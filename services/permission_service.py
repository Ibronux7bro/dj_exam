from permissions_app.models import Permission

def has_permission(user, model_name, action):
   

    try:
        permission = Permission.objects.get(
            role=user.role,
            model_name=model_name
        )
    except Permission.DoesNotExist:
        return False

    return getattr(permission, action, False)


def is_child_role(parent_role, target_role):
    """
    checks if target_role is child of parent_role
    """

    while target_role.parent_role:
        if target_role.parent_role == parent_role:
            return True
        target_role = target_role.parent_role

    return False
    
def can_manage_user(current_user, target_user):
    if current_user == target_user:
        return True

    # لا يمكن إدارة نفس المستوى
    if current_user.role == target_user.role:
        return False

    # فقط الأب يستطيع إدارة الأبناء
    return is_child_role(current_user.role, target_user.role)


def can_change_invoice_status(user):
    return user.role.name == 'Sales Manager'
