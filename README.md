# Cardano Address

Build Cardano Shelley addresses from Ed25519 public keys: enterprise, base (payment + stake), and reward, mainnet or testnet.

Standard library only. Offline. No dependencies.

## Install

```bash
pip install git+https://github.com/deyman12/cardano-address.git
```

## Usage

```bash
cardano-address <payment-pubkey-hex> --stake-pubkey <stake-pubkey-hex>
```

## Notes

- Credentials are Blake2b-224 hashes of the public keys, bech32-encoded per CIP-19.
- Key derivation from a mnemonic (CIP-1852) is out of scope; this takes public keys.

## License

MIT
