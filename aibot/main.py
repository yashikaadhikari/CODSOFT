import re
print("**Chatbot welcomes you**")
name=None
while True:
    x=input("User:").strip().lower()
    
    if re.search(r"\b(hi|hello|hey|good morning|good afternoon|good evening|good night|greetings)\b",x):
        if name==None:
            print("hello.. whats your name?")
        else:
            print(f"hello {name},how can i help you?")    
    elif re.search((r"my name is (\w+)"),x):
        name= re.search((r"my name is (\w+)"),x).group(1).capitalize()
        print(f"Chatbot : hi {name}, nice to meet you")
    elif re.search(r"what is time|time",x):
        from datetime import datetime
        t=datetime.now().strftime("%H:%M:%S")
        print(f"Chatbot :current date and time:{t}")
    elif re.search(r"(\d+)\s*([\+\-\*/])\s*(\d+)",x):
        m= re.search(r"(\d+)\s*([\+\-\*/])\s*(\d+)",x)
        d1=int(m.group(1))
        o=m.group(2)
        d2=int(m.group(3))
        if o=='+':
            result= d1+d2
        elif o=='-':
            result = d1-d2
        elif o=='*':
            result=d1*d2
        elif o=="/":
            if d2 !='0':           
                result=d1/d2  
        
            else:
                print("Chatbot : d2 cant be 0")
        print("Chatbot :",result)
    elif re.search(r"thanks|thankyou",x):
        print("Chatbot : your welcome")
    elif re.search(r"exit|bye|goodbye",x):
        print("Chatbot : goodbye.. feel free to ask any time")
        break
    else:
        print("Chatbot : sorry i dont understand it.. kindly ask something else..")

        