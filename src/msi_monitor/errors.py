class MonitorError(RuntimeError):
    """A monitor operation failed safely."""


class DeviceUnavailable(MonitorError):
    """The monitor HID controller is not available on this host."""


class VerificationFailed(MonitorError):
    """The monitor accepted a write but read back a different value."""
