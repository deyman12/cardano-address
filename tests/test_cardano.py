import sys
sys.path.insert(0, "src")
from cardano_address.cardano import (base_address,
                                     enterprise_address,
                                     reward_address)


def test_addresses():
    payment, stake = bytes(32), bytes([1]) * 32
    assert enterprise_address(payment).startswith("addr1")
    assert base_address(payment, stake).startswith("addr1")
    assert reward_address(stake).startswith("stake1")
    assert enterprise_address(
        payment, network=0).startswith("addr_test1")


if __name__ == "__main__":
    import traceback
    failed = 0
    for _name, _fn in sorted(globals().items()):
        if _name.startswith("test_") and callable(_fn):
            try:
                _fn()
                print(f"PASS {_name}")
            except Exception:
                failed += 1
                traceback.print_exc()
    raise SystemExit(1 if failed else 0)
