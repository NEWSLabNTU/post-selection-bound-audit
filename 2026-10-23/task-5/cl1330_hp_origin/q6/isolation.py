"""An isolated namespace is an external prerequisite, not inferred by probing a sealed leaf."""
from q6 import need,path,separate

class Ordinary:
    def __init__(self,plan,authority):
        self.plan,self.authority=plan,authority
    def allow(self,*names):
        separate(self.plan.leaf,self.plan.scopes)
        need(self.authority.isolated(self.plan) is True)
        for item in names:
            p=path(item)
            need(any(path(root)==p or path(root) in p.parents for root in self.plan.scopes))
        return True

def guard(namespace,*names):
    need(isinstance(namespace,Ordinary))
    return namespace.allow(*names)
