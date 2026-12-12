"""Cardano Address CLI."""
import argparse
import hashlib
import sys

from cardano_address.cardano import (base_address,
                                     enterprise_address,
                                     reward_address)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="cardano-address")
    parser.add_argument("payment_pubkey",
                        help="32-byte Ed25519 pubkey, hex")
    parser.add_argument("--stake-pubkey",
                        help="32-byte Ed25519 pubkey, hex")
    parser.add_argument("--testnet", action="store_true")
    args = parser.parse_args(argv)
    try:
        payment = bytes.fromhex(args.payment_pubkey)
        if len(payment) != 32:
            raise ValueError("pubkey must be 32 bytes")
        print("enterprise  " + enterprise_address(
            payment, network=0 if args.testnet else 1))
        if args.stake_pubkey:
            stake = bytes.fromhex(args.stake_pubkey)
            print("base        " + base_address(
                payment, stake,
                network=0 if args.testnet else 1))
            print("reward      " + reward_address(
                stake, network=0 if args.testnet else 1))
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
