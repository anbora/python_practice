input_str ="anirban is an engineer from guwahati"

def func_magic(input):
    first_name = input.split(" ")[0]
    first_name = first_name.replace("a", "*").replace("i", "").replace("A", "*")

    second_word = input.split(" ")[-2]
    last_word = input.split(" ")[-1].upper()
    print(first_name, second_word, last_word)

func_magic(input_str)







