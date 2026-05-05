def calculate(expr):
    try:
        return eval(expr)
    except:
        return "error"
