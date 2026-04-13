
def dynamic_doc(**kwargs):
    def decorator(func):
        func.__doc__ = func.__doc__.format(**kwargs)
        return func
    return decorator