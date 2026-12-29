
from ..debug import *
class SemverException(Exception):
    pass
class SemverWarning(Warning):
    pass

class Semver:
    elements = []
    pre = []
    build = ""
    def __init__(self,elements,pre,build):
        self.elements = elements
        self.pre = pre
        self.build = build
    @classmethod
    def from_string(cls,string:str):
        string,_,build = string.partition("+")
        string,_,pre = string.partition("-")
        pre = pre.split(".") if pre else []
        try:
            elements = [int(x) for x in string.split(".")]
        except ValueError as e:
            if "invalid literal" in e.args[0]:
                raise SemverException("invalid semver; expected integer elements during primary build segment")
            e.add_note("Unexpected exception while parsing semver.")
            raise e
        if len(elements) == 0:
            warn("semver is empty, it will compare as 0.0.0.",SemverException)
        return Semver(elements,pre,build)

    def __eq__(s,o:Semver):
        p = len(o.elements)-len(s.elements)
        se = s.elements + [0]*max(0,p)
        oe = o.elements + [0]*max(0,-p)
        return se == oe and s.pre == o.pre
    def __ne__(s,o:Semver):
        return not s == o
    def op(s,o:Semver,oper:function,eq:bool=False):
        se = s.elements
        oe = o.elements
        sp = s.pre
        op = o.pre
        # print(se,oe)
        for i in range(max(len(se),len(oe))):
            sv = se[i] if i in range(len(se)) else 0 # 1
            ov = oe[i] if i in range(len(oe)) else 0 # 2
            # print(sv,ov)
            if sv != ov:
                return oper(sv,ov)
        if (len(sp) == 0) ^ (len(op) == 0):
            return oper(len(sp) == 0,len(op) == 0)
        for i in range(max(len(sp),len(op))):
            sv = sp[i] if i in range(len(sp)) else "" # "1"
            ov = op[i] if i in range(len(op)) else "" # "a"
            if sv == ov: continue
            if sv == "": return oper(0,1)
            if ov == "": return oper(1,0)
            svn = sv.isnumeric() # true
            ovn = ov.isnumeric() # false
            if svn^ovn: return oper(not svn,not ovn) # true, return oper(not svn, not ovn), oper(True,False), True < False
            if svn and ovn:
                sv = int(sv)
                ov = int(ov)
            return oper(sv,ov)
        return eq
    def __lt__(s,o:Semver):
        return s.op(o,lambda se,oe : se < oe)
    def __gt__(s,o:Semver):
        return o.op(s,lambda se,oe : se < oe)
    def __le__(s,o:Semver):
        return s.op(o,lambda se,oe : se < oe,True)
    def __ge__(s,o:Semver):
        return o.op(s,lambda se,oe : se < oe,True)
    def __repr__(self):
        core = ".".join(str(x) for x in self.elements)
        pre = ".".join(str(x) for x in self.pre)
        build = self.build
        if pre: pre = "-" + pre
        if build: build = "+" + build
        return core + pre + build