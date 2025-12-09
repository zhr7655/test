class Link:
    
    def __init__(self,first,rest=None):
        self.first = first
        self.rest = rest

a = Link(1,Link(2,Link(3)))
def print_link(link):
    result = ''
    while link:
        result += ' '+ str(link.first)
        link = link.rest
    print(result)
    
'''def map(f,link):
    if not link:
        return None
    else:
        return Link(f(link.first),map(f,link.rest))
'''
def map(f,link):
    ini = Link(None)
    current_new = ini
    current_old = link
    while current_old:
        current_new.rest = Link(f(current_old.first))
        current_old = current_old.rest 
        current_new = current_new.rest
    return ini.rest

print_link(map(lambda x:x*2,a))

        
