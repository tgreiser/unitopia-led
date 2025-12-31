import TDFunctions as TDF

class SettingsExt:
    def __init__(self, ownerComp):
        self.ownerComp = ownerComp
        self.nodeSettings = op('node_settings')

        TDF.createProperty(self, 'AssetPath', value="", dependable=True, readOnly=False)
        TDF.createProperty(self, 'RecordPath', value="", dependable=True, readOnly=False)

    def ConfigSettings(self):
        op.LOG.Log('SettingsExt.ConfigSettings()')
        print('Settings: Running Config')
        node = var('NODE')
        if node == '':
            node = 'DESK'
        print(f"Settings: Running as node: {node}")

        self.AssetPath = self.nodeSettings[node, 'asset_path'].val
        print(f"Settings: AssetPath: {self.AssetPath}")

        self.RecordPath = self.nodeSettings[node, 'record_path'].val
        print(f"Settings: RecordPath: {self.RecordPath}")
