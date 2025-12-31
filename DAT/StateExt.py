from TDStoreTools import StorageManager
import TDFunctions as TDF

class StateExt:
    """
    Manage the application state.
    """
    def __init__(self, ownerComp):
        self.ownerComp = ownerComp
        self.validStates = ['idle', 'recording', 'stopped', 'playing']
        self.State = 'idle'

    def SetState(self, state: str) -> None:
        if state in self.validStates:
            self.State = state
            self.handleStateChange()
        else:
            op.LOG.Log(f"StateExt.SetState(): Invalid state: {state}")
            raise ValueError(f"Invalid state: {state}")
        op.LOG.Log(f"StateExt.SetState(): State set to: {self.State}")

    def handleStateChange(self) -> None:
        match self.State:
            case 'idle':
                print("StateExt.handleStateChange(): Idle")
            case 'recording':
                print("StateExt.handleStateChange(): Recording")
                duration = self.GetDuration()
                self.StartTimer(duration)
                op.CAPTURE.StartCapture()
            case 'playing':
                print("StateExt.handleStateChange(): Playing")
                self.StartTimer(self.GetDuration())
            case 'stopped':
                print("StateExt.handleStateChange(): Stopped")
                op.CAPTURE.StopCapture()
                op('timer_state').par.initialize.pulse()
            case _:
                op.LOG.Log(f"StateExt.handleStateChange(): Invalid state: {self.State}")
                raise ValueError(f"Invalid state: {self.State}")

    def GetDuration(self) -> float:
        return op('seconds')[0]
    
    def StartTimer(self, duration: float) -> None:
        op.LOG.Log(f"StateExt.StartTimer(): Starting timer for {duration} seconds")
        op('timer_state').par.length = duration
        op('timer_state').par.initialize.pulse()
        op('timer_state').par.start.pulse()

    def TimerDone(self) -> None:
        op.LOG.Log("StateExt.TimerDone(): Timer done")
        if self.State == 'recording':
            self.SetState('stopped')
        elif self.State == 'idle':
            self.SetState('stopped')
