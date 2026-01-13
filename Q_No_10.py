import string
def clean(a):
    s =string.punctuation
    new=""
    for i in range(len(a)):
        if a[i] in s:
            new+='#'
        else:
            new +=a[i]
    print(new)

clean(a="Tanmay!@$Singhal")