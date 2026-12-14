def myFunc():
    print("Hello world")


myFunc()

# print(__name__) #output = module because we run from module file main files

if __name__=="__main__": #we cannot import this
    #if this code is directly executed by running the file its present in
    print("We are directly running this code")
    myFunc()

    print(__name__) #output = module because we run from module file main files