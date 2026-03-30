# Given n pairs of parentheses, write a function to generate all combinations of well-formed parentheses.

def generate_parentheses(n):
    result=[]
    
    def combination(current,open_count,close_count):
        if len(current)==2*n:
            result.append(current)
            return
        
        if open_count<n:
            combination(current+'(',open_count+1,close_count)
            
        if close_count<open_count:
            combination(current+')',open_count,close_count+1)
            
    combination('',0,0)
    return result
print(generate_parentheses(3))
        