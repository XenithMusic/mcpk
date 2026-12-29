from . import data,config,packages,instances
from .debug import *
import tomllib,os,urllib.request,tarfile,shutil

class ModError(Exception):
    pass

class RepositoryError(Exception):
    pass

class ModWarning(Warning):
    pass

replacements = {
}

def doReps(v):
    if isinstance(v,str):
        if isinstance(v,str):
            v = str.format(v,**replacements)
        return v
    elif isinstance(v,list):
        return [doReps(x) for x in v]
    elif isinstance(v,dict):
        return {k:doReps(x) for k,x in v.items()}
    return v


def mandGet(d:dict,k,dictname:str,T:type):
    if dictname:
        dictname = f" table '{dictname}'"
    dictname = "repo declaration" + dictname
    try:
        v = d[k]
        if not isinstance(v,T):
            raise RepositoryError(f"Expected field '{k}' in {dictname} to be {T.__name__}; it is {type(v).__name__}")
        return doReps(v)
    except KeyError as e:
        raise RepositoryError(f"Expected field '{k}' in {dictname}.")
def optGet(d:dict,k,default):
    v = d.get(k,default)
    return doReps(v)

class Mod:
    def __init__(self,name,struct):
        self.name = name
        self.struct = struct
        self.desc = struct.get("desc","")
        self.version = struct.get("version","")
        self.prebuilt = struct.get("prebuilt",{})
        self.archive = struct.get("archive",None)
        self.source = struct.get("source",None)
        self.buildoverride = struct.get("build",None)
        self.jars = []
    def install(self,to=None,inst:instances.Instance=None):
        loader = inst.loader
        if loader in self.prebuilt:
            url = self.prebuilt[loader]
            folder = os.path.join(data.buildCache,f"{self.name}")
            prebuilt = os.path.join(folder,"prebuilt")
            jar = os.path.join(prebuilt,os.path.basename(url))
            os.makedirs(prebuilt,exist_ok=True)
            urllib.request.urlretrieve(url,jar)
            self.results = [jar]
        else:
            if loader == None: raise ModError("Loader must be specified to install a mod!")
            if to == None: to = os.getcwd()
            folder = os.path.join(data.buildCache,f"{self.name}")
            extract = os.path.join(folder,"extracted")
            os.makedirs(folder,exist_ok=True)
            if os.path.exists(extract):
                shutil.rmtree(extract,ignore_errors=True)
            os.makedirs(extract,exist_ok=True)
            archive = os.path.join(folder,os.path.basename(self.archive))
            if not os.path.exists(archive):
                urllib.request.urlretrieve(self.archive,archive)
            else:
                info("Using cached package!")
            with tarfile.open(archive,"r") as t:
                t.extractall(extract)
            self.results = packages.makePackage(extract,loader,buildoverride=self.buildoverride)
        if "instance.json" in os.listdir(to):
            inst.addMod(self,flush=False)

class Repository:
    def __init__(self,struct):
        self.dict = struct
        self.repo = self.dict["repo"]
        self.name = self.repo["name"]
        self.mode = self.repo.get("mode","normal")
        self.mods = self.dict["mods"]
        self.mods = {k:Mod(k,v) for k,v in self.mods.items()}
    def installMod(self,mod,inst:instances.Instance):
        if not mod in self.mods:
            raise RepositoryError(f"Repository {self.name} does not contain mod {mod}")
        self.mods[mod].install(inst.path,inst)

if not os.path.exists(data.repos):
    with open(data.repos,"w") as f:
        f.write("[repos]")
with open(data.repos,"rb") as f:
    full = tomllib.load(f)
    if not "repos" in full.keys():
        raise RepositoryError("Repository does not contain a 'repos' table.")
    partial = full["repos"]
    repos:dict[str,Repository] = {}
    for k,v in partial.items():
        version = mandGet(v,"version",f"repos.{k}",int)
        if version < 1:
            raise NotImplementedError("Old repository definition conversion")
        if version > 1:
            raise RepositoryError("Repository is too new!")
        url = mandGet(v,"url",f"repos.{k}",str)
        dnrepo = os.path.join(data.repoDir,k)
        urllib.request.urlretrieve(url,dnrepo)
        with open(dnrepo,"rb") as t:
            repos[k] = Repository(tomllib.load(t))