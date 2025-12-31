from TDStoreTools import StorageManager
import TDFunctions as TDF

import os
import sys

class StartupExt:
    def __init__(self, ownerComp):
        self.ownerComp = ownerComp

    def AddDependenciesToPath(self):
        dep_path = f'{project.folder}/DEP/PYTHON/'
        norm_dep_path = os.path.normpath(dep_path)
        if norm_dep_path not in sys.path:
            sys.path.insert(0, norm_dep_path)

    def Startup(self):
        self.AddDependenciesToPath()
        print("StartupExt: Startup")
        op.SETTINGS.ConfigSettings()
