from TDStoreTools import StorageManager
import TDFunctions as TDF

class LedExt:
	"""
	Extract the LED positions from the LED component.
	"""
	def __init__(self, ownerComp):
		# The component to which this extension is attached
		self.ownerComp = ownerComp

	"""
	TODO - sorting the LED positions by different methods
	"""
