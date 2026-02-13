class myclass:
    __v1=12

    def __privm1(self):
        print("I am in private")

    def notpriv(self):
        print("I am not in private:",myclass.__v1)

obj=myclass()
obj.notpriv()
obj.__privm1