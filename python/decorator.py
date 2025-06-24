import functools 
user = {'username': 'durai', 'type': 'admin'}

def make_secure(func):
    @functools.wraps(func)
    def secure_function(*args, **kwargs):
        #print(args)
        #print(kwargs)
        if user['type'] == 'admin':
            return func(*args, **kwargs)
        else:
            return f"The user {user['username']} don't have admin previleges"
    
    return secure_function

@make_secure
def get_user_details(designation, name=''):
    return {'name': name if name else 'Cheirmadurai', 'password': '123456','designation': designation}

print(get_user_details('developer'))

# Intername name of a function in python
print(get_user_details.__name__)

print(get_user_details(designation='tester', name='Mani'))