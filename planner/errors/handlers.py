

'''

def login_required_error_handle(request:Request, ex:LoginRequiredError):
    print("LoginRequiredError exception_handler")
    return RedirectResponse("/user/login", status_code=status.HTTP_303_SEE_OTHER)

def login_required_error_handle2(request:Request, ex:LoginRequiredError2):
    print("LoginRequiredError exception_handler")
    return RedirectResponse("/user/login", status_code=status.HTTP_303_SEE_OTHER)

def custom_error_handle2(request:Request, ex:CustomError):
    print("LoginRequiredError exception_handler")
    return RedirectResponse("/user/login", status_code=status.HTTP_303_SEE_OTHER)
    

def register_exception_handlers(app: FastAPI):
    app.add_exception_handler(어떤Error, 어떤함수)
    app.add_exception_handler(Error1, Error1Handle)
    app.add_exception_handler(Error2, Error2Handle)
    app.add_exception_handler(Error3, Error3Handle)
    app.add_exception_handler(Error4, Error4Handle)
    
'''