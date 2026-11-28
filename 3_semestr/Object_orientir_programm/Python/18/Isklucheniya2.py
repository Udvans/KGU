class TooLargeError (Exception):
    pass
def my_fun (*fun):
    listt=list(fun)
    liskk=[]
    for x in listt:
        if x not in liskk:
            liskk.append(x)

    if liskk == []:
        raise AttributeError('Аргументы не переданы')

    for y in liskk:
        if isinstance(y,float) or isinstance(y,str):
            raise TypeError('Среди нас враги')

    for z in liskk:
        if z>100:
            raise TooLargeError('Очень большое число')
    return(sorted(liskk))
