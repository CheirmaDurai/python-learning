import functools 

def make_secure(type):
    def decorator(func):
        @functools.wraps(func)
        def secure_function(*args, **kwargs):
            #print(args)
            #print(kwargs)
            if user['type'] == type:
                return func(*args, **kwargs)
            else:
                return f"The user {user['username']} don't have previleges"
        
        return secure_function
    return decorator

@make_secure('admin')
def get_admin_details():
    return {'type': 'Admin', 'name': 'Cheirmadurai', 'password': 'yyyyyyyy'}

@make_secure('user')
def get_user_details():
    return {'type': 'User', 'name': 'Cheirmadurai', 'password': 'xxxxxxxx'}

user = {'username': 'durai', 'type': 'admin'}
print(get_admin_details())


user = {'username': 'durai', 'type': 'user'}
print(get_user_details())

user = {'username': 'durai', 'type': 'guest'}
print(get_user_details())