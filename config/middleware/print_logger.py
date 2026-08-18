class PrintLoggerMiddleware:
    def __init__(self,get_response):
        #This runs once when django start up
        print("Middleware initialized")
        self.get_response =get_response

    def __call__(self,request):
        # --- Before the views run---
        print(id(self))
        print("Before view")

        #pass the request to the next middleware or view
        response = self.get_response(request)

        #--- After the view runs ---
        print("After view")

        return response