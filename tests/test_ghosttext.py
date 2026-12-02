import pytest
import ai.ghosttext as mod

CASES = [
    ("ght_anchor_check", (1,)),
    ("ght_diff_merge", (1,)),
    ("ght_undo_layer", (1,)),
    ("ght_word_boundary", (1,)),
    ("ght_focus_clear", (1,)),
    ("ght_cancel_current", (1,)),
    ("load_ghosttext", (1,)),
    ("build_ghosttext", (1,)),
    ("render_ghosttext", (1,)),
    ("validate_ghosttext", (1,)),
    ("metrics_ghosttext", (1,)),
    ("audit_ghosttext", (1,)),
    ("fallback_ghosttext", (1,)),
    ("determinism_ghosttext", (1,)),
    ("replay_ghosttext", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
