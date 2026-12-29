import os
from . import core as mcpk
from .debug import *

def main():
    import argparse
    ap = argparse.ArgumentParser(prog="mcpk",description="A package manager for building minecraft mods automatically.")
    sp = ap.add_subparsers(title="actions",required=True,dest="action")
    spi= sp.add_parser("install",description="Installs a package.")
    spu= sp.add_parser("uninstall",description="Removes a package.")
    spi.add_argument("package")
    spu.add_argument("package")
    ap.add_argument("-i","--instance",help="sets the instance used for installing mods",default=os.getcwd())
    ap.add_argument("-f","--force",help="forces an operation",action="store_true",default=False)
    args = ap.parse_args()
    inst = mcpk.instances.Instance.fromDir(args.instance,revoke=True)
    try:
        match args.action:
            case "install":
                if args.package in inst.mods and not args.force:
                    raise mcpk.instances.InstanceError("Mod already installed; pass --force to reinstall!")
                info(f"Installing mod {args.package}...")
                mcpk.repository.repos["mcpk-local"].installMod(args.package,inst)
    except Exception as e:
        error(", ".join(str(x) for x in e.args))
    inst.flush()

if __name__ == "__main__":
    main()