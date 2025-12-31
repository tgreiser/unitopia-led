from TDStoreTools import StorageManager
import TDFunctions as TDF

class CaptureExt:
	"""
	CaptureExt description
	"""
	def __init__(self, ownerComp):
		# The component to which this extension is attached
		self.ownerComp = ownerComp

	def StartCapture(self):
		capture = op('capture')
		capture.par.n += 1
		filename = capture.filePath
		op.LOG.Log(f"CaptureExt.StartCapture(): Starting capture to {filename}")

		capture.par.record = True

	def StopCapture(self):
		op.LOG.Log("CaptureExt.StopCapture(): Stopping capture")
		capture = op('capture')
		capture.par.record = False
