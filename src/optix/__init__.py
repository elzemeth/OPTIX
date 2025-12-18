

__version__ = "1.0.0"
__author__ = "OPTIX Team"
__email__ = "contact@optix.dev"
__license__ = "MIT"

try:
    from .core.ocr import OCREngine
except ImportError:
    OCREngine = None

try:
    from .core.camera import CameraCapture
except ImportError:
    CameraCapture = None

try:
    from .network.server import OptixServer
except ImportError:
    OptixServer = None

try:
    from .utils.logging import setup_logging
except ImportError:
    setup_logging = None

__all__ = [
    "OCREngine",
    "CameraCapture", 
    "OptixServer",
    "setup_logging",
    "__version__",
    "__author__",
    "__email__",
    "__license__",
]

import logging
logging.getLogger(__name__).addHandler(logging.NullHandler())
