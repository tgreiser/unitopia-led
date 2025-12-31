from datetime import datetime

class LogExt:
    """
    LogExt should log to a file in the LOG folder.
    The file should be named with the current date and node name.
    """
    def __init__(self, ownerComp):
        self.ownerComp = ownerComp
        self.logFile = f'{project.folder}/LOG/{datetime.now().strftime("%Y-%m-%d")}_{self.ownerComp.name}.log'

    def Log(self, message):
        with open(self.logFile, 'a') as f:
            f.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - {message}\n")
