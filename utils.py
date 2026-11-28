def input_validation(prompt: str, valid_type: int | str, min_len: int, max_len: int, valid: bool = False) -> str | int:
    while True:
        try:
            inp = input(f"\n{prompt}: ") if valid_type == str else int(input(f"\n{prompt}: "))
        except ValueError:
            print("Datatype mismatch. Please enter a valid type.")
            continue
        else:
            if type(inp) == str and inp.isdigit():
                print("\nPlease enter a string not number.") 
                continue  
                         
            if not check_length(inp, min_len, max_len,datatype = type(inp)):
                print("\nPlease enter the valid values and follow the rules.")
                continue
        
        break
    
    return inp
       
def check_length(inp: int | str, min_len, max_len, datatype: int | str) -> bool:
    if datatype == str:
        if len(inp) < min_len:
            print(f"\nThe length of the value you entered '{inp}' is less than the minimum length.")
            return False
        elif len(inp) > max_len:
            print(f"\nThe length of the value you entered '{inp}' is more than the maximum length.")
            return False
        else:
            return True
    
    else:
        if inp < min_len:
            print(f"\nThe value you entered '{inp}' is less than the minimum value.")
            return False
        elif inp > max_len:
            print(f"\nThe value you entered '{inp}' is more than the maximum value.")
            return False
        else:
            return True
         


if __name__ == "__main__":
    test = 0
    print(input_validation("Paramesh", str, 0,5,))