'''
    A python program to generate all combinations of well formed parentheses
    for given number.
'''
import itertools

def parentheses_combo_generator(n):
    '''
        Takes in the number of parentheses
        and returns a list of all possible
        combinations.
    '''
    para_list = [''.join(p) for p in itertools.product('()',repeat=n*2)]
    return para_list

def is_valid_para(para):
    '''
        Takes in a str repr of para and
        returns True if valid para and
        otherwise False.
    '''
    if para.startswith(')'):
        return False
    
    st = []
    
    for p in para:
        if p == '(':
            st.append(p)
        else:
            if len(st) == 0:
                return False
            else:
                st.pop()
    
    if len(st) == 0:
        return True
    else:
        return False

def valid_para_combos(n):
    '''
        Takes in the number of parentheses
        and returns a list of all valid
        possible combinations.
    '''
    all_possible = parentheses_combo_generator(n)
    valid_possible = [para for para in all_possible if is_valid_para(para)]
    return valid_possible

if __name__ == "__main__":
    valid_possible_para_combos = valid_para_combos(1)
    print(*valid_possible_para_combos)