import tomllib,os,subprocess,glob
from . import semver,gradle

class BuildError(Exception):
    pass

class PackageError(Exception):
    pass

replacements = {
    "gradle":gradle.make_exist()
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

def mandGet(d:dict,k,dictname:str,T:type):
    if dictname:
        dictname = f" table '{dictname}'"
    dictname = "package declaration" + dictname
    try:
        v = d[k]
        if not isinstance(v,T):
            raise PackageError(f"Expected field '{k}' in {dictname} to be {T.__name__}")
        return doReps(v)
    except KeyError as e:
        raise PackageError(f"Expected field '{k}' in {dictname}.")
def optGet(d:dict,k,default):
    v = d.get(k,default)
    return doReps(v)

class BuildSystem:
    def __init__(self,table:dict,path):
        self.path = path
        replacements["src-dir"] = self.path
        self.table = table
        self.system = mandGet(table,"system","build",str)
        self.loaders = mandGet(table,"loaders","build",dict)
        match self.system:
            case "shell":
                self.commands = mandGet(table,"commands","build",list)
            case "gradle":
                self.min_gradle = optGet(table,"min_gradle","0.0.0")
                self.gradlew_path = table.get("gradlew-path",f"{os.path.join(self.path,"gradlew")}")
            case "gradlew":
                self.gradlew_path = table.get("gradlew-path",f"{os.path.join(self.path,"gradlew")}")
            case "make":
                self.makefile_path = table.get("makefile-path","./Makefile")
                self.makefile_targets = table.get("makefile-targets",[])
            case "cmake":
                raise NotImplementedError("cmake build system not implemented")
            case "cargo":
                pass
            case _:
                raise PackageError(f"Unrecognized build system {self.system}")
    def find_artifacts(self,loader):
        if not loader in self.loaders: raise BuildError(f"Package does not support loader {loader}")
        loaderdata = self.loaders[loader]
        artifacts = mandGet(loaderdata,"artifacts","build.loaders",str)
        matches = glob.glob(os.path.join(self.path,artifacts))
        matches = [x for x in matches if os.path.isfile(x) and x.endswith(".jar")]
        return matches
    def build(self,loader):
        replacements["src-dir"] = self.path
        cwd = os.getcwd()
        try:
            os.chdir(self.path)
            match self.system:
                case "shell":
                    for cmd in self.commands:
                        try:
                            subprocess.check_call(cmd)
                        except subprocess.CalledProcessError as e:
                            raise BuildError(f"Shell command {cmd} had non-zero exit code {e.returncode}")
                case "gradle":
                    gradlePath = None
                    ver = semver.Semver.from_string(gradle.check_version())
                    min = semver.Semver.from_string(self.min_gradle)
                    if min > ver:
                        gradlePath = self.gradlew_path
                    gradle.run_task("build",gradle=gradlePath)
                case "gradlew":
                    gradle.run_task("build",gradle=self.gradlew_path)
                case "make":
                    subprocess.check_call(["make"] + self.makefile_targets + ["--file",self.makefile_path])
                case "cmake":
                    raise NotImplementedError("cmake")
                case "cargo":
                    subprocess.check_call(["cargo","build","--release"])
                case _:
                    raise BuildError(f"Unrecognized build system {self.system}")
            matches = self.find_artifacts(loader)
            if len(matches) == 0: raise BuildError("Output glob pattern did not yield any .jar files.")
            return matches
        finally:
            os.chdir(cwd)

class Package:
    def __init__(self,path,loader,buildoverride=None):
        lsd = os.listdir(path)
        if len(lsd) == 1:
            path = os.path.join(path,lsd[0])
            lsd = os.listdir(path)
        # print(path,lsd)
        mcpk = os.path.join(path,"mcpk.toml")
        self.name = "*"
        self.desc = "*"
        self.version = "*"
        self.loader = "*"
        buildtable = {}
        if os.path.exists(mcpk):
            self.path = mcpk
            with open(mcpk,"rb") as f:
                self.data = tomllib.load(f)
            self.package = mandGet(self.data,"package","",dict)

            self.name = mandGet(self.package,"name","package",str)
            self.desc = self.package.get("desc","")
            self.version = mandGet(self.package,"version","package",str)
            buildtable = mandGet(self.data,"build","",dict)
            # print("buildtable is",buildtable)
            self.loaders = list(mandGet(buildtable,"loaders","build",dict).keys())

        elif "build.gradle" in lsd or "build.gradle.kts" in lsd:
            buildtable = {
                "system":"gradle",
                "loaders":{
                    loader:{
                        "artifacts":"build/libs/*.jar"
                    }
                }
            }
        else:
            raise PackageError("No auto-detectable build system present, and mcpk.toml was absent.")
        if buildoverride:
            buildtable = buildoverride
        self.builder = BuildSystem(buildtable,path)
    def build(self,loader):
        return self.builder.build(loader)
        
def makePackage(path,loader,buildoverride=None):
    pk = Package(path,loader,buildoverride=buildoverride)
    return pk.build(loader)
