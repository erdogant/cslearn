try:
    import bnlearn as _bnlearn
except ImportError as exc:
    raise ImportError(
        "cslearn currently re-exports bnlearn. Install bnlearn first: pip install bnlearn"
    ) from exc

# Re-export bnlearn API so users can do:
#   import cslearn as bn
# and call regular bn.* functions.
from bnlearn import *  # noqa: F401,F403

# Backward compatibility:
#   from cslearn import cslearn as bn
cslearn = _bnlearn

# Mirror core metadata
__all__ = getattr(_bnlearn, "__all__", [k for k in dir(_bnlearn) if not k.startswith("_")])
__author__ = getattr(_bnlearn, "__author__", "Erdogan Tasksen")
__email__ = getattr(_bnlearn, "__email__", "erdogant@gmail.com")
__version__ = getattr(_bnlearn, "__version__", "1.0.0")
__doc__ = getattr(_bnlearn, "__doc__", __doc__)
