import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from demo import audit_trace  # noqa: E402


def test_public_trace():
    root = Path(__file__).resolve().parents[1]
    with np.load(root / "results/dev_demo/trace.npz") as f:
        result = audit_trace(dict(f))
    assert result == {"auctions": 350, "filled_order_sides": 6546}
