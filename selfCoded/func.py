def calculator(num_1, num_2, sign="+"):
    if sign == "+":
        return num_1 + num_2
    elif sign == "-":
        return num_1 - num_2
    elif sign == "*":
        return num_1 * num_2
    elif sign == "/":
        if num_2 == 0:
            raise ValueError("Could not be divided by Zero")
        else:
            return num_1 / num_2
    else:
        pass