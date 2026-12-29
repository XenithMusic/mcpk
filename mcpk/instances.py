import os,json,warnings,shutil
from . import repository
from .debug import *

class InstanceError(Exception):
    pass
class InstanceWarning(Warning):
    pass

defaultInstance = {
    "version":"26.4",
    "loader":"fabric",
    "mods":{
    }
}

class Instance:
    def __init__(self,path):
        self.path = path
        self.modspath = os.path.join(self.path,"mods")
        self.metapath = os.path.join(self.path,"instance.json")
        with open(self.metapath,"r") as f:
            self.meta = json.load(f)
        self.version = self.meta["version"]
        self.loader = self.meta["loader"]
        self.mods:dict[str,dict] = self.meta["mods"]
    def flush(self):
        with open(self.metapath,"w") as f:
            json.dump(self.meta,f,indent=4)
    def addMod(self,mod:repository.Mod,flush=True):
        if mod.name in self.mods:
            self.mods.pop(mod.name)
        if len(mod.results) == 0:
            warn("Expected atleast 1 result from mod compilation, skipping.",repository.ModWarning)
            return
        for jar in mod.results:
            if not os.path.exists(self.modspath):
                warn("Instance does not have a mods folder!",InstanceWarning)
                os.makedirs(self.modspath,exist_ok=True)
            if not os.path.isdir(self.modspath):
                raise InstanceError("Instance has a file named mods, where a directory was expected.")
            shutil.copy2(jar,self.modspath)
        self.mods[mod.name] = {
            "version":mod.version
        }
        if flush: self.flush()
    @classmethod
    def fromDir(self,dir,revoke=False):
        inst = os.path.join(dir,"instance.json")
        if not os.path.exists(inst):
            if revoke:
                raise InstanceError("No instance exists here.")
            with open(inst,"w") as f:
                json.dump(defaultInstance,f,indent=4,separators=(",",":"))
        return Instance(dir)