from TDStoreTools import StorageManager
import TDFunctions as TDF

class KeyExt:
	"""
	KeyExt description
	"""
	def __init__(self, ownerComp):
		# The component to which this extension is attached
		self.ownerComp = ownerComp

	def OnKeyPress(self, key: str) -> None: 
		op.LOG.Log(f"KeyExt.OnKeyPress(): {key}")
		if key == 'r':
			op.STATE.SetState('recording')
		elif key == 's':
			op.STATE.SetState('stopped')
		elif key == 'p':
			op.STATE.SetState('playing')
