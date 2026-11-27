check: list[list(int)] = None
edge : int = None

d = deafultdict(list)

for a,b in check: 
      d[a].append(b)

visited = set()
visiting = set()

def full_check(cou):
      if cou in visited: 
            return True 
      if cou in visiting: 
            return False
      
      visiting.add(cou)

      for pre in d[cou]: 
            if not full_check(pre): return False
      
      visited.add(cou)
      visiting.remove(cou)

      return True

for i in range(edge): 
      if not full_check(i): return False 

return True